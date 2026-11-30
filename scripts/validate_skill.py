"""Validate the repository's portable skill metadata and local Markdown links."""
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"(?<!!)\[[^\]\n]+\]\(([^)\s]+)\)")
FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}


def validate_skill(directory: Path) -> list[str]:
    errors = []
    skill = directory / "SKILL.md"
    if not skill.is_file():
        return [f"Missing {skill}"]
    source = skill.read_text(encoding="utf-8")
    match = re.match(r"\A---\n(.*?)\n---\n(.+)", source, re.S)
    if not match:
        return ["Missing YAML frontmatter or Markdown body"]
    try:
        meta = yaml.safe_load(match[1])
    except yaml.YAMLError as exc:
        return [f"Invalid YAML: {exc}"]
    if not isinstance(meta, dict):
        return ["Frontmatter must be a mapping"]
    name = meta.get("name")
    if (not isinstance(name, str) or not 1 <= len(name) <= 64
            or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name)
            or name != directory.name):
        errors.append("Invalid skill name or directory mismatch")
    description = meta.get("description")
    if not isinstance(description, str) or not 1 <= len(description.strip()) <= 1024:
        errors.append("Description must contain 1–1024 characters")
    if set(meta) - FIELDS:
        errors.append(f"Unsupported metadata fields: {set(meta) - FIELDS}")
    if "metadata" in meta and (not isinstance(meta["metadata"], dict) or
            not all(isinstance(k, str) and isinstance(v, str) for k, v in meta["metadata"].items())):
        errors.append("Metadata must map strings to strings")
    for markdown in directory.rglob("*.md"):
        for target in LINK.findall(markdown.read_text(encoding="utf-8")):
            uri = urlsplit(target)
            if uri.scheme or uri.netloc or not uri.path:
                continue
            resolved = (markdown.parent / unquote(uri.path)).resolve()
            if not resolved.is_relative_to(directory.resolve()) or not resolved.exists():
                errors.append(f"Invalid local link in {markdown.name}: {target}")
    if (directory / "evals").exists():
        errors.append("Evaluation scenarios must stay outside the distributed skill")
    if meta.get("license") == "MIT" and not (directory / "LICENSE").is_file():
        errors.append("MIT license file missing from distributed skill")
    return errors


if __name__ == "__main__":
    directories = sorted(p for p in (ROOT / "skills").iterdir() if p.is_dir())
    if not directories:
        sys.exit("No skill directories discovered")
    failures = []
    for directory in directories:
        errors = validate_skill(directory)
        if errors:
            failures.extend(f"{directory.name}: {error}" for error in errors)
        else:
            print(f"PASS: {directory.name} — metadata and local references")
    if failures:
        sys.exit("\n".join(failures))
