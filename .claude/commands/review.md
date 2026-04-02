Review a Google Doc for legibility and reasoning transparency.

Usage: /review <google_doc_url> <document_type>

Document types: external-report, internal-report, quick-writeup, slack-message

## Steps

1. Extract the document ID from the provided Google Docs URL (the string between `/d/` and `/edit`)
2. Read the document content using `get_doc_content`
3. Read the document structure using `inspect_doc_structure` with `detailed=true` to get character indices
4. Load the relevant guidelines from `guidelines/common.md` and `guidelines/<document_type>.md`
5. Load personal feedback themes from `feedback/themes.md` (if it exists and has content)
6. Load learned patterns from any files in `examples/` (if the directory exists and has content)
7. Analyze the document against all loaded criteria, adjusting strictness for the document type
8. For each issue found, insert a `[REVIEW: ...]` annotation inline:
   a. Work from bottom to top (highest index first) to preserve indices
   b. Insert the annotation text at the target index using `modify_doc_text`
   c. Apply formatting (red #CC0000, italic, 9pt) to the inserted range using a second `modify_doc_text` call
9. After all annotations are inserted, provide a summary. The format depends on the document type:
   - **Slack messages:** Keep it very concise. Only mention what needs fixing — don't list things the message already does well.
   - **All other document types:** Give a brief high-level assessment of where the document is at. Not a laundry list of every paragraph, but an honest take: e.g., "This document isn't far from being ready. What's already strong: pyramid structure, clear bottom line, good sourcing. What still needs work: several unsourced claims in section 3, CEA logic hard to follow without opening the spreadsheet." Don't sugarcoat, but don't nitpick either.
10. Log an entry in `log.md` with the document title, type, key feedback given, and leave space for user reaction and lessons learned

## Important
- Identify the user's Google Workspace email. Check the user's global CLAUDE.md for an email address. If not found, ask the user before proceeding.
- Do not modify the original document text — only insert `[REVIEW: ...]` annotations
- Keep each annotation concise (1-3 sentences)
- Be constructive, not nitpicky — focus on things that would genuinely help a reader understand the author's reasoning
- Do not try extra hard to find issues if there aren't any. If a document is solid, say so.
