"""Validate repository skill entrypoints, metadata, and local reference links."""
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def validate(skill):
    name = skill.name
    if len(name) > 64 or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        raise ValueError("invalid skill directory name")
    content = (skill / "SKILL.md").read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", content, re.S)
    if not match or not match[2].strip():
        raise ValueError("missing frontmatter or instructions")
    meta = yaml.safe_load(match[1])
    if not isinstance(meta, dict) or set(meta) != {"name", "description"} or meta["name"] != name:
        raise ValueError("frontmatter must contain matching name and description")
    desc = meta["description"]
    if not isinstance(desc, str) or not desc.strip() or len(desc) > 1024 or any(c in desc for c in "<>"):
        raise ValueError("invalid description")
    ui = skill / "agents/openai.yaml"
    if ui.exists():
        data = yaml.safe_load(ui.read_text(encoding="utf-8"))
        interface = data.get("interface", {}) if isinstance(data, dict) else {}
        if not isinstance(interface, dict) or not all(isinstance(interface.get(k), str) and interface[k].strip() for k in ("display_name", "short_description")):
            raise ValueError("invalid OpenAI UI metadata")
    for link in re.findall(r"\]\((references/[^)\s]+)\)", match[2]):
        target = (skill / link).resolve()
        if not target.is_relative_to(skill.resolve()) or not target.is_file():
            raise ValueError(f"invalid reference: {link}")


def main():
    skills = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    if not skills:
        raise SystemExit("No skills found")
    failed = False
    for skill in skills:
        try:
            validate(skill)
        except (OSError, ValueError, yaml.YAMLError) as exc:
            print(f"FAIL {skill.name}: {exc}")
            failed = True
        else:
            print(f"PASS {skill.name}")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
