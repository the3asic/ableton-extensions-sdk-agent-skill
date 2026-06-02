#!/usr/bin/env python3
"""Validate a portable SKILL.md directory."""
from __future__ import annotations

import re
import sys
from pathlib import Path


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith("---\n"):
        raise ValueError("SKILL.md must start with YAML frontmatter at byte 0")
    end = text.find("\n---", 4)
    if end == -1:
        raise ValueError("SKILL.md frontmatter is not closed")
    raw = text[4:end].strip().splitlines()
    data: dict[str, str] = {}
    for line in raw:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            raise ValueError(f"frontmatter line missing colon: {line!r}")
        key, value = line.split(":", 1)
        data[key.strip()] = value.strip().strip('"')
    return data


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path("skills/ableton-extensions-sdk")
    skill = root / "SKILL.md"
    errors: list[str] = []

    if not skill.exists():
        errors.append(f"missing {skill}")
    else:
        text = skill.read_text(encoding="utf-8")
        try:
            meta = parse_frontmatter(text)
            name = meta.get("name", "")
            desc = meta.get("description", "")
            if not name:
                errors.append("frontmatter missing name")
            if not desc:
                errors.append("frontmatter missing description")
            if name and name != root.name:
                errors.append(f"name {name!r} does not match folder {root.name!r}")
            if name and not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,62}[a-z0-9]", name):
                errors.append(f"name is not lowercase hyphenated: {name!r}")
            if len(desc) > 1024:
                errors.append(f"description too long: {len(desc)} chars")
            for trigger in ["Ableton", "Extensions SDK", ".ablx"]:
                if trigger.lower() not in desc.lower():
                    errors.append(f"description missing trigger {trigger!r}")
        except Exception as exc:
            errors.append(str(exc))

    for rel in [
        "references/source-policy.md",
        "references/sdk-overview.md",
        "references/project-structure.md",
        "references/api-index.md",
        "references/extension-patterns.md",
        "references/related-ableton-apis.md",
        "references/troubleshooting.md",
        "references/validation.md",
    ]:
        if not (root / rel).exists():
            errors.append(f"missing {rel}")

    if errors:
        print("Skill validation failed:")
        for err in errors:
            print(f"- {err}")
        return 1

    print(f"OK: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
