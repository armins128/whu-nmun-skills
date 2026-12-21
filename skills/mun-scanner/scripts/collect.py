"""Collect an NMUN committee's public papers into a private, page-indexed workspace."""
import argparse
import hashlib
import json
import re
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlsplit

import fitz
import requests
from bs4 import BeautifulSoup

ROOT = "https://www.nmun.org/conferences/"
HOSTS = {"www.nmun.org", "nmun.org", "sites.google.com", "drive.google.com",
         "drive.usercontent.google.com", "docs.google.com"}
MAX = 24 * 1024 * 1024

def require(test, message):
    if not test:
        raise ValueError(message)

def fetch(url):
    for _ in range(6):
        parts = urlsplit(url)
        require(parts.scheme == "https" and parts.hostname in HOSTS and
                parts.port in (None, 443) and not parts.username, "Unsupported public host")
        with requests.get(url, timeout=(8, 30), stream=True, allow_redirects=False) as response:
            if response.is_redirect:
                url = urljoin(url, response.headers["Location"])
                continue
            response.raise_for_status()
            body = bytearray()
            for chunk in response.iter_content(65536):
                body.extend(chunk)
                require(len(body) <= MAX, "File over 24 MiB. Review manually.")
            return bytes(body)
    raise ValueError("Too many redirects")

def page(url):
    soup = BeautifulSoup(fetch(url), "html.parser")
    base = urljoin(url, soup.base.get("href", "")) if soup.base else url
    links = [(a.get_text(" ",strip=True),urljoin(base,a["href"])) for a in soup.select("a[href]")]
    return soup, links

def one(values, message):
    values = set(values)
    require(len(values)==1, message)
    return values.pop()

def discover(session, year, code, index=None):
    city = "washington-dc" if session=="DC" else "new-york"
    landing = ROOT+city+"/prepare-for-committee/position-papers.html"
    if not index:
        soup,_ = page(landing)
        choices = []
        for tag in soup.select("p,li,h3,h4,h5,td"):
            if not re.search(r"view position papers",tag.get_text(" ",strip=True),re.I):
                continue
            for a in tag.select("a[href]"):
                label = a.get_text(" ",strip=True).upper().replace("–","-")
                if session in label or (session=="DC" and "VIEW POSITION" in label):
                    choices.append(urljoin(urljoin(landing,soup.base["href"]) if soup.base else landing,a["href"]))
        index = one(choices,"No unique View Position Papers link for this session. Check "+landing)
    soup, links = page(index)
    context = str(soup.title)+" "+index
    require(re.search(r"(?<!\d)"+str(year)+r"(?!\d)",context), "Verify edition manually or supply a local folder")
    if session.startswith("NY"):
        require(re.search(r"ny[\W_]*"+session[-1]+r"\b",context,re.I) or
                re.search(r"ny[\W_]*"+str(year)+r"[\W_]*"+session[-1]+r"\b",context,re.I),
                "Session not explicit in index. Verify and supply local folder")
    else:
        require(re.search("dc|washington",context,re.I),"Check conference")
    committee = one((url for text,url in links if urlsplit(url).hostname in HOSTS and re.match(r"^"+re.escape(code)+r"(?:\s|$)",text,re.I)),
                    "Committee missing or ambiguous. Inspect "+index)
    soup,links = page(committee)
    frames = [urljoin(committee,x["src"]) for x in soup.select("iframe[src]") if "embeddedfolderview" in x["src"]]
    folder = committee
    if frames:
        folder = one(frames,"Several embedded folders. Inspect manually.")
        soup,links = page(folder)
    elif "drive.google.com" in committee:
        match = re.search(r"/folders/([\w-]+)",committee)
        if match:
            folder = "https://drive.google.com/embeddedfolderview?id="+match[1]
            soup,links = page(folder)
    papers = {}
    for name,url in links:
        match = re.search(r"^https://drive\.google\.com/file/d/([\w-]+)",url)
        if match:
            download = "https://drive.google.com/uc?export=download&id="+match[1]
        elif urlsplit(url).path.lower().endswith(".pdf"):
            download = url
        else:
            continue
        papers[download] = (name or urlsplit(url).path.split("/")[-1],url)
    require(papers, "No readable file index. Inspect the official directory manually.")
    return [landing,index,committee,folder], [(name,url,key) for key,(name,url) in papers.items()]

def extract(body):
    require(body.startswith(b"%PDF-"),"Not a PDF")
    with fitz.open(stream=body,filetype="pdf") as doc:
        require(not doc.needs_pass and 1<=len(doc)<=12,"Check page count or encryption manually")
        pages = [p.get_text(sort=True).strip() for p in doc]
    flags = []
    if len(pages)!=3:
        flags.append("check pagination")
    if any(len(x)<120 for x in pages[:2]):
        flags.append("check images or sparse text")
    if not re.search("delegation from",pages[0],re.I):
        flags.append("check heading")
    return pages, flags

def collect(args):
    code = args.committee.upper()
    require(re.fullmatch("[A-Z0-9-]+",code),"Invalid committee")
    if args.folder:
        require(args.folder.is_dir(),"Missing input folder")
        items = [(p.name,p.resolve().as_uri(),p) for p in sorted(args.folder.iterdir())
                 if p.is_file() and p.suffix.lower()==".pdf" and not p.is_symlink()]
        require(items,"No PDFs in committee folder")
        trail = [args.folder.resolve().as_uri()]
    else:
        trail,items = discover(args.session,args.year,code,args.index)
    out = args.out.resolve()
    require(not out.is_relative_to(Path(__file__).resolve().parents[3]),"Choose a private location outside the plugin")
    out.mkdir(parents=True,exist_ok=False)
    data = dict(year=args.year, session=args.session, committee=code,
                fetched=datetime.now(timezone.utc).isoformat(), sources=trail, papers=[])
    for i,(name,url,key) in enumerate(items,1):
        row = dict(id=i,name=name,url=url,status="pending")
        data["papers"].append(row)
    def save():
        (out/"inventory.json").write_text(json.dumps(data,indent=2,ensure_ascii=False),encoding="utf-8")
    save()
    seen = {}
    for row,(_,_,key) in zip(data["papers"],items):
        i = row["id"]
        if args.limit and i>args.limit:
            break
        try:
            if args.folder:
                require(key.stat().st_size<=MAX,"File too large")
                body = key.read_bytes()
            else:
                time.sleep(0.6)
                body = fetch(key)
            digest = hashlib.sha256(body).hexdigest()
            row["sha256"] = digest
            if digest in seen:
                row.update(status="duplicate",duplicate_of=seen[digest])
            else:
                pages,flags = extract(body)
                (out/f"{i}.pdf").write_bytes(body)
                for n,content in enumerate(pages,1):
                    (out/f"{i}-p{n}.txt").write_text(content,encoding="utf-8")
                row.update(status="extracted",pages=len(pages),flags=flags)
                seen[digest] = i
        except Exception as error:
            row.update(status="unreadable",reason=type(error).__name__)
            if isinstance(error,requests.HTTPError) and error.response.status_code in (403,429):
                save()
                break
        save()
    print(out, len(items), "listed,",len(seen),"unique PDFs extracted. Review inventory.json.")

if __name__=="__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--year",required=True,type=int)
    p.add_argument("--session",choices=["NY-A","NY-B","DC"],required=True)
    p.add_argument("--committee",required=True)
    p.add_argument("--out",type=Path,required=True)
    src=p.add_mutually_exclusive_group()
    src.add_argument("--folder",type=Path)
    src.add_argument("--index",help="Verified session landing page with committee links")
    p.add_argument("--limit",type=int,help="Sample only. Other rows remain pending.")
    try:
        collect(p.parse_args())
    except (ValueError,requests.RequestException,FileExistsError) as error:
        p.error(str(error))
