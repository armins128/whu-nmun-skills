# Collection and evidence checks

Run commands from this skill's directory. Resolve all paths absolutely. Use a fresh private output directory outside the plugin for each scan. Python 3.9+ requires requests, beautifulsoup4 and PyMuPDF. If tools are unavailable, open the sources manually and preserve the same inventory, coverage and citation requirements.

## Discovery

For [NY](https://www.nmun.org/conferences/new-york/prepare-for-committee/position-papers.html) and [DC](https://www.nmun.org/conferences/washington-dc/prepare-for-committee/position-papers.html) distinguish View from Submit. Verify the edition and session in the actual page. No published View link means no public scan yet. Do not construct guessed URLs. Once available, use the actual year, session and committee, for example:

```sh
python scripts/collect.py --year 2027 --session NY-A --committee UNEA --out "/private/run-01"
```

The collector follows public NMUN and Google Sites links to one committee and direct PDFs or an embedded public Drive list. Use --index with a verified session page if the landing link moved. Inspect the discovered source trail. Do not use --limit for a full review. If layout, access, pagination or session labels prevent collection, inspect the official site manually. Respect authentication and rate limits. Do not bypass access restrictions. For a verified folder of committee PDFs use:

```sh
python scripts/collect.py --year 2027 --session NY-A --committee UNEA --folder "/private/UNEA" --out "/private/run-02"
```

Use one folder per committee and session. The folder option reads top-level PDF files only and trusts the user's provenance. Local files cannot establish web completeness. Explicitly record missing or inaccessible assignments separately. Where the source is a combined PDF, identify delegation boundaries and split into private review copies retaining the original URL and page offsets in the evidence notes.

## Review and report

Read inventory.json. Pending, unreadable and duplicate items remain visible. Inspect numeric PDFs alongside ID-pPAGE.txt files. For image-only scans verify OCR against the page before saving corrected text in the corresponding working text file. Log corrections. Do not rank unreadable papers. A duplicate flag alone is insufficient to resolve different files for one delegation.

Create review.json in the output directory using the following structure. Replace every illustrative field. Copy sha256 directly from the inventory. Put one analysis object per topic in official order. Each evidence pair contains the 1-based PDF page and a short literal anchor copied from that page. Add anchors for both supporting and contrary evidence where needed. U can have an empty evidence array. Never record invented evidence to pass validation.

```json
{
  "scope": [2027, "NY-A", "UNEA"],
  "home": "Home delegation",
  "baseline": "Cite the home paper or the user's priorities for each topic and any non-negotiable limits.",
  "topics": ["First official title", "Second official title"],
  "exclude": [{"id": 1, "reason": "Own paper used for comparison"}],
  "reviews": [{
    "id": 2,
    "sha256": "copy from inventory",
    "delegation": "Peer delegation",
    "analysis": [
      {"tier":"B","confidence":"medium","red_line":false,"summary":"Summarise the request.","reason":"Identify the common goal and open condition.","question":"Would the group accept voluntary participation?","evidence":[[1,"short anchor from the actual PDF"]]},
      {"tier":"U","confidence":"low","red_line":false,"summary":"Reporting frequency is unspecified.","reason":"No basis to infer a preference.","question":"Which reporting cycle would you prefer?","evidence":[]}
    ]
  }]
}
```

Run `python scripts/report.py "/private/run-01"` with the actual run directory. Open brief.html locally and verify the counts and first conversations against the PDFs. Keep numbered PDFs beside the HTML for page links. The script checks anchors and inventory consistency. It cannot certify interpretation or completeness of the public directory. Never exclude a missing file just to make the unresolved count zero. An unreviewed extracted file is still unresolved. Separate out-of-scope documents, home delegation and duplicates from unknown positions. Re-run after corrections. Deliver the brief and a separate narrative with caveats. Retain the private directory only as needed for follow-up.
