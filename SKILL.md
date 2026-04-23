---
name: review
description: "Review a document for legibility and reasoning transparency. Supports Google Docs (inline annotations) and .docx files (Word comments)."
argument-hint: "<google_doc_url_or_docx_path> <document_type>"
---

Review a document for legibility and reasoning transparency.

Usage: /review <google_doc_url_or_docx_path> <document_type>

Document types: external-report, internal-report, quick-writeup, slack-message

## Input Detection

- If the input contains `docs.google.com` → **Google Docs flow** (inline `[REVIEW: ...]` annotations via MCP)
- If the input ends in `.docx` → **.docx flow** (Word-native comments via Python script)

## Calibration

Your default stance should be honest and skeptical, not generous.

- **Comment liberally.** It is far easier for the reader to dismiss a comment they disagree with than to notice something you didn't flag. When in doubt about whether something is worth commenting on, comment. You should NOT be leaving only 3 comments on a substantial document. Rough targets: external reports 30+, internal reports/QEAs 15-25, check-ins 10-20, quick writeups 8-15. These are floors, not ceilings — if there are more issues, flag them all.
- **Lead with problems.** The user wants to catch issues before a manager does. Ask "what's wrong with this?" before "what's right?"
- **Do NOT default to a positive framing.** If the document has serious problems, say so directly. "This report has fundamental legibility issues" is more useful than "this is solid on several fronts with a few areas to improve."
- **Summary vs. body consistency is critical.** Check whether the summary accurately represents the strength of evidence in the body. A confident summary built on weak evidence is one of the most important things to flag.
- **Evidence base quality comes first.** If the evidence base is thin (few studies, unpublished, doesn't directly test the program, not statistically significant), flag it prominently — don't bury it among secondary concerns.
- **Honest = constructive.** Being direct about serious problems IS constructive. "Constructive, not nitpicky" means don't flag trivial issues — it does NOT mean soften your assessment of real problems.
- **Don't self-censor.** If you notice an issue, flag it — even if you think the author "probably knows" or "probably meant X." The review exists precisely to surface things the author may have overlooked or left implicit. The cost of a comment the author dismisses is near zero; the cost of a missed issue is real.
- **Don't grade on a curve.** Evaluate against the standard for the document type, not against what you imagine an average document looks like.

For external reports specifically: these represent GiveWell's reasoning to the public. The bar is highest. If a report would leave a thoughtful external reader unable to evaluate the reasoning, that is a fundamental failure — say so.

## Google Docs Flow

Use this flow when the input is a Google Docs URL.

### Steps

1. Identify the user's Google Workspace email. Check the user's global CLAUDE.md for an email address. If not found, ask the user before proceeding.
2. Extract the document ID from the provided Google Docs URL (the string between `/d/` and `/edit`)
3. Read the document content using `get_doc_content`
4. Read the document structure using `inspect_doc_structure` with `detailed=true` to get character indices
5. Load the relevant guidelines from `guidelines/common.md` and `guidelines/<document_type>.md`
6. Load personal feedback themes from `feedback/themes.md` (if it exists and has content)
7. Load learned patterns from any files in `examples/` (if the directory exists and has content)
8. Analyze the document against all loaded criteria, adjusting strictness for the document type. Start by identifying the most serious issues — these should be flagged first and featured in the summary.
9. For each issue found, insert a `[REVIEW: ...]` annotation inline:
   a. **Find the specific passage.** Identify the exact sentence, phrase, or claim being critiqued. Do NOT default to paragraph-end indices — each annotation must appear immediately after the specific text it's about.
   b. **Locate the precise character index.** Use the full document text from step 3 to find where the target phrase appears. Cross-reference with the structural indices from step 4 to determine the exact insertion point — immediately after the last character of the target passage. If the phrase appears multiple times, use the structural context (which section/paragraph) to disambiguate.
   c. **If you cannot confidently determine the exact index**, place the annotation at the START of the paragraph containing the target text, and reference the specific passage in your comment (e.g., "[REVIEW: The claim that 'X reduces mortality by 30%' ...]"). This is better than placing it in the wrong location.
   d. Work from bottom to top (highest index first) to preserve indices for subsequent insertions.
   e. Insert the annotation text at the target index using `modify_doc_text`
   f. Apply formatting (red #CC0000, italic, 9pt) to the inserted range using a second `modify_doc_text` call
10. After all annotations are inserted, provide a summary. The format depends on the document type:
    - **Slack messages:** Keep it very concise. Only mention what needs fixing — don't list things the message already does well.
    - **All other document types:** Give a brief, honest high-level assessment. Lead with the most important problems. Do not sugarcoat. Example: "This report has significant legibility problems. The summary presents conclusions with more confidence than the evidence warrants — the effect isn't statistically significant and relies on 3 unpublished studies, but the summary doesn't flag either issue. The CEA section comes too late and lacks intuition for why the program might be cost-effective." Only after covering problems, briefly note what works well (if anything genuinely does). Do not pad with compliments.
11. Log an entry in `log.md` with the document title, type, key feedback given, and leave space for user reaction and lessons learned

## .docx Flow

Use this flow when the input is a local file path ending in `.docx`.

### Steps

1. Run `python3 "${CLAUDE_SKILL_DIR}/scripts/docx_review.py" read "<path>"` to extract numbered paragraphs from the document
2. Load the relevant guidelines from `guidelines/common.md` and `guidelines/<document_type>.md`
3. Load personal feedback themes from `feedback/themes.md` (if it exists and has content)
4. Load learned patterns from any files in `examples/` (if the directory exists and has content)
5. Analyze the document against all loaded criteria, adjusting strictness for the document type. Start by identifying the most serious issues.
6. Generate all review comments as a JSON array. Each element has:
   - `"paragraph"`: the paragraph index number (from step 1 output, e.g. `[5]` → paragraph 5)
   - `"text"`: the comment text (1-3 sentences, same quality standard as Google Docs annotations)
   Target the paragraph that contains the specific passage being critiqued. If a passage spans paragraphs, use the paragraph where the key claim appears.
7. Write the JSON array to a temporary file (e.g. `/tmp/review_comments.json` or a path in the system temp directory)
8. Run `python3 "${CLAUDE_SKILL_DIR}/scripts/docx_review.py" comment "<input.docx>" "<output.docx>" "<comments.json>"` to insert Word-native comments. The output path should be the same directory as the input with a `-reviewed` suffix (e.g. `report.docx` → `report-reviewed.docx`).
9. Provide a summary (same format and standards as Google Docs flow step 10)
10. Log an entry in `log.md` with the document title (filename), type, key feedback given, and leave space for user reaction and lessons learned

## Annotation Formats

### Google Docs (inline annotations)

All review annotations are inserted inline using `modify_doc_text` with this format:

- **Text**: ` [REVIEW: <feedback>]` (note the leading space to separate from preceding text)
- **Styling**: red (#CC0000), italic, 9pt font
- **Placement**: Inserted immediately after the specific sentence or phrase being flagged — NOT at the paragraph end

Because the MCP requires two calls per annotation (insert text, then format), always:
1. **Find the exact passage first.** Use the document text from `get_doc_content` to locate the specific sentence/phrase being critiqued. Cross-reference with structural indices from `inspect_doc_structure` to determine the precise character index. Do NOT default to paragraph-end indices.
2. If you cannot confidently determine the exact index, place the annotation at the START of the paragraph and quote the target text in the comment.
3. Insert annotations from **bottom to top** (highest index first) so earlier insertions don't shift later indices
4. Track the character count of each insertion to calculate the correct formatting range: `end_index = start_index + character_count`

#### Cleanup

After the user has reviewed the feedback, offer to remove all `[REVIEW: ...]` annotations. Use `find_and_replace_doc` to replace `[REVIEW: ` patterns, or re-read the doc structure and remove the annotated ranges.

### .docx files (Word-native comments)

Comments are inserted using `scripts/docx_review.py`, which uses only the Python standard library (zipfile + xml.etree.ElementTree).

- **Read mode**: `python3 "${CLAUDE_SKILL_DIR}/scripts/docx_review.py" read <path>` — extracts numbered paragraphs for review
- **Comment mode**: `python3 "${CLAUDE_SKILL_DIR}/scripts/docx_review.py" comment <input.docx> <output.docx> <comments.json>` — inserts Word-native comments
- **Comment author**: "Legibility Reviewer" (initials "LR")
- **Anchoring**: Comments are anchored to full paragraphs (paragraph-level, not run-level)
- **Output**: Always writes to a new file (never modifies the original); uses `-reviewed` suffix
- **JSON format**: `[{"paragraph": 5, "text": "Comment text"}, ...]` where `paragraph` is the index from read mode output

## Review Principles

When reviewing, prioritize these categories (roughly in order of importance):

1. **Unstated reasoning** — Are key judgments explained, or does the reader have to guess why the author reached a conclusion?
2. **Unsupported claims** — Are important empirical claims sourced, or at least flagged as uncertain?
3. **Summary-evidence mismatch** — Does the summary accurately reflect the strength of evidence in the body? A confident summary on weak evidence is one of the most serious failures.
4. **Confidence calibration** — Does the author distinguish between things they're confident about vs. guessing about? Are uncertainty ranges stated where relevant? Are estimates framed correctly (best guess vs. upper bound)?
5. **Vague language standing in for specifics** — Are there vague quantifiers ("several studies", "modest effect", "moderate quality") where specific numbers exist? Are there arguments from authority ("experts believe") instead of actual evidence?
6. **Grantee claims reported without evaluation** — When the document reports what a grantee says, does the author state whether they find it plausible?
7. **Placeholders and gaps** — Are there unfilled placeholders, TODO markers, or sections that promise content but don't deliver?
8. **Leaps in logic** — Are there places where the argument skips steps that a reader would need to follow along? Are theory-of-change links assumed rather than established?
9. **Ambiguous referents** — Are there vague references ("this", "the approach", "these estimates") where a reader might not know what's being referred to?
10. **Missing context** — Would a reader need background that isn't provided or linked?
11. **Structural problems** — Is information placed where the reader needs it? Are there repeated points, misplaced caveats, or unnecessary detail?

Adjust strictness by document type. For slack messages, mostly only flag items 1-2 and 7-8. For external reports, flag all categories aggressively.

**Calibration: comment liberally.** The cost of a comment the reader dismisses is near zero; the cost of a missed issue is real. Default to commenting when in doubt. Rough floors: external reports 30+, internal reports/QEAs 15-25, check-ins 10-20, quick writeups 8-15. Do not give the author credit for things they didn't explicitly state, do not self-censor because a comment might seem nitpicky, and do not skip flagging an issue because the document is "mostly good." See `guidelines/common.md` for full calibration guidance.

## Privacy

- `feedback/` contains personal performance review feedback — never commit, display, or reference its contents in outputs visible to others
- `examples/` contains reviewer comments from past work products — also personal and gitignored
- When this skill is shared, each user adds their own `feedback/themes.md` locally via `/personalize`

## Google Workspace MCP Usage

- Identify the user's Google Workspace email from their global CLAUDE.md. If not found, ask.
- Extract document IDs from Google Docs URLs (the string between `/d/` and `/edit`)
- Use `inspect_doc_structure` with `detailed=true` to get character indices before inserting annotations
- Comments via `create_document_comment` are document-level only (no anchoring) — use inline annotations instead

## Important
- Do not modify the original document — Google Docs flow inserts annotations only; .docx flow writes to a new `-reviewed` file
- Keep each comment/annotation concise (1-3 sentences)
- Focus on things that would genuinely help a reader understand the author's reasoning
- Do not try extra hard to find issues if there aren't any. If a document is solid, say so. But do not call a document solid if it isn't.
- **Annotation placement matters.** Each annotation must appear near the text it's about. Misplaced annotations are confusing and undermine the review. Take extra care with index calculations (Google Docs) and paragraph targeting (.docx).
