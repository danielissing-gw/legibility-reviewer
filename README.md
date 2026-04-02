# Legibility Reviewer

A Claude Code skill that reviews your writeups for reasoning transparency and legibility, then inserts inline feedback directly into Google Docs.

Built for [GiveWell](https://www.givewell.org/) research workflows, but the principles apply to any analytical writing where you want a reader to be able to follow and evaluate your reasoning.

## Quick Start

### Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) installed
- [Hardened Google Workspace MCP](https://github.com/c0webster/hardened-google-workspace-mcp) configured and authenticated
- Your Google Workspace email in your global `~/.claude/CLAUDE.md` (e.g., `Email: you@org.com`)

### Usage

```
/review <google_doc_url> <document_type>
```

**Document types:**

| Type | Use for | Strictness |
|---|---|---|
| `external-report` | Published reports, grant pages | Highest — full sourcing, plain language, sensitivity analysis expected |
| `internal-report` | QEAs, BOTECs, investigation reports | High — clear reasoning chains, flagged uncertainties, but tolerates shorthand |
| `quick-writeup` | Short takes, decision memos, check-ins | Moderate — key judgments stated and supported; don't nitpick structure |
| `slack-message` | Slack posts, informal updates | Light — only flag things that would genuinely confuse a reader |

The reviewer reads your document, evaluates it against guidelines for that document type, and inserts `[REVIEW: ...]` annotations inline — formatted in red so they're easy to spot and remove.

## What It Checks

The reviewer evaluates documents against principles like:

- **Bottom line up front** — Is the conclusion stated early and clearly?
- **Reasoning structure** — Are claims supported with evidence and uncertainties named?
- **Confidence calibration** — Can the reader tell which parts are solid vs. uncertain?
- **Evidence transparency** — Are sources identified and depth of engagement disclosed?
- **Self-containedness** — Can the reader follow the argument without opening spreadsheets or footnotes?

See `guidelines/common.md` for the full set of principles, and `guidelines/<type>.md` for type-specific criteria.

## Personalization

Out of the box, the reviewer applies general legibility principles. But it works much better when trained on feedback you've actually received.

### Setup

1. Create a Google Drive folder containing:
   - **Feedback documents** — performance reviews, manager feedback, coaching notes
   - **Commented work products** — Google Docs you wrote that have reviewer comments from colleagues or managers

2. Run:
   ```
   /personalize <google_drive_folder_url>
   ```

The skill will:
- Read each document and classify it as feedback or a work product
- Extract recurring legibility themes from feedback into `feedback/themes.md`
- Extract reviewer comments from work products into `examples/<doc-name>.md`
- Show you the classification for confirmation before writing anything

These personal files stay local (gitignored) and are never committed.

### What personalization adds

- **Feedback themes** — patterns from your actual performance reviews (e.g., "always state the bottom line before the methodology," "don't use 'several studies' when you can name them")
- **Calibration examples** — real comments from real reviewers on your past work, so the tool learns what your reviewers care about and what "good" looks like in your context

## Project Structure

```
legibility-reviewer/
  README.md
  CLAUDE.md                   # Project instructions for Claude
  guidelines/                 # Shared review criteria (committed)
    common.md                 # Principles for all document types
    external-report.md
    internal-report.md
    quick-writeup.md
    slack-message.md
  feedback/                   # Personal — gitignored
    themes.md                 # Your feedback themes with DO/DON'T examples
  examples/                   # Personal — gitignored
    <doc-name>.md             # Reviewer comments from specific documents
  log.md                      # Review iteration log
  .claude/
    commands/
      review.md               # /review slash command
      personalize.md          # /personalize slash command
```

## Privacy

- `feedback/` and `examples/` are gitignored — personal feedback never leaves your machine
- The shared `guidelines/` are general principles anyone can use
- The reviewer reads your Google Docs via the Workspace MCP but does not store document content locally
