#!/usr/bin/env python3
"""Read-only validation for skill structure, catalog sync and personal-info hygiene."""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FORBIDDEN = [
    r"C:\\Users\\",
    r"D:\\AI",
    r"SynologyDrive",
    r"巨冈",
    r"国泰海通",
    r"51994",
    r"Ricky",
]


def simple_fm(text: str):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end == -1:
        return None
    block = text[4:end]
    try:
        import yaml
        return yaml.safe_load(block)
    except ImportError:
        data = {}
        for line in block.splitlines():
            m = re.match(r"^(name|description|version):\s*(.+)$", line)
            if m:
                data[m.group(1)] = m.group(2).strip("'\"")
        return data


def main() -> int:
    errors = []
    skill_dirs = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    names = []
    for d in skill_dirs:
        sk = d / "SKILL.md"
        if not sk.exists():
            errors.append(f"Missing SKILL.md: {d.name}")
            continue
        text = sk.read_text(encoding="utf-8")
        fm = simple_fm(text)
        if not fm:
            errors.append(f"Invalid frontmatter: {d.name}")
            continue
        if fm.get("name") != d.name:
            errors.append(f"Name mismatch in {d.name}: {fm.get('name')}")
        if not str(fm.get("description", "")).strip():
            errors.append(f"Empty description: {d.name}")
        names.append(d.name)

    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    cat_names = sorted(item["name"] for item in catalog["skills"])
    if cat_names != sorted(names):
        errors.append("catalog.json is out of sync with skills/ directories")

    self_path = Path(__file__).resolve()
    for p in ROOT.rglob("*"):
        if p.is_file() and p.resolve() != self_path and ".git" not in p.parts and p.suffix.lower() in {".md", ".py", ".json", ".txt"}:
            content = p.read_text(encoding="utf-8", errors="ignore")
            for pat in FORBIDDEN:
                if re.search(pat, content, re.I):
                    errors.append(f"Forbidden pattern {pat!r} found in {p.relative_to(ROOT)}")

    if errors:
        print("VALIDATION FAILED:")
        for e in errors:
            print(" -", e)
        return 1
    print(f"ALL CHECKS PASSED ({len(names)} skills validated)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
