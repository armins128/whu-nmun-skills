"""Offline test of discovery, collection, evidence matching and incomplete coverage."""
import json
from pathlib import Path
import sys
import tempfile
from types import SimpleNamespace
from unittest.mock import patch
import fitz

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/'skills/mun-scanner/scripts'))
import collect
import report

def rejects(fn,*args):
    try:
        fn(*args)
    except ValueError:
        return
    raise AssertionError("Invalid input accepted")

def mock(url):
    if url.endswith("position-papers.html"):
        return b'<p>Submit Position Papers <a href="/submit">NY-A</a></p><p>View Position Papers <a href="/2027/ny-a">NY-A</a> <a href="/2027/ny-b">NY-B</a></p>'
    if url.endswith("/2027/ny-a"):
        return b'<title>NY-A 2027</title><a href="/a/ga1">GA1</a><a href="/a/ga2">GA2</a>'
    if url.endswith("/a/ga1"):
        return b'<a href="/peer.pdf">Peer</a>'
    raise AssertionError(url)

with patch.object(collect,"fetch",mock):
    trail,items=collect.discover("NY-A",2027,"GA1")
    assert len(items)==1 and items[0][1].endswith("/peer.pdf")
    rejects(collect.discover,"NY-A",2026,"GA1")
    rejects(collect.discover,"NY-A",2027,"GA3")

with tempfile.TemporaryDirectory() as tmp:
    folder=Path(tmp)
    out=folder/"run"
    with fitz.open() as doc:
        for text in ["Delegation from Test. A voluntary reporting system.", "Community participation.", "Disclosure"]:
            doc.new_page().insert_text((72,72),text)
        pdf=doc.tobytes()
    for name in ("one","two"):
        (folder/(name+".pdf")).write_bytes(pdf)
    (folder/"wrong.pdf").write_bytes(b"broken")
    collect.collect(SimpleNamespace(year=2027,session="NY-A",committee="GA1",out=out,folder=folder,limit=None))
    files=json.loads((out/"inventory.json").read_text(encoding="utf-8"))["papers"]
    assert [r["status"] for r in files]==["extracted","duplicate","unreadable"]
    row=dict(tier="B",confidence="medium",red_line=False,summary="Voluntary reporting",
             reason="Funding unspecified",question="Who pays?",evidence=[[1,"voluntary reporting"]])
    other=dict(row,tier="U",confidence="low",summary="Participation",reason="Unclear scope",evidence=[])
    entry=dict(id=1,sha256=files[0]["sha256"],delegation="Peer <X>",analysis=[row,other])
    review=dict(home="Home",scope=[2027,"NY-A","GA1"],topics=["One","Two"],baseline="Local control",
                reviews=[entry],exclude=[dict(id=2,reason="Duplicate of 1")])
    def run():
        (out/"review.json").write_text(json.dumps(review),encoding="utf-8")
        return report.build(out)
    assert run()==1 and "Peer &lt;X&gt;" in (out/"brief.html").read_text(encoding="utf-8")
    row["red_line"]=True
    rejects(run)
    row["red_line"]=False
    row["evidence"]=[[2,"voluntary reporting"]]
    rejects(run)
    entry["sha256"]="stale"
    rejects(run)
print("Scanner tests passed.")
