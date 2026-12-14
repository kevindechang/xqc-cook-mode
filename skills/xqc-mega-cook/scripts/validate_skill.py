#!/usr/bin/env python3
"""Offline validator for the xqc-mega-cook multi-platform Agent Skill & Plugin repository."""

import json
import re
import sys
from pathlib import Path

REQUIRED_MANIFESTS = [
    ".claude-plugin/plugin.json",
    ".claude-plugin/marketplace.json",
    ".codex-plugin/plugin.json",
    ".agents/plugins/marketplace.json",
    ".antigravity-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
    ".cursor-plugin/marketplace.json",
]


def validate_repo(repo_root: Path) -> list[str]:
    errors: list[str] = []
    skill_dir = repo_root / "skills" / "xqc-mega-cook"
    skill_md = skill_dir / "SKILL.md"
    cmd_md = repo_root / "commands" / "megacook.md"
    evals_json = repo_root / "evals" / "evals.json"
    cursor_rule = repo_root / "rules" / "xqc-mega-cook.mdc"

    if not skill_md.exists():
        return [f"Missing required file: {skill_md}"]

    content = skill_md.read_text(encoding="utf-8")
    lines = content.splitlines()

    fm_match = re.match(r"^---\n(.*?)\n---\n", content, re.DOTALL)
    if not fm_match:
        errors.append("SKILL.md is missing valid YAML frontmatter (--- ... ---).")
    else:
        fm = fm_match.group(1)
        if not re.search(r"^name:\s*xqc-mega-cook\s*$", fm, re.MULTILINE):
            errors.append("Frontmatter must declare 'name: xqc-mega-cook'.")
        if not re.search(r"^description:", fm, re.MULTILINE):
            errors.append("Frontmatter must declare 'description:'.")

    if len(lines) >= 500:
        errors.append(f"SKILL.md has {len(lines)} lines (should be <500 lines).")

    refs = set(re.findall(r"`((?:references|scripts|assets)/[^`]+)`", content))
    for rel in sorted(refs):
        target = skill_dir / rel
        if not target.exists():
            errors.append(f"Referenced file missing: {target}")
        elif target.stat().st_size == 0:
            errors.append(f"Referenced file is empty: {target}")

    if not cmd_md.exists():
        errors.append("Missing command file: commands/megacook.md")
    else:
        cmd_text = cmd_md.read_text(encoding="utf-8")
        if not re.match(r"^---\n.*?name:\s*megacook.*?description:.*?\n---\n", cmd_text, re.DOTALL):
            errors.append("commands/megacook.md missing valid frontmatter (name + description).")
        if "$ARGUMENTS" not in cmd_text:
            errors.append("commands/megacook.md should include $ARGUMENTS placeholder.")

    for rel in REQUIRED_MANIFESTS:
        path = repo_root / rel
        if not path.exists():
            errors.append(f"Missing plugin manifest: {rel}")
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if data.get("name") != "xqc-mega-cook":
                errors.append(f"{rel}: 'name' must be 'xqc-mega-cook'.")
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in {rel}: {exc}")

    if not cursor_rule.exists():
        errors.append("Missing Cursor rule: rules/xqc-mega-cook.mdc")
    else:
        rule_text = cursor_rule.read_text(encoding="utf-8")
        if not re.match(r"^---\n.*?description:.*?\n---\n", rule_text, re.DOTALL):
            errors.append("rules/xqc-mega-cook.mdc missing valid YAML frontmatter with description.")

    if not evals_json.exists():
        errors.append(f"Missing evals file: {evals_json}")
    else:
        try:
            data = json.loads(evals_json.read_text(encoding="utf-8"))
            if data.get("skill_name") != "xqc-mega-cook":
                errors.append("evals.json skill_name must be 'xqc-mega-cook'.")
            evals = data.get("evals", [])
            if len(evals) < 3:
                errors.append("evals.json should contain at least 3 eval cases.")
            for item in evals:
                for key in ("id", "prompt", "expected_output"):
                    if key not in item:
                        errors.append(f"Eval item missing key '{key}': {item}")
        except json.JSONDecodeError as exc:
            errors.append(f"Invalid JSON in evals.json: {exc}")

    return errors


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[3]
    errs = validate_repo(root)
    if errs:
        print("VALIDATION FAILED:")
        for error in errs:
            print(f"  - {error}")
        sys.exit(1)
    print(
        "VALIDATION PASSED: xqc-mega-cook skill, /megacook command, and Claude Code, "
        "Codex, Antigravity (agy), and Cursor plugin manifests are clean."
    )
