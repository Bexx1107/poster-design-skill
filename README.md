# poster-design-skill

An Agent Skill (compliant with the `agentskills.io` 2026 specification) for creating tactile, layered, print- and cinema-grade graphic design instead of HTML/CSS web layouts or single flat AI prompts.

## Structure

```text
poster-design-skill/
├── SKILL.md                        # Core rules, custom typography doctrine, workflow, motion & copy rules
├── references/
│   ├── approved-recipes.md         # Reusable winning poster, collage, hang-tag, and deck patterns
│   └── anti-patterns-log.md        # Rejected patterns and the pivots that fixed them
├── scripts/
│   ├── validate_skill.py           # Structural validator for SKILL.md, links, and eval JSON
│   └── check_deliverable.py        # Deterministic checker for copy, font inventory, HTML, PDF, and MP4
├── assets/
│   └── svg-text-filters.svg        # Reusable crunchy ink-distress and outer-contour SVG filters
└── evals/
    └── test_cases.json             # Trigger/non-trigger prompts and pass/fail assertions
```

## Install

Clone directly into your agent's skills directory (the folder name matches `name: poster-design-skill` in `SKILL.md`):

```bash
git clone https://github.com/Bexx1107/poster-design-skill.git
```

Works across Antigravity, Claude Code, Codex, Cursor, and any runtime supporting `SKILL.md`.

## Quick Validation

```bash
python scripts/validate_skill.py
python scripts/check_deliverable.py --text "Your caption here"
python scripts/check_deliverable.py --html path/to/index.html --pdf out.pdf --mp4 out.mp4
```

## License

MIT. See [LICENSE](./LICENSE).
