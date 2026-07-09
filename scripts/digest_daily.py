#!/usr/bin/env python3
"""Daily digest generator.

Author: AyushVerma7861
Version: 2.0.0

Generates journals/digest/digest-YYYY-MM-DD.md by extracting key sections
from memory/YYYY-MM-DD.md (Decisions, Lessons, Actions, Questions).
"""

from datetime import date, timedelta
import os
import re


def read_text(path):
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return ''


def extract_section(text, *markers):
    """Extract bullet items under any of the given section markers."""
    lines = text.splitlines()
    collecting = False
    items = []
    pattern = '|'.join(re.escape(m) for m in markers)
    for line in lines:
        if re.match(rf"^\s*({pattern})\s*:?", line, flags=re.IGNORECASE):
            collecting = True
            continue
        if collecting:
            if line.strip().startswith('-'):
                items.append(line.strip().lstrip('- ').rstrip())
            elif line.strip() == '' or line.strip().startswith('#'):
                break
            else:
                if items:
                    items[-1] += ' ' + line.strip()
                elif line.strip():
                    items.append(line.strip())
    return items


def gather_digest(base_dir, today):
    yesterday = today - timedelta(days=1)

    mem_today = os.path.join(base_dir, 'memory', f"{today.isoformat()}.md")
    mem_yest  = os.path.join(base_dir, 'memory', f"{yesterday.isoformat()}.md")

    text_today = read_text(mem_today)
    read_text(mem_yest)  # available for future use

    decisions = extract_section(text_today, 'Decision', 'Décision')
    lessons   = extract_section(text_today, 'Lesson', 'Leçon')
    actions   = extract_section(text_today, 'Action', 'Prochain')
    questions = extract_section(text_today, 'Question')

    # Use only plain-text lines (skip headers, bullets, section labels) as summary
    summary_lines = [
        l.strip() for l in text_today.strip().splitlines()
        if l.strip()
        and not l.strip().startswith('#')
        and not l.strip().startswith('-')
        and not re.match(r'^(Decision|Lesson|Action|Question|Décision|Leçon|Prochain)\s*:?', l.strip(), re.IGNORECASE)
    ][:3]
    summary_text = ' '.join(summary_lines)

    parts = []
    if summary_text:
        parts.append(f"## Summary\n{summary_text}")
    if decisions:
        parts.append("## Decisions\n" + '\n'.join(f"- {i}" for i in decisions))
    if lessons:
        parts.append("## Lessons / Key Points\n" + '\n'.join(f"- {i}" for i in lessons))
    if actions:
        parts.append("## Next Steps\n" + '\n'.join(f"- {i}" for i in actions))
    if questions:
        parts.append("## Questions\n" + '\n'.join(f"- {i}" for i in questions))

    if not parts:
        parts.append("## Digest\nNo structured entries found in memory for today.")

    content = f"# Daily Digest - {today.isoformat()}\n\n" + '\n\n'.join(parts)
    return today.isoformat(), content


def main():
    script_dir = os.path.dirname(os.path.realpath(__file__))
    # Resolves two levels up from scripts/ to your project root
    base_dir = os.path.abspath(os.path.join(script_dir, '..', '..', '..'))
    today = date.today()

    date_str, content = gather_digest(base_dir, today)
    out_dir = os.path.join(base_dir, 'journals', 'digest')
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, f"digest-{date_str}.md")

    with open(out_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"✓ Digest written to {out_path}")


if __name__ == '__main__':
    main()
