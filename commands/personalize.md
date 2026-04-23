Train the legibility reviewer on your personal feedback and past work products.

Usage: /personalize <google_drive_folder_url>

The folder should contain any combination of:
- **Feedback documents**: performance reviews, manager feedback, coaching notes, feedback compilations
- **Work products with reviewer comments**: Google Docs you wrote that have comments from colleagues or managers

## Steps

1. Identify the user's Google Workspace email (check global CLAUDE.md; if not found, ask)
2. Extract the folder ID from the Google Drive URL
3. List the folder contents using `list_drive_items`
4. For each Google Doc in the folder:
   a. Fetch the document content using `get_doc_content`
   b. Fetch all comments using `read_document_comments`
   c. Classify the document as either **feedback** or **work product**:
      - **Work product**: has substantive comments from people other than the document owner, and reads like an analytical document (QEA, BOTEC, investigation, check-in, report)
      - **Feedback**: reads like feedback directed at someone — mentions development areas, performance themes, strengths/weaknesses. Typically has few inline comments from others.
   d. If unsure, ask the user
5. Show the user the classification of all documents and ask for confirmation before proceeding
6. Process feedback documents:
   - Extract recurring themes about legibility and reasoning transparency
   - Distill into concrete DO/DON'T examples where possible
   - Write (or update) `~/.claude/skills/legibility-reviewer/feedback/themes.md`
7. Process work products:
   - For each document, extract comments from reviewers that relate to legibility, reasoning transparency, evidence assessment, structure, or clarity
   - Skip comments that are purely substantive (about the content/decision, not about how it's communicated)
   - Map each relevant comment to a theme (from `~/.claude/skills/legibility-reviewer/guidelines/common.md` or `~/.claude/skills/legibility-reviewer/feedback/themes.md`)
   - Write one file per document to `~/.claude/skills/legibility-reviewer/examples/<document-name-slug>.md`
8. Summarize what was created: number of themes extracted, number of example files, total reviewer comments captured

## Important
- Feedback and examples are personal — they stay in gitignored directories (`feedback/`, `examples/`)
- When updating `~/.claude/skills/legibility-reviewer/feedback/themes.md`, preserve any existing themes the user has already curated. Add new themes or enrich existing ones, but don't overwrite manual edits without asking.
- For work products, only extract comments relevant to legibility and reasoning transparency. Ignore comments about substantive disagreements, typos, or formatting.
- Each example file should include: document title, document ID, date, reviewer name, verbatim comment, theme mapping, type (positive/negative/suggestion), and a short lesson.
