# Typesetting and submission

## Standard profile from the NMUN guide, pages 3, 11 and 14

Produce one paper per committee and delegation, even for two delegates. Allow at most two substantive pages. Page three contains only the disclosure. Use 10-point Arial, one-inch margins on all sides, left-aligned prose and centred headings. Start page one with “Delegation from …” in bold and “Position Paper for the …” in bold italics. Number the topics in guide order and centre each title in bold. Exclude the university or sponsoring organisation from the text, header and metadata. Omit images, emblems, page numbers and appendices.

The script follows the sample with US Letter, 11.5-point baseline spacing and one page per topic. These are layout choices. The rules impose a combined limit. Use most of both pages productively. Start around 560–640 English words per topic depending on word length and adjust after typesetting. If the topics require very different amounts of space, remove the forced break between topics in a working copy of the LaTeX source. Check pagination and text completeness manually in that case, since the automated check expects one topic per page.

## Attribution and submission checks

- Ask for each actual author's full name, including accents. Supply the confirmed names as an array of strings in authors in the private working JSON. Each becomes a separate % Author: comment after the engine hint. Never use a typeset author command or PDF author property. The student gives the instructor the .tex privately for attribution. Only the PDF goes to NMUN. Never publish the JSON or named source. If names are missing, build an unattributed draft and flag it. Only use anonymous_source set to true if the user explicitly wants anonymous source.
- Match the committee and country to the assignment. Check the UN short name or actual Observer designation. Use Germany rather than Federal Republic of Germany. The program knows the 16 local NY committee names. For an unlisted body supply committee_code verified against the guide. It removes spaces and combining accents from the filename and suggests UK or USA where applicable. Verify unusual abbreviations, multi-word names, non-Latin characters and Observer identifiers manually. Use delegation_token only for a separately verified alternative. The optional filename field must match the base stem, without extension or draft suffix.
- Official examples include GA1_Cuba.pdf, UNEA_Coted'Ivoire.pdf, SC_UK.pdf and ECOSOC_France.pdf. Verify exact case, one underscore, a single .pdf extension, no surname, school, version number, copy suffix or _DRAFT. During review show both actual and expected names. Never promote a draft by renaming it.
- Inspect all pages and file properties for school names, author details, markup, attachments and hidden annotations. Compare exact ordered titles against the official agenda. Check paragraph openings, expanded acronyms, references, quotation marks, orphaned lines and punctuation. Report unresolved items separately from passed checks. Give the exact final filename, correct A/B form, due time and submission owner. Verify the 11:59 p.m. US Eastern deadline on the live conference page. Do not infer a course deadline from the conference deadline.

## Build the input

Create paper.json as UTF-8 in a fresh output directory yourself. Delegates supply the guide and delegation. Replace the short test paragraphs below with the complete text.

```json
{
  "country": "Thailand",
  "authors": [],
  "committee": "United Nations Environment Assembly",
  "filename": "UNEA_Thailand",
  "topics": [
    {
      "title": "Promotion of Emerging Technologies for Land Restoration",
      "paragraphs": ["First paragraph.", "Second paragraph."]
    },
    {
      "title": "Addressing the Impact of Land Degradation and Climate-Induced Migration on Regional Stability and International Security",
      "paragraphs": ["First paragraph.", "Second paragraph."]
    }
  ],
  "ai": [
    {"tool": "OpenAI Codex", "purpose": "locate and assess sources, develop policy proposals, draft and edit the paper, and prepare the LaTeX layout"}
  ]
}
```

Use the UN short name or official Observer designation. Omit the leading “the” from the committee name and numbering from topic titles. Form the file stem from the committee acronym, an underscore and the delegation's simple name without spaces or its recognised acronym, such as GA1_Cuba or SC_UK. Omit the extension. Supply plain text without LaTeX commands. Use Unicode quotation marks directly. Give each paragraph its own list entry. In ai, list each AI tool actually used and its specific purpose, including AI spelling and grammar checks. Never describe substantive drafting as proofreading alone.

## Generate and inspect

Run from the skill folder or use absolute paths. The script requires Python 3.9 or later. PDF generation also requires XeLaTeX with fontspec and geometry, Arial with the appropriate font variants, and PyMuPDF (imported as fitz). The script runs locally. The assistant handles web research separately.

```sh
python scripts/paper.py "/path/to/revision-01/paper.json"
```

- Use `--tex-only` if PDF tools are unavailable or only source is requested. The standalone .tex file compiles with XeLaTeX. Never silently substitute fonts. Report any checks you could not run. Existing files are protected. Use a fresh revision directory for corrections.
- The default draft has the suffix _DRAFT and a pending-review notice in the disclosure. Only after explicit delegate confirmation, run the same command with `--reviewed` for the regular filename and Disclosure A from page 11. Disclosure B is inaccurate after AI drafting or editing. Recheck that the tool list remains complete.
- If content overflows, shorten generic introductions, repetitions and lists of documents first. Preserve policy conditions and essential evidence. If substantial space remains, address the strongest unanswered research question. Keep margins, font and spacing intact. Rebuild and recheck.
- The script checks three pages, text against JSON, font family, size, heading styles, alignment, margins within a small tolerance and graphical content. Check separately compiled files with `python scripts/paper.py paper.json --check file.pdf`, adding `--reviewed` where applicable. If typographic characters differ in extracted text, inspect and correct the passage.
- Render all pages for visual inspection, for example with `pdftoppm -scale-to 1200 -png file.pdf preview`. Check wrapping, word spacing, special characters, paragraph breaks and page endings. Independently compare headings with the guide. Read the disclosure word for word. Check for comments, institutional references, source notes and stray test content. Technical checks cannot detect a false policy claim.
- Only the checked final PDF goes to the NMUN form. Delegation leadership coordinates submission. Award eligibility depends on the official deadline in the stated time zone. Direct delegates to the appropriate form and check conference A or B where applicable. Never submit automatically.
