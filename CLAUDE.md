# Legibility Reviewer

A Claude Code tool that reviews GiveWell writeups for reasoning transparency and legibility, then inserts feedback directly into the document.

## How It Works

Supports two input modes — the input type determines the review flow:

- **Google Docs URL** (contains `docs.google.com`) → reads via Google Workspace MCP, inserts inline `[REVIEW: ...]` annotations
- **Local `.docx` file path** → reads via Python script, inserts Word-native comments visible in Word's comment pane, saves a `-reviewed.docx` copy

### Steps (both modes)

1. User provides a Google Doc URL or `.docx` file path, plus the document type
2. Claude reads the document content (via MCP or `scripts/docx_review.py read`)
3. Claude evaluates the document against: guidelines (by doc type), personal feedback themes, and learned patterns from past reviewed documents
4. Claude inserts feedback into the document (inline annotations for Google Docs, Word-native comments for `.docx`)

## Document Types

The reviewer adjusts its expectations based on document type:

- **external-report** — Full GiveWell report intended for external audiences. Highest bar for legibility, reasoning transparency, sourcing, and structure.
- **internal-report** — Internal QEA or similar analysis for team consumption. Still expects clear reasoning chains and flagged uncertainties, but tolerates more shorthand and internal references.
- **quick-writeup** — Short-form internal analysis (e.g. a quick take, decision memo). Focus on whether key judgments are stated and supported. Don't nitpick structure.
- **slack-message** — Informal communication. Only flag things that would genuinely confuse a reader (e.g. ambiguous referents, missing context). Don't complain about acronyms, tone, or formatting.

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

- **Read mode**: `python scripts/docx_review.py read <path>` — extracts numbered paragraphs for review
- **Comment mode**: `python scripts/docx_review.py comment <input.docx> <output.docx> <comments.json>` — inserts Word-native comments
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

## Project Structure

```
legibility-reviewer/
  CLAUDE.md                 # This file — project instructions
  .gitignore
  scripts/
    docx_review.py          # Read and annotate .docx files with Word-native comments
  guidelines/               # GiveWell guidance docs, organized by type
    common.md               # Principles shared across all doc types
    external-report.md
    internal-report.md
    quick-writeup.md
    slack-message.md
  feedback/                 # PRIVATE — .gitignore'd, never committed
    themes.md               # Personal feedback themes from performance reviews
  examples/                 # PRIVATE — .gitignore'd, never committed
    <doc-name>.md           # Reviewer comments from specific past documents
  .claude/
    commands/
      review.md             # The /review slash command
      personalize.md        # The /personalize slash command
```

## Privacy

- `feedback/` contains personal performance review feedback and is `.gitignore`'d
- Never commit, display, or reference the contents of `feedback/` in outputs visible to others
- When this project is shared, each user adds their own `feedback/themes.md` locally

## Personalization

Users can train the reviewer on their personal feedback and past work using `/personalize <folder_url>`. This creates:
- `feedback/themes.md` — recurring legibility themes from performance reviews and feedback
- `examples/<doc-name>.md` — actual reviewer comments from past work products

Both directories are gitignored. See `.claude/commands/personalize.md` for details.

## Google Workspace MCP Usage

- Identify the user's Google Workspace email from their global CLAUDE.md. If not found, ask.
- Extract document IDs from Google Docs URLs (the string between `/d/` and `/edit`)
- Use `inspect_doc_structure` with `detailed=true` to get character indices before inserting annotations
- Comments via `create_document_comment` are document-level only (no anchoring) — use inline annotations instead
