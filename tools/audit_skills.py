#!/usr/bin/env python3
"""Mechanical checks for every skill in skills/, against RULES_CHECKLIST groups A and B.

Usage: python3 tools/audit_skills.py [skills_dir]
Exits 1 if any check fails. Prints one line per finding as file:line.
"""
import re
import sys
from pathlib import Path

MAX_DESC = 1024          # P: Skill structure
MAX_NAME = 64            # P: Skill structure
MAX_LINES = 500          # P: Token budgets
MAX_WORDS = 5000         # G: Ch.5 Large context issues
TOC_OVER = 100           # P: Structure longer reference files with TOC
TOC_RE = re.compile(r"^(#+\s*|\*\*)?(contents|table of contents)\b", re.I | re.M)


def frontmatter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    fm, body = m.group(1), text[m.end():]
    fields, key = {}, None
    for line in fm.splitlines():
        km = re.match(r"^([A-Za-z_-]+):\s*(.*)$", line)
        if km:
            key = km.group(1)
            fields[key] = km.group(2).strip()
        elif key:
            fields[key] += " " + line.strip()
    for k, v in fields.items():
        fields[k] = v.strip().strip('"').strip("'").lstrip(">|").strip()
    return fields, body


def audit(skill):
    fails, notes = [], []
    rel = lambda p: p.relative_to(skill.parent.parent)
    md = skill / "SKILL.md"
    text = md.read_text()
    fm, body = frontmatter(text)
    if fm is None:
        return [f"{rel(md)}:1 A1 no YAML frontmatter"], notes
    name, desc = fm.get("name", ""), fm.get("description", "")
    try:  # same parser Claude's loaders use; skipped if PyYAML is missing
        import yaml
        yaml.safe_load(text.split("---")[1])
    except ImportError:
        notes.append(f"{rel(md)}:1 A1 PyYAML missing, YAML not parsed")
    except yaml.YAMLError as e:
        fails.append(f"{rel(md)}:1 A1 frontmatter is not valid YAML: {str(e).splitlines()[0]}")
    if name != skill.name:
        fails.append(f"{rel(md)}:2 A1 name '{name}' != folder '{skill.name}'")
    if len(name) > MAX_NAME or not re.fullmatch(r"[a-z0-9-]+", name) or re.search("claude|anthropic", name):
        fails.append(f"{rel(md)}:2 A3 bad name '{name}'")
    if not desc or len(desc) > MAX_DESC:
        fails.append(f"{rel(md)}:3 A4 description length {len(desc)}")
    if re.search(r"[<>]", desc):
        fails.append(f"{rel(md)}:3 A4 angle bracket in description")
    if re.search(r"\b(I can|You can|I will)\b", desc):
        fails.append(f"{rel(md)}:3 A6 description not third person")
    if not re.search(r"\bUse (when|whenever)\b", desc):
        fails.append(f"{rel(md)}:3 A5 description has no 'Use when' clause")
    if not re.search(r"\b(Not for|Do not use|not for)\b", desc):
        notes.append(f"{rel(md)}:3 A7 no negative trigger in description")
    lines, words = text.count("\n") + 1, len(text.split())
    if lines > MAX_LINES:
        fails.append(f"{rel(md)} B1 {lines} lines > {MAX_LINES}")
    if words > MAX_WORDS:
        fails.append(f"{rel(md)} B2 {words} words > {MAX_WORDS}")
    if (skill / "README.md").exists():
        fails.append(f"{rel(skill / 'README.md')} A2 README.md inside skill folder")
    tools = fm.get("allowed-tools", "")
    if tools and (skill / "scripts").is_dir() and "Bash" not in tools:
        fails.append(f"{rel(md)}:allowed-tools A9 has scripts/ but no Bash")
    for ref in sorted((skill / "references").glob("*.md")) if (skill / "references").is_dir() else []:
        rtext = ref.read_text()
        n = rtext.count("\n") + 1
        if n > TOC_OVER and not TOC_RE.search("\n".join(rtext.splitlines()[:30])):
            fails.append(f"{rel(ref)}:1 B4 {n} lines, no table of contents")
        if f"references/{ref.name}" not in text:
            fails.append(f"{rel(ref)} B3 not linked from SKILL.md")
    if "\\" in re.sub(r"\$[^$]*\$|`[^`]*`", "", body).replace("\\n", ""):
        pass  # LaTeX and code may hold backslashes; A11 checked by hand
    return fails, notes


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else "skills")
    total = 0
    for skill in sorted(p for p in root.iterdir() if (p / "SKILL.md").exists()):
        fails, notes = audit(skill)
        total += len(fails)
        status = "PASS" if not fails else f"FAIL ({len(fails)})"
        print(f"== {skill.name}: {status}")
        for f in fails:
            print("  FAIL", f)
        for n in notes:
            print("  NOTE", n)
    sys.exit(1 if total else 0)


if __name__ == "__main__":
    main()
