# Quickstart — daily-digest

Get the skill running in under 5 minutes.

## 1. Load the skill

Point your agent at `SKILL.md`. In most agent environments:

```
.agents/skills/daily-digest/SKILL.md
```

Or fetch it raw and pass it to your agent's skill loader:

```bash
curl -s https://raw.githubusercontent.com/vivu16/daily-digest/main/SKILL.md
```

## 2. Set up your memory file

Create a `memory/` folder at your project root and add today's note:

```bash
mkdir -p memory
touch memory/$(date +%Y-%m-%d).md
```

Add entries using any of these section headers:

```markdown
# 2026-07-08

Decision:
- Your decision here

Lesson:
- Something you learned today

Action:
- Next step to take

Question:
- An open question to revisit
```

## 3. Run the digest

```bash
python3 scripts/digest_daily.py
```

Expected output:

```
✓ Digest written to journals/digest/digest-2026-07-08.md
```

## 4. Read your digest

Open `journals/digest/digest-YYYY-MM-DD.md`:

```markdown
# Daily Digest - 2026-07-08

## Summary
...

## Decisions
- Your decision here

## Lessons / Key Points
- Something you learned today

## Next Steps
- Next step to take

## Questions
- An open question to revisit
```

## 5. Automate it (optional)

Schedule the digest to run every night at 11:59 PM:

```bash
59 23 * * * cd /path/to/your/project && python3 skills/daily-digest/scripts/digest_daily.py
```

## Requirements

- Python 3.8+
- No external dependencies — uses only the standard library
