"""Locate evidence in a supplied NMUN reading folder without uploading files."""
import argparse
import os
from pathlib import Path
import re
import sys

def pages(path):
    if path.suffix.lower() == ".pdf":
        import fitz
        with fitz.open(path) as doc:
            for n, page in enumerate(doc, 1):
                yield f"PDF page {n}", page.get_text()
    else:
        for n, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
            yield f"line {n}", line

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phrase")
    parser.add_argument("--folder", type=Path, default=os.getenv("WHU_MUN_READER"))
    parser.add_argument("--file", default="", help="Filename prefix or exact committee acronym")
    parser.add_argument("--limit", type=int, default=10)
    args = parser.parse_args()
    base = args.folder or Path(__file__).resolve().parents[2]
    if not args.folder and not (base/"nmun-rules.pdf").exists():
        parser.error("Supply --folder or WHU_MUN_READER pointing to your reading folder")
    if not args.phrase.strip() or args.limit < 1:
        parser.error("Supply a phrase and a positive limit")
    files = sorted(p for folder in (base,base/"Background Guides") if folder.is_dir()
                   for p in folder.iterdir() if p.is_file()
                   and (p.suffix.lower()==".pdf" or p.name=="NMUN_Position_Paper_Vorlage.tex")
                   and (not args.file or (p.stem.split(" - ")[0].lower()==args.file.lower()
                        if " - " in p.stem else p.name.lower().startswith(args.file.lower()))))
    if not files:
        parser.error("No matching files. Check folder and file prefix.")
    hits = 0
    phrase = re.compile(re.escape(" ".join(args.phrase.split())),re.I)
    for path in files:
        for where, content in pages(path):
            line = " ".join(content.split())
            match = phrase.search(line)
            if match:
                print(f"{path.name} | {where} | {line[max(0,match.start()-110):match.end()+220]}")
                hits += 1
                if hits >= args.limit:
                    return
    if not hits:
        print("No text match. Check spelling, layout, images and the current edition.")

if __name__ == "__main__":
    sys.stdout.reconfigure(errors="replace")
    main()
