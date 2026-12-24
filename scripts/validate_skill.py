#!/usr/bin/env python3
"""Structural validator for Agent Skills (agentskills.io 2026 spec)."""
import argparse
import json
import pathlib
import re
import sys


def validate_skill(skill_dir: pathlib.Path) -> list[dict]:
    findings: list[dict] = []

    def add(sev: str, code: str, msg: str):
        findings.append({"severity": sev, "code": code, "message": msg})

    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        add("error", "missing_skill_md", f"Missing required file: {skill_md}")
        return findings

    text = skill_md.read_text(encoding="utf-8")
    lines = text.splitlines()

    fm_match = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", text, re.S)
    if not fm_match:
        add("error", "invalid_frontmatter", "SKILL.md must begin with YAML frontmatter enclosed in ---.")
        return findings

    fm = fm_match.group(1)

    name_m = re.search(r"^name:\s*(.+?)\s*$", fm, re.M)
    if not name_m:
        add("error", "missing_name", "Frontmatter missing required field: name")
    else:
        name = name_m.group(1).strip().strip('"\'')
        if len(name) > 64:
            add("error", "name_too_long", f"name '{name}' is {len(name)} chars (max 64).")
        if not re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", name):
            add("error", "invalid_name_format", f"name '{name}' must be lowercase alphanumeric + single hyphens only.")
        if name != skill_dir.name:
            add("error", "name_dir_mismatch", f"name '{name}' must exactly match folder '{skill_dir.name}'.")

    desc_m = re.search(r"^description:\s*(?:>-\s*\r?\n((?:[ \t]+.*\r?\n?)+)|(.+))$", fm, re.M)
    if not desc_m:
        add("error", "missing_description", "Frontmatter missing required field: description")
    else:
        desc = (
            " ".join(ln.strip() for ln in desc_m.group(1).splitlines())
            if desc_m.group(1)
            else desc_m.group(2).strip().strip('"\'')
        )
        if not desc:
            add("error", "empty_description", "description must be non-empty.")
        elif len(desc) > 1024:
            add("error", "description_too_long", f"description is {len(desc)} chars (max 1024).")

    compat_m = re.search(r"^compatibility:\s*(.+?)\s*$", fm, re.M)
    if compat_m:
        compat = compat_m.group(1).strip().strip('"\'')
        if len(compat) > 500:
            add("error", "compatibility_too_long", f"compatibility is {len(compat)} chars (max 500).")

    if len(lines) > 500:
        add("warning", "skill_md_long", f"SKILL.md has {len(lines)} lines (recommended < 500).")
    est_tokens = round(len(text.split()) * 1.35)
    if est_tokens > 5000:
        add("warning", "skill_md_tokens", f"SKILL.md is ~{est_tokens} tokens (recommended < 5000).")

    for link_m in re.finditer(r"\[[^\]]+\]\((\./[^)#]+)\)", text):
        rel = link_m.group(1)
        if "\\" in rel:
            add("error", "backslash_path", f"Use forward slashes in link: {rel}")
        target = (skill_dir / rel[2:]).resolve()
        if not target.exists():
            add("error", "broken_link", f"Relative link does not exist: {rel} -> {target}")

    evals_file = skill_dir / "evals" / "test_cases.json"
    if evals_file.is_file():
        try:
            data = json.loads(evals_file.read_text(encoding="utf-8"))
            cases = data.get("cases") if isinstance(data, dict) else data
            if not isinstance(cases, list) or not cases:
                add("error", "invalid_evals", "evals/test_cases.json must contain a non-empty list of cases.")
        except Exception as exc:
            add("error", "bad_evals_json", f"Failed to parse evals/test_cases.json: {exc}")

    return findings


def main() -> int:
    ap = argparse.ArgumentParser(description="Validate an Agent Skill package against 2026 spec rules.")
    ap.add_argument("skill_dir", nargs="?", default=str(pathlib.Path(__file__).resolve().parent.parent))
    ap.add_argument("--json", action="store_true", help="Output JSON report")
    args = ap.parse_args()

    sdir = pathlib.Path(args.skill_dir).resolve()
    findings = validate_skill(sdir)
    errors = [f for f in findings if f["severity"] == "error"]
    warns = [f for f in findings if f["severity"] == "warning"]

    if args.json:
        print(json.dumps({"ok": len(errors) == 0, "skill_dir": str(sdir), "errors": len(errors), "warnings": len(warns), "findings": findings}, indent=2))
    else:
        status = "PASS" if not errors else "FAIL"
        print(f"[{status}] {sdir.name}: {len(errors)} error(s), {len(warns)} warning(s)")
        for f in findings:
            print(f"  - [{f['severity'].upper()}] {f['code']}: {f['message']}")
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
