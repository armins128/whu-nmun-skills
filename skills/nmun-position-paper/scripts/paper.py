"""Build a standalone XeLaTeX source from UTF-8 JSON. Optional PDF preflight."""
import argparse
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unicodedata

TEX = r"""% !TeX program = xelatex
\documentclass[10pt,letterpaper]{article}
\usepackage[margin=1in]{geometry}
\usepackage{fontspec}
\setmainfont{Arial}
\pagestyle{empty}
\setlength{\parindent}{0pt}
\setlength{\parskip}{0pt}
\newcommand{\heading}[1]{{\centering\bfseries #1\par}}
\begin{document}
\fontsize{10bp}{11.5bp}\selectfont
\raggedright
\hyphenpenalty=10000
"""
ESC = {c: "\\" + c for c in r"#$%&_{}"}
ESC.update({"\\":r"\textbackslash{}", "~":r"\textasciitilde{}", "^":r"\textasciicircum{}"})

def require(ok, msg):
    if not ok:
        raise SystemExit(msg)

def clean(value):
    require(isinstance(value, str) and value.strip(), "Missing text")
    return " ".join(value.split())

def escape(value):
    return "".join(ESC.get(c,c) for c in clean(value))

def norm(t):
    return "".join(t.split()).replace("â€™","'").replace("â€˜","'")

def author_notes(data):
    names = data.get("authors", [])
    require(isinstance(names, list), "Use a list of author names")
    notes = []
    for name in names:
        require(isinstance(name,str) and len(name.splitlines()) == 1 and
                not any(c in name for c in "\\^%\r\n\x00") and
                any(c.isalpha() for c in name), "Check author name. Use plain text on one line.")
        notes.append("% Author: " + clean(name))
    return "\n".join(notes)

def compose(data, reviewed):
    notes = author_notes(data)
    if not notes:
        print("No authors supplied. Source attribution pending.")
    head = ["Delegation from "+clean(data["country"]),
            "Position Paper for the "+clean(data["committee"])]
    parts = [TEX.replace(r"\documentclass", notes + "\n" + r"\documentclass"), r"\heading{"+escape(head[0])+"}",
             r"\heading{\textit{"+escape(head[1])+"}}"]
    pages = []
    require(len(data["topics"]) == 2, "Expected two agenda topics")
    for n, item in enumerate(data["topics"], 1):
        title = f"{n}. "+clean(item["title"])
        body = item["paragraphs"]
        require(isinstance(body,list) and body, "Supply paragraphs as a list")
        parts += [r"\vspace{11.5bp}" if n == 1 else r"\clearpage",
                  r"\heading{"+escape(title)+"}"]
        for p in body:
            parts.append(r"\vspace{11.5bp}"+escape(p)+r"\par")
        pages.append((head if n == 1 else [])+[title]+body)
    uses = data["ai"]
    require(isinstance(uses,list) and uses, "List all AI tools and uses")
    disclosure = "During the preparation of this work, our delegate(s) used " + " and ".join(
        clean(u["tool"])+" to "+clean(u["purpose"]).rstrip(".") for u in uses)+". "
    if reviewed:
        disclosure += ("After using this tool/service, our delegate(s) reviewed and edited the content as needed "
                       "and take(s) full responsibility for the content of their position papers.")
    else:
        disclosure += "Draft pending review, editing and acceptance of responsibility by the delegates."
    disclosure += (" This statement applies to all applications of AI, including basic tools for checking "
                   "grammar, spelling, etc. (e.g., Grammarly).")
    pages.append(["Disclosure",disclosure])
    parts += [r"\clearpage", r"\heading{Disclosure}",r"\vspace{11.5bp}"+escape(disclosure)+r"\par",r"\end{document}"]
    return "\n".join(parts)+"\n", pages

def check(pdf, expected, authors=()):
    import fitz
    with fitz.open(pdf) as doc:
        require(not doc.needs_pass and not doc.embfile_count(), "Remove password or attachments")
        require(not doc.metadata.get("author"), "Remove PDF author metadata")
        require(all(not page.first_annot and not page.first_widget for page in doc), "Remove comments or form fields")
        require(len(doc)==3, f"{len(doc)} pages. Shorten overflowing sections.")
        searchable = " ".join([str(doc.metadata), doc.get_xml_metadata() or ""] +
                              [page.get_text() for page in doc])
        for name in authors:
            require(norm(name).casefold() not in norm(searchable).casefold(),
                    "Possible author name in PDF text or metadata. Inspect before release.")
        for i,page in enumerate(doc):
            require(tuple(page.rect)==(0,0,612,792), "Expected US Letter")
            require(not page.get_images() and not page.get_drawings(), "Non-text content")
            require(norm(page.get_text())==norm(" ".join(expected[i])),f"Page {i+1} content mismatch")
            headers = 3 if i==0 else 1
            offset = 0
            bounds = [len(norm(" ".join(expected[i][:j+1]))) for j in range(headers)]
            bottom = 0
            for block in page.get_text("dict")["blocks"]:
                for line in block["lines"]:
                    x,y,r,b = line["bbox"]
                    bottom = max(bottom,b)
                    require(x>=71 and y>=71 and r<=541 and b<=721, f"Margin page {i+1}: {line['bbox']}")
                    h = sum(offset>=v for v in bounds)
                    heading = h<headers
                    require(abs((x+r)/2-306 if heading else x-72)<1.5, f"Alignment page {i+1}")
                    for span in line["spans"]:
                        font = span["font"].lower()
                        require("arial" in font and abs(span["size"]-10)<.06, str(span))
                        require(("bold" in font)==heading, "Bold style")
                        require(("italic" in font)==(i==0 and h==1), "Italic style")
                        offset += len(norm(span["text"]))
            print(f"Page {i+1}: {len(page.get_text().split())} words, {720-bottom:.0f} pt free")

COMMITTEES = {
    "Commission on Crime Prevention and Criminal Justice": "CCPCJ",
    "Commission on Population and Development": "CPD",
    "Commission on the Status of Women": "CSW",
    "Economic Commission for Africa": "ECA",
    "Economic and Social Council": "ECOSOC",
    "General Assembly First Committee": "GA1",
    "General Assembly Second Committee": "GA2",
    "General Assembly Third Committee": "GA3",
    "Human Rights Council": "HRC",
    "International Atomic Energy Agency": "IAEA",
    "Peacebuilding Commission": "PBC",
    "Security Council": "SC",
    "United Nations Development Programme": "UNDP",
    "United Nations Educational, Scientific and Cultural Organization": "UNESCO",
    "United Nations Environment Assembly": "UNEA",
    "United Nations High Commissioner for Refugees": "UNHCR"
}

def filename(data, reviewed):
    committee = clean(data['committee'])
    code = COMMITTEES.get(committee)
    if not code:
        code = clean(data.get('committee_code'))
    require(re.fullmatch(r'[A-Z0-9-]+',code), 'Check committee acronym')
    require(data.get('committee_code',code)==code,'Committee and acronym disagree')
    country = clean(data['country'])
    require(country not in ('Federal Republic of Germany','United Kingdom of Great Britain and Northern Ireland (UK)'),
            'Use the UN short name in the heading')
    token = ''.join(ch for ch in unicodedata.normalize('NFD',country.replace('’',"'"))
                    if not unicodedata.combining(ch) and not ch.isspace())
    if country in ('United Kingdom','United Kingdom of Great Britain and Northern Ireland'):
        token = 'UK'
    if country in ('United States','United States of America'):
        token = 'USA'
    token = data.get('delegation_token',token)
    require(re.fullmatch(r"[A-Za-z0-9'-]+",token), 'Supply verified delegation_token for this name')
    stem = code+'_'+token
    require(data.get('filename',stem)==stem, 'Expected filename field '+stem+' without extension or suffix')
    return stem+('' if reviewed else '_DRAFT')

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("json", type=Path)
    parser.add_argument("--reviewed",action="store_true",help="Only after delegates confirm review and responsibility")
    parser.add_argument("--tex-only",action="store_true")
    parser.add_argument("--check",type=Path,help="Verify existing PDF instead of building")
    a = parser.parse_args()
    data = json.loads(a.json.read_text(encoding="utf-8-sig"))
    if a.reviewed:
        require(data.get("authors") or data.get("anonymous_source") is True,
                "Ask for source authors or explicit anonymous_source preference")
        values = [data["country"],data["committee"]]
        for item in data["topics"]:
            values.extend([item["title"], *item["paragraphs"]])
        for item in data["ai"]:
            values.extend([item["tool"],item["purpose"]])
        for value in values:
            require(not re.search(r"\[[^]]+\]|\b(?:TODO|TBD|First paragraph|Second paragraph)\b",
                                  value,re.I), "Replace sample text or placeholders")
    source, pages = compose(data,a.reviewed)
    stem = filename(data,a.reviewed)
    if a.check:
        require(a.check.name == stem+'.pdf', 'Expected '+stem+'.pdf')
        return check(a.check,pages,data.get("authors",[]))
    out = a.json.resolve().parent / stem
    tex = out.with_suffix(".tex")
    pdf = out.with_suffix(".pdf")
    require(not tex.exists() and not pdf.exists(), "Use a fresh revision directory")
    tex.write_text(source,encoding="utf-8")
    print(tex)
    if a.tex_only:
        return
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp)
        shutil.copyfile(tex,path/"paper.tex")
        result = subprocess.run(["xelatex","-no-shell-escape","-interaction=nonstopmode","-halt-on-error","paper.tex"],
                                cwd=tmp,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        log = result.stdout.decode(errors="replace")
        require(result.returncode==0,log[-2000:])
        warnings = [l for l in log.splitlines() if re.search(r"Overfull|Missing character|Font Warning",l)]
        require(not warnings,"\n".join(warnings))
        check(path/"paper.pdf",pages,data.get("authors",[]))
        shutil.copyfile(path/"paper.pdf",pdf)
        print(pdf)

if __name__=="__main__":
    main()
