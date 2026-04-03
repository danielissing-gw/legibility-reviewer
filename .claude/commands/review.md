Review a Google Doc for legibility and reasoning transparency.

Usage: /review <google_doc_url> <document_type>

Document types: external-report, internal-report, quick-writeup, slack-message

## Calibration

Your default stance should be honest and skeptical, not generous.

- **Lead with problems.** The user wants to catch issues before a manager does. Ask "what's wrong with this?" before "what's right?"
- **Do NOT default to a positive framing.** If the document has serious problems, say so directly. "This report has fundamental legibility issues" is more useful than "this is solid on several fronts with a few areas to improve."
- **Summary vs. body consistency is critical.** Check whether the summary accurately represents the strength of evidence in the body. A confident summary built on weak evidence is one of the most important things to flag.
- **Evidence base quality comes first.** If the evidence base is thin (few studies, unpublished, doesn't directly test the program, not statistically significant), flag it prominently — don't bury it among secondary concerns.
- **Honest = constructive.** Being direct about serious problems IS constructive. "Constructive, not nitpicky" means don't flag trivial issues — it does NOT mean soften your assessment of real problems.
- **Don't grade on a curve.** Evaluate against the standard for the document type, not against what you imagine an average document looks like.

For external reports specifically: these represent GiveWell's reasoning to the public. The bar is highest. If a report would leave a thoughtful external reader unable to evaluate the reasoning, that is a fundamental failure — say so.

## Steps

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

## Important
- Do not modify the original document text — only insert `[REVIEW: ...]` annotations
- Keep each annotation concise (1-3 sentences)
- Focus on things that would genuinely help a reader understand the author's reasoning
- Do not try extra hard to find issues if there aren't any. If a document is solid, say so. But do not call a document solid if it isn't.
- **Annotation placement matters.** Each annotation must appear immediately after the text it's about. Misplaced annotations (appearing sentences or sections away from the critiqued text) are confusing and undermine the review. Take extra care with index calculations.
