#!/usr/bin/env python3
"""Validate the portable UltrantiSlop plugin package using the Python stdlib."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

PLUGIN_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$"
)


def _frontmatter_value(frontmatter: str, key: str) -> str | None:
    match = re.search(rf"(?m)^{re.escape(key)}:\s*(.*?)\s*$", frontmatter)
    if not match:
        return None
    value = match.group(1).strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        value = value[1:-1]
    return value.strip()


def validate(root: Path) -> list[str]:
    errors: list[str] = []
    manifest_path = root / "plugin.json"
    if not manifest_path.is_file():
        return ["plugin.json is missing"]
    try:
        manifest: Any = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        return [f"plugin.json cannot be read as UTF-8 JSON: {exc}"]
    if not isinstance(manifest, dict):
        return ["plugin.json must contain a JSON object"]
    if manifest.get("$schema") != PLUGIN_SCHEMA:
        errors.append(f"plugin.json $schema must equal {PLUGIN_SCHEMA}")
    name = manifest.get("name")
    if not isinstance(name, str) or not NAME_RE.fullmatch(name):
        errors.append("plugin.json name must be lowercase kebab-case")
    version = manifest.get("version")
    if not isinstance(version, str) or not SEMVER_RE.fullmatch(version):
        errors.append("plugin.json version must be strict SemVer")
    description = manifest.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append("plugin.json description must be a non-empty string")
    extensions = manifest.get("extensions")
    openai = extensions.get("com.openai") if isinstance(extensions, dict) else None
    interface = openai.get("interface") if isinstance(openai, dict) else None
    if not isinstance(interface, dict):
        errors.append("extensions.com.openai.interface must be an object")
    else:
        for field in ("displayName", "shortDescription", "longDescription", "developerName", "category"):
            value = interface.get(field)
            if not isinstance(value, str) or not value.strip():
                errors.append(f"interface.{field} must be a non-empty string")
        short = interface.get("shortDescription")
        if isinstance(short, str) and len(short) > 30:
            errors.append(f"interface.shortDescription is {len(short)} characters; maximum is 30")
        capabilities = interface.get("capabilities")
        if not isinstance(capabilities, list) or any(not isinstance(x, str) or not x.strip() for x in capabilities):
            errors.append("interface.capabilities must be an array of non-empty strings")
    skills_root = root / "skills"
    if not skills_root.is_dir():
        return errors + ["skills/ directory is missing"]
    skill_files = sorted(skills_root.glob("*/SKILL.md"))
    if not skill_files:
        errors.append("at least one skills/<name>/SKILL.md is required")
    names_seen: set[str] = set()
    for skill_file in skill_files:
        rel = skill_file.relative_to(root).as_posix()
        try:
            content = skill_file.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            errors.append(f"{rel}: cannot be read as UTF-8: {exc}")
            continue
        if skill_file.stat().st_size > 1024 * 1024:
            errors.append(f"{rel}: exceeds the 1 MiB skill limit")
        if not content.strip():
            errors.append(f"{rel}: file is empty")
            continue
        if not content.startswith("---\n"):
            errors.append(f"{rel}: YAML frontmatter must start on line 1")
            continue
        end = content.find("\n---", 4)
        if end == -1:
            errors.append(f"{rel}: YAML frontmatter closing delimiter is missing")
            continue
        frontmatter = content[4:end]
        skill_name = _frontmatter_value(frontmatter, "name")
        skill_description = _frontmatter_value(frontmatter, "description")
        if not skill_name or not NAME_RE.fullmatch(skill_name):
            errors.append(f"{rel}: name must be non-empty lowercase kebab-case")
        elif skill_name in names_seen:
            errors.append(f"{rel}: duplicate skill name {skill_name}")
        else:
            names_seen.add(skill_name)
        if not skill_description:
            errors.append(f"{rel}: description must be non-empty")
    expected = {p.name for p in skills_root.iterdir() if p.is_dir()}
    actual = {p.parent.name for p in skill_files}
    for missing in sorted(expected - actual):
        errors.append(f"skills/{missing}/ has no SKILL.md")
    return errors


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parents[1]
    errors = validate(root)
    if errors:
        print("FAIL: plugin package validation")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"PASS: validated {len(list((root / 'skills').glob('*/SKILL.md')))} skills in {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
