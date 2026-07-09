---
name: daily-digest
description: Generate a structured daily Markdown digest from memory notes. Use when the user asks to create a daily digest, summarize today's notes, generate a journal entry, review today's decisions or lessons, or compile a daily summary from memory files. Also use when scheduling automated daily summaries.
license: MIT
compatibility: Requires Python 3.8+. Works with Claude Code, claude.ai, or any agent with local file system access.
metadata:
  author: AyushVerma7861
  version: "2.0.0"
---

# Daily Digest

Reads today's memory notes from `memory/YYYY-MM-DD.md`, extracts key sections (Decisions, Lessons, Actions, Questions), and writes a structured digest to `journals/digest/digest-YYYY-MM-DD.md`.

## Run the digest

```bash
python3 scripts/digest_daily.py
```

Output: `journals/digest/digest-YYYY-MM-DD.md`

## Expected memory file format

The script looks for these section headers in `memory/YYYY-MM-DD.md`:

```markdown
# 2026-07-08

Decision:
- Chose to use DuckDuckGo over Google for privacy-sensitive queries

Lesson:
- Always URL-encode special characters in search queries

Action:
- Register multi-search-engine skill on ProductClank

Question:
- Which skill category gets the most S6 points?
```

Each section is followed by bullet points (`-`). The script extracts and groups them into the digest.

## What gets generated

```markdown
# Daily Digest - 2026-07-08

## Summary
[First 5 lines of today's memory note]

## Decisions
- Chose to use DuckDuckGo over privacy-sensitive queries

## Lessons / Key Points
- Always URL-encode special characters

## Next Steps
- Register multi-search-engine skill on ProductClank

## Questions
- Which skill category gets the most S6 points?
```

## Automate with a scheduler

To run every day automatically, add a cron job:

```bash
# Run at 11:59 PM every day
59 23 * * * cd /path/to/project && python3 scripts/digest_daily.py
```

## Gotchas

- **File path convention** — The script expects to run from `skills/daily-digest/` and resolves `memory/` and `journals/` two levels up (i.e., at your project root). If your folder structure differs, edit the `base_dir` line in `digest_daily.py`.
- **Section headers are flexible** — The script matches `Decision`, `Lesson`, `Action`, `Question` (case-insensitive) and also French variants (`Décision`, `Leçon`, `Prochain`). Any of these work.
- **Missing memory file** — If no memory file exists for today, the digest will contain a placeholder message. This is expected behaviour, not an error.
- **Yesterday's file** — The script also checks yesterday's memory file for context but only uses today's file for the digest sections.
- **Output directory is auto-created** — `journals/digest/` is created automatically if it doesn't exist.
