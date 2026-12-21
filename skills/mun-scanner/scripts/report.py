"""Check reviewed evidence against page text and render a private offline briefing."""
from html import escape as e
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit

def need(ok,msg):
    if not ok:
        raise ValueError(msg)

def norm(s):
    return " ".join(s.casefold().split())

def build(folder):
    def read(name):
        return json.loads((folder/name).read_text(encoding="utf-8-sig"))
    scan = read("inventory.json")
    plan = read("review.json")
    index = {x["id"]:x for x in scan["papers"]}
    topics = plan["topics"]
    need(len(topics)==2 and len(set(topics))==2,"Supply two distinct agenda titles")
    need(plan["scope"]==[scan["year"],scan["session"],scan["committee"]],"Scope mismatch")
    home = norm(plan["home"])
    need(home and plan["baseline"].strip(),"Missing own position")
    rows, seen, covered = [], set(), set()
    for entry in plan["reviews"]:
        i = entry["id"]
        paper = index[i]
        country = entry["delegation"]
        need(norm(country) and norm(country)!=home and norm(country) not in seen,
             "Own delegation or duplicate. Check "+country)
        need(paper["status"]=="extracted" and i not in covered,"Check inventory ID")
        need(entry["sha256"]==paper["sha256"],"Stale review for "+country)
        need(len(entry["analysis"])==2,"Cover both topics for "+country)
        seen.add(norm(country))
        covered.add(i)
        url = paper["url"]
        need(urlsplit(url).scheme in {"https","file"},"Unsupported source URL")
        for topic,r in zip(topics,entry["analysis"]):
            tier = r["tier"]
            need(tier in ("A","B","C","D","U"),"Bad tier")
            need(r["confidence"] in ("high","medium","low"),"Bad confidence")
            need(r["confidence"]!="low" or tier=="U","Low confidence requires U")
            need(tier!="A" or r["confidence"]=="high","A needs strong evidence")
            need(not r["red_line"] or tier in ("D","U"),"Check conflict with stated red line")
            need(all(r[k].strip() for k in ("summary","reason","question")),"Incomplete review")
            need(r["evidence"] or tier=="U","Missing evidence")
            refs=[]
            for n,fragment in r["evidence"]:
                need(type(n)==int and 1<=n<=paper["pages"],"Bad page")
                text=(folder/f"{i}-p{n}.txt").read_text(encoding="utf-8")
                need(not norm(text).startswith("disclosure"),"Disclosure is not policy evidence")
                need(len(norm(fragment))>=12 and norm(fragment) in norm(text),
                     f"Evidence mismatch for {country}, page {n}")
                refs.append(f'<a href="{i}.pdf#page={n}">p. {n}</a>')
            cells = [tier,country,topic,r["summary"],r["reason"],r["confidence"],r["question"]]
            rows.append((topics.index(topic),tier,country,
                '<tr data-topic="%s" data-tier="%s">'%(topics.index(topic),tier)
                +''.join('<td>'+e(v)+'</td>' for v in cells)
                +'<td>'+', '.join(refs)+f' <a href="{e(url)}">Source</a></td></tr>'))
    excluded = {}
    for item in plan.get("exclude",[]):
        i=item["id"]
        need(i in index and i not in covered and i not in excluded and item["reason"].strip(),"Check exclusion")
        excluded[i]=item["reason"]
    outstanding = set(index)-covered-set(excluded)
    notes = "".join(f'<li>{i}. {e(index[i]["name"])} — {e(excluded.get(i,index[i]["status"]))}</li>'
                    for i in sorted(set(index)-covered))
    counts = f'{len(index)} listed · {len(covered)} peer reviews · {len(excluded)} excluded · {len(outstanding)} unresolved'
    header = e(" / ".join(map(str,plan["scope"]))+" / "+plan["home"])
    options = "".join(f'<option value="{i}">{e(topic)}</option>' for i,topic in enumerate(topics))
    html = """<!doctype html><html lang="en"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>WHU-MUN | Coalition brief</title>
<style>body{font:16px/1.45 system-ui;color:#123458;margin:3%}h1,th{color:#064791}
td,th{padding:.75em;border-bottom:1px solid #bdcede;text-align:left;vertical-align:top}
td:first-child{font-weight:bold;font-size:1.3em}table{border-collapse:collapse}
select,input{font:inherit;padding:.45em;max-width:95%;margin:4px}thead{background:#edf5fb}
div{overflow:auto}a{color:#095491}p{max-width:85ch}tr:hover{background:#f1f7fa}</style>
<h1>""" + header + "</h1><p>" + e(scan["fetched"]) + " · "+counts+"</p><p>"+e(plan["baseline"])+"""</p>
<p>A · Start here &nbsp; B · Conditional partner &nbsp; C · Narrow overlap &nbsp; D · Explicit conflict &nbsp; U · Unclear</p>
<p>Paper-based assessment. Verify intentions in committee. Coverage refers to the supplied inventory only.</p>
<label>Topic <select id="topic"><option value="">Both</option>"""+options+"""</select></label>
<label>Tier <select id="tier"><option value="">All</option><option>A</option><option>B</option>
<option>C</option><option>D</option><option>U</option></select></label>
<label>Search <input id="query" type="search"></label><div><table><thead><tr>
<th>Tier<th>Delegation<th>Topic<th>Position<th>Fit and friction<th>Confidence<th>Opening question<th>Evidence
</tr></thead><tbody>"""+''.join(x[3] for x in sorted(rows))+"""</tbody></table></div>
<details><summary>Exclusions and remaining files</summary><ul>"""+notes+"""</ul></details>
<script>
const field=id=>document.getElementById(id).value;
document.addEventListener('input',()=>document.querySelectorAll('tbody tr').forEach(row=>{
row.hidden=!!((field('tier') && row.dataset.tier!==field('tier')) ||
(field('topic') && row.dataset.topic!==field('topic')) ||
!row.textContent.toLowerCase().includes(field('query').toLowerCase()));
}));
</script></html>"""
    (folder/"brief.html").write_text(html,encoding="utf-8")
    print(counts)
    return len(outstanding)

if __name__=="__main__":
    build(Path(sys.argv[1]))
