#!/usr/bin/env python3
"""Check that the plugin manifests, skills and README agree with each other.

Usage: python3 scripts/check_packaging.py [REPO_ROOT]

Prints one line per problem. Exit code 0 means no problems, 1 means problems.
Uses only the Python standard library.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

SCHEMA_URL = "https://agent-plugins.org/schemas/1.1.0/plugin.schema.json"
ALLOWED_PLUGIN_FIELDS = {
    "$schema", "name", "displayName", "version", "description", "author",
    "homepage", "repository", "license", "privacyPolicyUrl",
    "termsOfServiceUrl", "keywords", "extensions",
}
# The five manifest files that every release must carry.
MANIFESTS = (
    "plugin.json",
    ".claude-plugin/marketplace.json",
    ".agents/plugins/marketplace.json",
    ".cursor-plugin/marketplace.json",
    "gemini-extension.json",
)
OPTIONAL_MANIFESTS = (".claude-plugin/plugin.json",)
SKIPPED_DIRS = {"docs", "node_modules"}  # folders whose markdown files are not checked
BLOCK_MARKERS = {">", "|", ">-", "|-", ">+", "|+"}  # YAML multi-line value markers
SKILL_NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
BOM = chr(0xFEFF)  # byte-order mark: an invisible character some editors put first


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Read a leading '---' block of single-line 'key: value' pairs.

    Returns None when the block is missing or never closed.
    """
    lines = text.lstrip(BOM).replace("\r\n", "\n").split("\n")
    if not lines or lines[0].strip() != "---":
        return None
    result: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            return result
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        result[key.strip()] = value
    return None


def check_skills(skills_dir: Path) -> list[str]:
    """Each child folder needs a SKILL.md whose name and description are valid."""
    if not skills_dir.is_dir():
        return [f"{skills_dir}: folder is missing"]
    errors: list[str] = []
    for folder in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
        skill_file = folder / "SKILL.md"
        if not skill_file.is_file():
            errors.append(f"{folder.name}: SKILL.md is missing")
            continue
        meta = parse_frontmatter(skill_file.read_text(encoding="utf-8"))
        if meta is None:
            errors.append(f"{folder.name}: SKILL.md has no closed frontmatter block")
            continue
        name = meta.get("name", "")
        if name != folder.name:
            errors.append(f"{folder.name}: name '{name}' must equal the folder name")
        if len(name) > 64 or not SKILL_NAME.match(name):
            errors.append(f"{folder.name}: name '{name}' must be lowercase letters, digits and single hyphens (max 64)")
        description = meta.get("description", "")
        if description in BLOCK_MARKERS:
            errors.append(f"{folder.name}: description must be written on one line, not as a '{description}' block")
        elif not 1 <= len(description) <= 1024:
            errors.append(f"{folder.name}: description has {len(description)} characters, must be 1 to 1024")
    return errors


def check_plugin_fields(plugin: dict) -> list[str]:
    """plugin.json may only use the fields the standard allows."""
    errors = [f"plugin.json: unknown top-level field '{k}'" for k in plugin if k not in ALLOWED_PLUGIN_FIELDS]
    for required in ("$schema", "name"):
        if not plugin.get(required):
            errors.append(f"plugin.json: required field '{required}' is missing")
    if plugin.get("$schema") and plugin["$schema"] != SCHEMA_URL:
        errors.append(f"plugin.json: $schema must be {SCHEMA_URL}")
    return errors


def _load_json(path: Path) -> tuple[dict | None, str | None]:
    try:
        return json.loads(path.read_text(encoding="utf-8")), None
    except FileNotFoundError:
        return None, f"{path.name}: file is missing"
    except json.JSONDecodeError as exc:
        return None, f"{path.name}: invalid JSON ({exc})"


def check_manifests(root: Path) -> list[str]:
    """All manifests parse, use one name, and use one version."""
    errors: list[str] = []
    loaded: dict[str, dict] = {}
    for rel in MANIFESTS + OPTIONAL_MANIFESTS:
        path = root / rel
        if rel in OPTIONAL_MANIFESTS and not path.exists():
            continue
        data, error = _load_json(path)
        if error:
            errors.append(f"{rel}: {error.split(': ', 1)[1]}")
        elif isinstance(data, dict):
            loaded[rel] = data
    if "plugin.json" in loaded:
        errors += check_plugin_fields(loaded["plugin.json"])
    # The standard makes version optional. This repo requires it in both files, so clients see updates.
    for rel in ("plugin.json", "gemini-extension.json"):
        if rel in loaded and "version" not in loaded[rel]:
            errors.append(f"{rel}: required field 'version' is missing")
    names = {rel: d.get("name") for rel, d in loaded.items()}
    for rel, d in loaded.items():
        for entry in d.get("plugins", []):
            names[f"{rel} (plugin entry)"] = entry.get("name")
    if len(set(names.values())) > 1:
        errors.append(f"name differs between manifests: {names}")
    versions = {rel: d["version"] for rel, d in loaded.items() if "version" in d}
    for rel, d in loaded.items():
        for entry in d.get("plugins", []):
            if "version" in entry:
                versions[f"{rel} (plugin entry)"] = entry["version"]
    if len(set(versions.values())) > 1:
        errors.append(f"version differs between manifests: {versions}")
    return errors


def check_slug(root: Path) -> list[str]:
    """Every '<owner>/enterprise-ai-skills' string must use the same owner."""
    files = [root / "README.md"] + [root / rel for rel in MANIFESTS + OPTIONAL_MANIFESTS]
    owners: dict[str, str] = {}
    for path in files:
        if not path.is_file():
            continue
        for match in re.finditer(r"([A-Za-z0-9][A-Za-z0-9-]*)/enterprise-ai-skills", path.read_text(encoding="utf-8")):
            owners.setdefault(match.group(1).lower(), path.name)
    if len(owners) > 1:
        return [f"more than one repo owner is used: {sorted(owners)}"]
    return []


def check_links(root: Path) -> list[str]:
    """Relative markdown links in every .md file (except docs/ and hidden folders) must resolve."""
    files = sorted(
        p for p in root.rglob("*.md")
        if not any(part.startswith(".") or part in SKIPPED_DIRS for part in p.relative_to(root).parts[:-1])
    )
    errors: list[str] = []
    for path in files:
        if not path.is_file():
            continue
        for match in re.finditer(r"\]\(([^)\s]+)\)", path.read_text(encoding="utf-8")):
            target = match.group(1)
            if target.startswith(("http:", "https:", "mailto:", "#")):
                continue
            target = target.split("#", 1)[0]
            if target and not (path.parent / target).exists():
                errors.append(f"{path.relative_to(root)}: link target '{target}' does not exist")
    return errors


def check_readme_lists_skills(root: Path) -> list[str]:
    """README.md must link every skill as skills/<name>/SKILL.md."""
    readme = root / "README.md"
    text = readme.read_text(encoding="utf-8") if readme.is_file() else ""
    skills_dir = root / "skills"
    folders = sorted(p.name for p in skills_dir.iterdir() if p.is_dir()) if skills_dir.is_dir() else []
    return [f"README.md does not list skills/{n}/SKILL.md" for n in folders if f"skills/{n}/SKILL.md" not in text]


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    root = Path(args[0]) if args else Path(__file__).resolve().parents[1]
    errors = (
        check_skills(root / "skills")
        + check_manifests(root)
        + check_slug(root)
        + check_links(root)
        + check_readme_lists_skills(root)
    )
    for error in errors:
        print(error)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
