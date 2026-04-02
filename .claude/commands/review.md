Review a Google Doc for legibility and reasoning transparency.

Usage: /review <google_doc_url> <document_type>

Document types: external-report, internal-report, quick-writeup, slack-message

## Steps

1. Extract the document ID from the provided Google Docs URL (the string between `/d/` and `/edit`)
2. Read the document content using `get_doc_content`
3. Read the document structure using `inspect_doc_structure` with `detailed=true` to get character indices
4. Load the relevant guidelines from `guidelines/common.md` and `guidelines/<document_type>.md`
5. Load personal feedback themes from `feedback/themes.md` (if it exists and has content)
6. Load learned patterns from `examples/patterns.md` (if it exists and has content)
7. Analyze the document against all loaded criteria, adjusting strictness for the document type
8. For each issue found, insert a `[REVIEW: ...]` annotation inline:
   a. Work from bottom to top (highest index first) to preserve indices
   b. Insert the annotation text at the target index using `modify_doc_text`
   c. Apply formatting (red #CC0000, italic, 9pt) to the inserted range using a second `modify_doc_text` call
9. After all annotations are inserted, summarize what you found: number of issues by category, and the most important 2-3 items the author should address first
10. Log an entry in `log.md` with the document title, type, key feedback given, and leave space for user reaction and lessons learned

## Important
- Use `daniel.issing@givewell.org` as the Google Workspace email
- Do not modify the original document text — only insert `[REVIEW: ...]` annotations
- Keep each annotation concise (1-3 sentences)
- Be constructive, not nitpicky — focus on things that would genuinely help a reader understand the author's reasoning
