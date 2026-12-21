"""Run with Python, PyMuPDF, XeLaTeX and Arial."""
import json, re, subprocess, sys, tempfile
import xml.etree.ElementTree as ET
from pathlib import Path
import fitz

root = Path(__file__).resolve().parents[1]
skill = root/'skills/nmun-position-paper'
tool = skill/'scripts/paper.py'
sys.path.insert(0,str(tool.parent))
import paper

def rejects(fn,*args):
    try:
        fn(*args)
    except SystemExit:
        return
    raise AssertionError("Invalid input accepted")

manifest = json.loads((root/'.codex-plugin/plugin.json').read_text())
market = json.loads((root/'.agents/plugins/marketplace.json').read_text())
assert manifest['name']==market['plugins'][0]['name']=='whu-mun'
skills = list((root/manifest['skills']).glob('*/SKILL.md'))
assert len(skills)==10
for file in skills:
    assert f'name: {file.parent.name}\n' in file.read_text(encoding="utf-8")
for file in [root/'README.md',*skills,*root.glob("skills/*/workflow.md"),*root.glob('**/references/*.md')]:
    content = file.read_text(encoding='utf-8')
    for href in re.findall(r'\]\(([^)]+)\)',content):
        if not href.startswith(('https://','#')):
            assert (file.parent/href.split("#")[0]).is_file(), (file,href)
for asset in (root/'assets').glob('*.svg'):
    ET.parse(asset)
data = json.loads((skill/'references/output.md').read_text(encoding='utf8').split(chr(96)*3+'json')[1].split(chr(96)*3)[0])
for committee,country,stem in [('General Assembly First Committee','Cuba','GA1_Cuba'),
        ('United Nations Environment Assembly','Côte d’Ivoire',"UNEA_Coted'Ivoire"),
        ('Security Council','United Kingdom','SC_UK'),('Economic and Social Council','France','ECOSOC_France')]:
    assert paper.filename(dict(committee=committee,country=country),True)==stem
for bad in ['GA1_Thailand','UNEA_Thailand_DRAFT','UNEA_Thailand.pdf.pdf','UNEA_France','UNEA_Thailand_Lopez']:
    rejects(paper.filename,dict(data,filename=bad),True)
rejects(paper.author_notes,{'authors':['Test\nInjected']})
data['authors']=['Renée Example','Robin Test-Author']
for item in data['topics']:
    item['paragraphs']=['A technical test for layout & verification at 10% coverage.']
with tempfile.TemporaryDirectory() as tmp:
    source = Path(tmp)/'paper.json'
    source.write_text(json.dumps(data))
    for reviewed in (False,True):
        cmd = [sys.executable,str(tool),str(source)]+(['--reviewed'] if reviewed else [])
        subprocess.run(cmd,check=True)
        stem = 'UNEA_Thailand'+('' if reviewed else '_DRAFT')
        tex = (source.parent/(stem+'.tex')).read_text(encoding='utf8')
        pdf = source.parent/(stem+'.pdf')
        subprocess.run(cmd+['--check',str(pdf)],check=True)
        with fitz.open(pdf) as doc:
            assert len(doc)==3
            for name in data['authors']:
                assert tex.count(name)==1 and '% Author: '+name in tex
                assert name not in str(doc.metadata)+(doc.get_xml_metadata() or '')+''.join(p.get_text() for p in doc)
                assert name not in pdf.name
        if reviewed:
            wrong=pdf.rename(source.parent/'UNEA_Thailand.pdf.pdf')
            assert subprocess.run(cmd+['--check',str(wrong)],capture_output=True).returncode
print('All checks passed.')
