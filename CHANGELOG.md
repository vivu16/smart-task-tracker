# Changelog

All notable changes to `daily-digest` are documented here.

## [2.0.0] — 2026-07-08

### Added
- Full AgentSkills-compliant SKILL.md with YAML frontmatter (`name`, `description`, `license`, `compatibility`, `metadata`)
- `QUICKSTART.md` — step-by-step setup guide
- `README.md` — full project overview with install instructions
- Gotchas section in SKILL.md covering file path conventions, missing memory files, and section header variants
- Example memory file format and example digest output in SKILL.md
- Cron job example for automated daily scheduling
- Author metadata: Elara Voss (`vivu16`)

### Changed
- Rewrote `digest_daily.py` — cleaner `extract_section()` accepting multiple markers in one call
- Removed French output labels — digest now always writes in English regardless of input language
- French section headers (`Décision`, `Leçon`, `Prochain`) still recognised as input but mapped to English output sections
- Added `✓` success confirmation message on completion
- Script docstring updated with author and version

### Fixed
- Unused `text_yest` variable assignment now has an explanatory comment

## [1.0.0] — Original release

- Initial digest generator for Clawdbot
- Reads `memory/YYYY-MM-DD.md` and writes `journals/digest/digest-YYYY-MM-DD.md`
- Supports English and French section headers
- No frontmatter — plain text SKILL.md
