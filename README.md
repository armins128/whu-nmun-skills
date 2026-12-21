![WHU · National Model United Nations New York 2027. The UN Headquarters, flags and New York skyline.](assets/whu-nmun-2027-skyline.png)

# WHU MUN Skills

**In New York in 2027, WHU students represent Israel, Lebanon and Thailand.**

WHU-MUN is a Codex plugin for students preparing for National Model United Nations. Its ten skills cover your first reading of the Background Guide, the paper you write with your co-delegate, the speech you give and the decisions your working group faces before a vote.

[Get started](#get-started) · [Ten skills](#ten-skills) · [30 example prompts](#example-prompts) · [Scanner](#position-paper-scanner) · [Official files](#official-nmun-new-york-materials) · [In committee](#in-committee) · [Position papers](#position-papers) · [Installation](#installation)

## Get started

After [installation](#installation), attach your committee guide and tell the delegate desk which Member State or Observer you represent. You can ask questions in your preferred language. The plugin drafts diplomatic texts in English.

> Use $mun-delegate. I represent Lebanon. Read the attached guide, help me choose priorities for both topics and give me one question I should be able to answer before our first meeting.

Already in the room? A short question is enough.

> I’m an Observer. Can I vote to close debate? Can I vote on the resolution? Give me the rule for each.

Observers participate in the procedural vote to close debate. They cannot vote on the substance of the resolution. See NMUN Rules 23, 31 and 41 in the [Rules of Procedure](https://www.nmun.org/assets/documents/nmun-rules.pdf).

## Ten skills

Pick the task closest to your situation. Each link takes you to three prompts you can copy into Codex. The examples use fictional committee scenarios. Substitute your actual assignment, time limit and document version.

| I want to… | Start with |
| --- | --- |
| Decide what to do next with my co-delegate | [Delegate desk](#delegate-desk) |
| Check a claim about a government’s position | [Research](#research) |
| Compare all peer papers and identify partners | [Position paper scanner](#position-paper-scanner) |
| Write or review both agenda topics | [Position paper](#position-paper) |
| Speak within a time limit | [Speech](#speech) |
| Know which motion is in order | [Procedure](#procedure) |
| Bring two working groups together | [Negotiation](#negotiation) |
| Turn negotiated terms into a document | [Working paper](#working-paper) |
| Understand an amendment or count votes | [Voting](#voting) |
| Rehearse with a simulated Chair or partner | [Practice](#practice) |

## Example prompts

For a quick question, state the decision you face. For document work, attach the file you want reviewed. If you have only a minute, ask for the next action first.

### Delegate desk

Use [`$mun-delegate`](skills/mun-delegate/SKILL.md) when your task spans several skills. It connects research, planning and committee work. Give it your latest notes when starting a new chat so it can distinguish confirmed agreements from open questions.

**Before arrival**

> Use $mun-delegate. I represent Israel. From the attached Background Guide, prepare a one-page brief with our committee’s mandate, one priority per topic and two questions I should discuss with my co-delegate.

**During a suspension**

> Use $mun-delegate. We have 15 minutes. One of us needs to check whether the committee can fund a pilot. The other needs to find out why two delegations object. Divide the work and give us a two-minute handoff plan.

**Between sessions**

> Use $mun-delegate. Turn these notes into a handoff for my co-delegate. Separate confirmed commitments from tentative offers. Flag conflicting versions and list the first three things to check tomorrow.

### Research

Use [`$mun-research`](skills/mun-research/SKILL.md) to trace a claim to its source. It distinguishes what a government said, how it voted and what you might reasonably infer. Ask for the passage and date so you can defend the claim yourself.

**Build a country brief**

> Use $mun-research. What has Thailand actually implemented on land restoration? Find a national policy and an implementation report. Tell me which outcomes were measured and which are still targets.

**Check a vote**

> Use $mun-research. Here is the resolution symbol and a claim that Lebanon opposed the proposal. Check the final vote, any separate amendment votes and Lebanon’s explanation of vote. What can I safely say in a speech?

**Compare potential partners**

> Use $mun-research. Compare the three attached delegation papers on voluntary reporting. Show where they agree, where their conditions differ and which claims you can verify against government sources. Give me one question for each delegation.

### Position paper scanner

Use [`$mun-scanner`](skills/mun-scanner/SKILL.md) when other delegations publish their papers. Give it your year, session, committee and delegation. Attach your paper or ask it to find your copy. Name a priority you can trade and one condition you need to protect.

The scanner checks the official directory and reads each available peer paper across both topics. It produces a **one-page outreach plan** and a **searchable offline table** with position summaries, shared proposals, points of friction, confidence, opening questions and page links. The inventory shows which papers were reviewed, unavailable, duplicated or still pending.

| Tier | What it means for this topic | How to use it |
| --- | --- | --- |
| A | Same priority and compatible approach | Start a conversation in committee |
| B | Possible partner if a condition is met | Test that condition |
| C | A narrower shared interest | Work together on that specific issue |
| D | Explicit conflict on a key decision | Clarify the objection and look for another route |
| U | Too little evidence | Ask before drawing conclusions |

A delegation can be A on funding and D on implementation. These tiers describe the fit between published proposals on one topic. They do not predict votes. The scanner also identifies potential bridge partners between groups.

**Scan the whole committee**

> Use $mun-scanner for NMUN NY-A 2027, UNEA, Thailand. Use my attached paper as the baseline. Read all published peer papers for this session and committee. Give me separate tiers for each topic, a coverage report and the first five conversations worth having. Show the evidence behind every recommendation.

**Find common ground**

> Use $mun-scanner. Compare the attached committee papers with Lebanon’s position. We prioritise local ownership and can compromise on reporting frequency. Find two groups with different approaches and identify a delegation that could bring them together. Explain what I should ask before assuming they agree.

**Check for late submissions**

> Use $mun-scanner. Revisit the official directory for the same session and committee as my previous scan. Identify new or revised papers, explain any tier changes and update my opening questions. Keep unresolved files visible.

Check [View Position Papers on the official NY page](https://www.nmun.org/conferences/new-york/prepare-for-committee/position-papers.html) for the actual NY-A and NY-B links. If publication is pending, the skill can analyse a supplied folder or help you define your priorities. It will not silently substitute another conference. See the [collection and review workflow](skills/mun-scanner/workflow.md).

### Position paper

Use [`$nmun-position-paper`](skills/nmun-position-paper/SKILL.md) with your delegation and guide to write both topics together with Codex. One prompt starts a [joint workshop](skills/nmun-position-paper/references/workshop.md): you read the Background Guide section by section, choose and read sources, decide on emphasis, position and partners, and approve the outline before any drafting. Codex writes the text from your decisions, and you approve or change each topic. Each stage ends with a few questions and waits for your answers. A decision log records what you decided. Formatting is automatic and needs no input. You can also review an existing draft or only generate the [LaTeX and PDF files](#position-papers).

**Start the workshop**

> Use $nmun-position-paper for Lebanon. Go through the attached guide with us section by section. Ask which aspects matter most to us before you suggest sources, and wait for our decisions before drafting.

**Review a joint draft**

> Use $nmun-position-paper. My co-delegate wrote topic two. Check whether our positions on financing agree across both topics. Quote the passages that need attention and suggest the smallest defensible edits.

**Check the export**

> Use $nmun-position-paper. Build a review PDF and editable LaTeX source. Ask for our names for private source comments. Compare the actual filename with the expected final name, verify the headings and flag missing AI disclosures.

### Speech

Use [`$mun-speech`](skills/mun-speech/SKILL.md) to adapt a position to the audience and the time available. Specify the stage of debate and what you want listeners to do. The skill estimates speaking time, marks a cut and keeps sources outside the spoken text.

**Set the agenda**

> Use $mun-speech. I represent Israel. Write a 60-second speech supporting topic two first, based on the attached guide and country brief. Acknowledge why another delegation might prefer topic one. Give me a three-line cue card.

**Respond to a concern**

> Use $mun-speech. Our partners say a new reporting requirement would burden small administrations. Draft a 45-second formal intervention that acknowledges the cost and invites discussion of existing reporting channels. Avoid referring to a specific working paper.

**Shorten a speech**

> Use $mun-speech. I timed this speech at seventy seconds and the Chair allows only 45. Preserve the strongest evidence and the invitation to partners. Show what you cut and leave time for a pause.

### Procedure

Use [`$mun-procedure`](skills/mun-procedure/SKILL.md) for a ruling, the wording of a motion or a comparison between similar moves. Include the committee and stage of debate. Ask for the rule number and what happens if the motion passes.

**Request a recess**

> Use $mun-procedure. We are in formal debate in UNEA. It is 14:10 and we want to resume at 14:25. What exactly should I say when recognised? Give me the vote required and the rule.

**Protect a speaking slot**

> Use $mun-procedure. I am on the speakers list. What happens to my turn if the committee closes the list? How would closing debate change the outcome?

**Check a special case**

> Use $mun-procedure. In the Security Council, can a permanent member block the proposed agenda order with a negative vote? Explain the threshold and cite the applicable rule.

### Negotiation

Use [`$mun-negotiation`](skills/mun-negotiation/SKILL.md) when groups agree on an objective but disagree on the means. It maps conditions, proposes questions and tracks which decisions still need consent. A signatory’s willingness to discuss a paper is separate from support for adoption.

**Find common ground**

> Use $mun-negotiation. During our suspension, one group wants annual reporting and another wants voluntary updates. Give me an opening question, a way to test each group’s concerns and two possible compromises in plain language.

**Merge two versions**

> Use $mun-negotiation. Compare these two working papers clause by clause. Keep the original IDs visible. Mark duplicates, differences in who pays and any change that would need fresh agreement. Leave the text untouched for now.

**Confirm the outcome**

> Use $mun-negotiation. Turn these discussion notes into a 30-second read-back for the group. Distinguish what we agreed, what we parked and who will check each open issue before the next meeting.

### Working paper

Use [`$mun-working-paper`](skills/mun-working-paper/SKILL.md) to learn the format or work with terms your group has already negotiated verbally. Before the conference, use it for research questions and practice on unrelated fictional cases. Once a draft resolution has been introduced, changes go through the amendment process.

**Prepare for negotiation**

> Use $mun-working-paper. Before our first session, help me identify what our group would need to decide about funding, implementation and reporting. Give me questions only. Leave all clause wording for the group.

**Draft from an agreement**

> Use $mun-working-paper. We are in informal debate. I’ve attached our verbally negotiated decisions and the official template. Draft only the agreed operative text. Leave the unresolved funding source out and list it as a question for the group.

**Review before circulation**

> Use $mun-working-paper. Check this working copy against the attached official form and the Dais instructions. Inspect opening verbs, punctuation, numbering, subclauses and signatures. Separate formatting fixes from changes that need another discussion.

### Voting

Use [`$mun-voting`](skills/mun-voting/SKILL.md) before voting begins to check eligibility, thresholds and the effect of proposed changes. Include the committee, attendance, voting status and any special decision rules. The skill shows the calculation and flags missing information.

**Check an amendment**

> Use $mun-voting. Our draft resolution has been introduced. All but one original sponsor approve a change to operative clause 4. The remaining sponsor is absent and cannot approve it. What steps must we take before voting begins?

**Test the arithmetic**

> Use $mun-voting. Assume an ordinary substantive majority, a valid quorum and no special rules. We expect 15 yes, 14 no and 6 eligible abstentions. Show the denominator and threshold. What changes if one yes becomes an abstention?

**Understand division**

> Use $mun-voting. A delegation wants to divide out operative clause 6. Walk me through both votes. Explain when the clause stays in the draft, becomes an annex or disappears.

### Practice

Use [`$mun-practice`](skills/mun-practice/SKILL.md) to rehearse without seeing the answer first. Choose a role and a time limit. The skill plays the Chair or a negotiating partner, gives feedback on your response and offers a second attempt.

**Try a first session**

> Use $mun-practice. I am a first-time delegate representing Thailand. Play the Chair for a five-minute rehearsal from roll call to agenda setting. Give me one decision at a time and wait for my answer.

**Defend a proposal**

> Use $mun-practice. Read my position paper and play a sceptical partner concerned about costs. Ask one difficult question. After I respond, point out one unsupported claim and let me try again.

**Debrief a difficult meeting**

> Use $mun-practice. Here are my notes from our last suspension. Identify one moment when I could have brought another delegation into the discussion. Replay that moment and let me choose different wording.

## In committee

Imagine two groups agree that local authorities should monitor restoration projects. One wants annual reporting. The other worries about the cost. The next step depends on where you are in committee.

**Before the first session** — Research existing reporting systems and prepare questions privately. Save discussions with other delegations for the conference.

**During a suspension** — Ask which data local authorities already collect. Once the group has negotiated the substance verbally, give the working paper skill the agreed terms. Leave unresolved reporting intervals out of the text until the group decides.

**After introduction** — Work from the assigned draft number. Use the amendment process for changes to operative text. The voting skill can explain which signatures and approvals you need.

**During voting** — Stop interdelegate communication. Use the voting brief you prepared beforehand.

NMUN prohibits pre-written resolutions and clauses, including AI-generated language that bypasses group negotiation. Use devices sparingly during formal debate. Save research and working paper revisions for informal time. See the [resolution policy](https://www.nmun.org/conferences/new-york/prepare-for-committee/committee-materials.html), the [Delegate Preparation Guide](https://www.nmun.org/assets/documents/nmun-delegate-prep-guide.pdf) and the [official working paper form](https://docs.google.com/document/d/11DwWzwqdjbNs09ygNcV7SdyrzqTXjsd9I7thtvKWDvs/edit?usp=sharing).

## Position papers

> Use $nmun-position-paper for Thailand in UNEA. Check the exact topic titles, our delegation’s official name and the filename. Ask who wrote the paper before you create the LaTeX source.

For example, a delegation representing Thailand in UNEA would use these filenames.

| File | Who should see it? |
| --- | --- |
| `UNEA_Thailand_DRAFT.pdf` | Your co-delegate and reviewers while you verify claims and revise the paper. |
| `UNEA_Thailand.tex` | Your instructor privately, if attribution is needed. Each author has a separate `% Author:` comment in the source. |
| `UNEA_Thailand.pdf` | The delegation lead for submission after human review. Author comments stay out of the PDF and its filename. |
| Research notes and working JSON | Keep these private. The JSON can contain author names. |

The template uses 10-point Arial, one-inch margins, two substantive pages and a disclosure-only third page. The generator checks the filename, layout and text against the working input. Confirm that the delegation reviewed the text, listed every AI tool used and accepts responsibility before final export.

## How review works

The skill uses the five criteria in the [NMUN Position Paper Guide](https://www.nmun.org/assets/documents/nmun-pp-guide.pdf). The weights guide revision. Only the conference decides awards.

| Criterion | Weight | Question for the second reader |
| --- | ---: | --- |
| Position | 35% | What should the committee do or preserve? |
| Supporting information | 25% | Which national action or document explains that choice? |
| International diplomacy | 15% | Why might a hesitant partner join? |
| Clarity and conciseness | 15% | Which sentence could we cut without losing meaning? |
| Overall impression | 10% | Do both topics sound like the same delegation? |

## Installation

With the Codex CLI, run these commands from a terminal and start a new session.

```sh
codex plugin marketplace add https://github.com/armins128/whu-nmun-skills.git
codex plugin add whu-mun@whu-mun
```

### Local installation

Download the [plugin ZIP](https://github.com/armins128/whu-nmun-skills/archive/refs/heads/main.zip) and extract it, or clone the repository.

```sh
git clone https://github.com/armins128/whu-nmun-skills.git WHU-MUN
```

Open the extracted repository root as a project in a Codex client that supports local plugin marketplaces. Look for **WHU-MUN** in the project marketplace, install it and start a fresh session. The marketplace lives in `.agents/plugins/marketplace.json`. Availability depends on client and workspace settings. If using the project directly, ask Codex to read [the delegate desk](skills/mun-delegate/SKILL.md) and follow its linked instructions. Keep the whole directory together.

### WHU course materials

Open the [WHU NMUN course reading folder on SharePoint](https://whu365-my.sharepoint.com/:f:/g/personal/armin_samadi_whu_edu/IgDRCveYb-jvRajtadHSA3a9AdtVwJktBLF4jmeSJaT4NlE) and sign in with your WHU account.

### Official NMUN New York materials

Use the [conference materials page](https://www.nmun.org/conferences/new-york/at-the-conference/general-information.html) to check for updated forms. The links below open the specific resources.

| Task | Official resources |
| --- | --- |
| Read or submit position papers | [Position Paper Guide (PDF)](https://www.nmun.org/assets/documents/nmun-pp-guide.pdf) · [Deadlines, submission and published papers](https://www.nmun.org/conferences/new-york/prepare-for-committee/position-papers.html) |
| Prepare for committee | [Delegate Preparation Guide (PDF)](https://www.nmun.org/assets/documents/nmun-delegate-prep-guide.pdf) · [Committees and topics](https://www.nmun.org/conferences/new-york/register-and-plan-your-trip/academic-tools/committees-and-topics.html) · [Committee materials and AI policy](https://www.nmun.org/conferences/new-york/prepare-for-committee/committee-materials.html) |
| Check procedure | [Full rules (PDF)](https://www.nmun.org/assets/documents/nmun-rules.pdf) · [Short form (PDF)](https://www.nmun.org/assets/documents/nmun-rules-short.pdf) · [Right of reply form](https://docs.google.com/document/d/1IfNcLIWP4Js4dFsN6Coew994XfIreCp5kw-PFVjZbWQ/edit?usp=sharing) |
| Draft and amend | [Working paper and resolution template](https://docs.google.com/document/d/11DwWzwqdjbNs09ygNcV7SdyrzqTXjsd9I7thtvKWDvs/edit?usp=sharing) · [Template tutorial](https://www.youtube.com/watch?v=V-R7az742n4) · [Amendment form](https://docs.google.com/document/d/1Bsz3ZRx8_as-b69BG_S-DAlDIH1pnB4AHwKQa_eCFL4/edit?usp=sharing) |
| Attend sessions | [Conference schedule](https://www.nmun.org/conferences/new-york/at-the-conference/conference-schedule.html) · [NMUN Hub](https://hub.nmun.org/#/) · [Conduct expectations](https://www.nmun.org/nmun-conduct-expectations.html) · [Award criteria](https://www.nmun.org/awards-criteria.html) |
| Check institutional authority | [UN Charter (PDF)](https://treaties.un.org/doc/publication/ctc/uncharter.pdf) · [General Assembly Handbook (PDF)](https://www.unitar.org/sites/default/files/media/publication/doc/un_pga_new_handbook_0.pdf) |

#### NY 2027 Background Guides

[CCPCJ](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-ccpcj.pdf) · [CPD](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-cpd.pdf) · [CSW](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-csw.pdf) · [ECA](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-eca.pdf) ·
[ECOSOC](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-ecosoc.pdf) · [GA1](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-ga1.pdf) · [GA2](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-ga2.pdf) · [GA3](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-ga3.pdf) ·
[HRC](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-hrc.pdf) · [IAEA](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-iaea.pdf) · [PBC](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-pbc.pdf) · [SC](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-sc.pdf) ·
[UNDP](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-undp.pdf) · [UNEA](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-unea.pdf) · [UNESCO](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-unesco.pdf) · [UNHCR](https://www.nmun.org/assets/documents/conferences/ny/nmunny27-bgg-unhcr.pdf)

### Local tools

The [source map](references/conference.md) points to the official documents. The plugin does not redistribute the reading folder. Attach the relevant guide, use the official links or set `WHU_MUN_READER` to your own folder with the NMUN PDFs and a `Background Guides` subfolder. With the repository directly inside the course reading folder, the search tool locates it automatically.

```sh
python -m pip install PyMuPDF requests beautifulsoup4
python scripts/lookup.py "Rule 28" --file nmun-rules
python scripts/lookup.py "mandate" --file UNEA
```

Use web access for up-to-date sources. The scanner requires requests, beautifulsoup4 and PyMuPDF. Keep downloaded papers and analysis outside the repository. The PDF lookup and build tools use Python 3.9 or later. PDF generation also needs XeLaTeX, fontspec, geometry and Arial with bold and italic variants. See [build instructions](skills/nmun-position-paper/references/output.md) for source-only export and verification. From the plugin root, run `python tests/check.py` to check the package and compile test files. Run `python tests/scanner.py` to test the scanner offline.

WHU-MUN is an independent teaching project. The current conference rules, committee-specific instructions and Dais rulings govern participation.
