# Legibility Reviewer

A Claude Code skill that reviews your writeups for reasoning transparency and legibility, then inserts inline feedback directly into Google Docs or .docx files.

Built for [GiveWell](https://www.givewell.org/) research workflows, but the principles apply to any analytical writing where you want a reader to be able to follow and evaluate your reasoning.

## Installation

### Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) installed
- [Hardened Google Workspace MCP](https://github.com/c0webster/hardened-google-workspace-mcp) configured and authenticated
- Your Google Workspace email in your global `~/.claude/CLAUDE.md` (e.g., `Email: you@org.com`)

### Setup

```bash
git clone <repo-url> ~/.claude/skills/legibility-reviewer
cd ~/.claude/skills/legibility-reviewer
./install.sh
```

This installs:
- `/review` as a skill (via `~/.claude/skills/legibility-reviewer/SKILL.md`)
- `/personalize` as a global command (copied to `~/.claude/commands/personalize.md`)

Both commands work from any directory.

## Usage

### /review

```
/review <google_doc_url_or_docx_path> <document_type>
```

**Document types:**

| Type | Use for | Strictness |
|---|---|---|
| `external-report` | Published reports, grant pages | Highest — full sourcing, plain language, sensitivity analysis expected |
| `internal-report` | QEAs, BOTECs, investigation reports | High — clear reasoning chains, flagged uncertainties, but tolerates shorthand |
| `quick-writeup` | Short takes, decision memos, check-ins | Moderate — key judgments stated and supported; don't nitpick structure |
| `slack-message` | Slack posts, informal updates | Light — only flag things that would genuinely confuse a reader |

**Google Docs:** The reviewer reads your document, evaluates it against guidelines for that document type, and inserts `[REVIEW: ...]` annotations inline — formatted in red so they're easy to spot and remove.

**.docx files:** The reviewer reads your document and inserts Word-native comments visible in Word's comment pane, saving a `-reviewed.docx` copy.

### /personalize

```
/personalize <google_drive_folder_url>
```

Train the reviewer on your personal feedback and past work. Create a Google Drive folder containing feedback documents (performance reviews, coaching notes) and/or commented work products, then run `/personalize` to extract:

- `feedback/themes.md` — recurring legibility themes with DO/DON'T examples
- `examples/<doc-name>.md` — real reviewer comments from your past work

These personal files stay local (gitignored) and are never committed.

## What It Checks

The reviewer evaluates documents against principles like:

- **Bottom line up front** — Is the conclusion stated early and clearly?
- **Reasoning structure** — Are claims supported with evidence and uncertainties named?
- **Confidence calibration** — Can the reader tell which parts are solid vs. uncertain?
- **Evidence transparency** — Are sources identified and depth of engagement disclosed?
- **Self-containedness** — Can the reader follow the argument without opening spreadsheets or footnotes?

See `guidelines/common.md` for the full set of principles, and `guidelines/<type>.md` for type-specific criteria.

## Project Structure

```
legibility-reviewer/
  SKILL.md                    # /review skill entry point
  install.sh                  # Installation script
  README.md
  .gitignore
  commands/
    personalize.md            # /personalize command (installed to ~/.claude/commands/)
  scripts/
    docx_review.py            # .docx annotation script
  guidelines/                 # Shared review criteria (committed)
    common.md
    external-report.md
    internal-report.md
    quick-writeup.md
    slack-message.md
  feedback/                   # Personal — gitignored
    themes.md
  examples/                   # Personal — gitignored
    <doc-name>.md
```

## Privacy

- `feedback/` and `examples/` are gitignored — personal feedback never leaves your machine
- The shared `guidelines/` are general principles anyone can use
- The reviewer reads your Google Docs via the Workspace MCP but does not store document content locally
