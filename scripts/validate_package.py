#!/usr/bin/env python3
"""Dependency-free structural checks for the Prompt Engineer package."""

from __future__ import annotations

import json
import re
import struct
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXPECTED_SKILLS = {
    "prompt-builder",
    "prompt-improve",
    "context-engineer",
    "prompt-evaluator",
    "prompt-adapter",
    "prompt-safety",
}
errors: list[str] = []


def require(condition: bool, message: str) -> None:
    if not condition:
        errors.append(message)


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        errors.append(f"{path.relative_to(ROOT)}: invalid JSON: {exc}")
        return None


def parse_skill(path: Path) -> tuple[dict[str, str], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---\n"):
        errors.append(f"{path.relative_to(ROOT)}: YAML frontmatter must start with ---")
        return {}, text
    parts = text.split("---", 2)
    if len(parts) != 3:
        errors.append(f"{path.relative_to(ROOT)}: YAML frontmatter is not closed")
        return {}, text
    metadata: dict[str, str] = {}
    for line in parts[1].splitlines():
        if not line.strip():
            continue
        key, separator, value = line.partition(":")
        if not separator:
            errors.append(f"{path.relative_to(ROOT)}: malformed metadata line: {line}")
            continue
        metadata[key.strip()] = value.strip().strip('"').strip("'")
    return metadata, parts[2].strip()


def png_dimensions(path: Path) -> tuple[int, int] | None:
    try:
        with path.open("rb") as handle:
            header = handle.read(24)
        if header[:8] != b"\x89PNG\r\n\x1a\n":
            errors.append(f"{path.relative_to(ROOT)}: invalid PNG signature")
            return None
        return struct.unpack(">II", header[16:24])
    except OSError as exc:
        errors.append(f"{path.relative_to(ROOT)}: cannot read image: {exc}")
        return None


def contrast_ratio(hex_color: str) -> float | None:
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", hex_color):
        return None

    def linear(component: int) -> float:
        channel = component / 255
        return channel / 12.92 if channel <= 0.04045 else ((channel + 0.055) / 1.055) ** 2.4

    channels = [int(hex_color[index : index + 2], 16) for index in (1, 3, 5)]
    luminance = 0.2126 * linear(channels[0]) + 0.7152 * linear(channels[1]) + 0.0722 * linear(channels[2])
    return 1.05 / (luminance + 0.05)


def validate_manifest() -> None:
    manifest_path = ROOT / "plugin.json"
    require(manifest_path.is_file(), "plugin.json is missing")
    manifest = load_json(manifest_path)
    if not isinstance(manifest, dict):
        return
    require(
        manifest.get("$schema") == "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json",
        "plugin.json must use the portable Agent Plugin schema URL",
    )
    require(manifest.get("name") == "prompt-engineer", "manifest package name must be prompt-engineer")
    require(bool(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", str(manifest.get("name", "")))), "manifest name is not a valid lowercase slug")
    require(bool(re.fullmatch(r"\d+\.\d+\.\d+", str(manifest.get("version", "")))), "manifest version must be semantic versioning")
    require(manifest.get("license") == "MIT", "manifest license must match the approved MIT license")

    extensions = manifest.get("extensions", {})
    openai = extensions.get("com.openai", {}) if isinstance(extensions, dict) else {}
    interface = openai.get("interface", {}) if isinstance(openai, dict) else {}
    for field in ("displayName", "shortDescription", "longDescription", "developerName", "category"):
        require(bool(interface.get(field)), f"OpenAI listing field {field} is missing")
    if interface.get("shortDescription"):
        require(len(interface["shortDescription"]) <= 30, "shortDescription exceeds 30 characters")
    if interface.get("developerName"):
        require(len(interface["developerName"]) <= 80, "developerName exceeds 80 characters")

    for field in ("composerIcon", "composerIconDark", "logo", "logoDark"):
        relative = interface.get(field)
        if relative is None:
            continue
        require(isinstance(relative, str) and relative.startswith("./"), f"{field} must be a plugin-root-relative ./ path")
        if not isinstance(relative, str):
            continue
        candidate = (ROOT / relative[2:]).resolve()
        require(ROOT.resolve() in candidate.parents, f"{field} path escapes the package root")
        require(candidate.is_file(), f"{field} file does not exist: {relative}")
        if candidate.suffix.lower() == ".png":
            dimensions = png_dimensions(candidate)
            if dimensions:
                require(dimensions[0] == dimensions[1], f"{field} image must be square")
                require(dimensions[0] >= 48, f"{field} image is smaller than 48 by 48")
                require(dimensions[0] <= 4096, f"{field} raster image exceeds 4096 pixels")
                require(candidate.stat().st_size <= 5 * 1024 * 1024, f"{field} image exceeds 5 MiB")

    brand = interface.get("brandColor")
    ratio = contrast_ratio(brand) if isinstance(brand, str) else None
    require(ratio is not None, "brandColor must be a #RRGGBB color")
    if ratio is not None:
        require(ratio >= 2.0, "brandColor must have at least 2:1 contrast against white")


def validate_skills() -> None:
    skills_root = ROOT / "skills"
    actual = {path.name for path in skills_root.iterdir() if path.is_dir()} if skills_root.exists() else set()
    require(actual == EXPECTED_SKILLS, f"skill directories differ from expected set: {sorted(actual)}")
    for skill_name in sorted(EXPECTED_SKILLS):
        skill_path = skills_root / skill_name / "SKILL.md"
        require(skill_path.is_file(), f"{skill_path.relative_to(ROOT)} is missing")
        if not skill_path.is_file():
            continue
        metadata, body = parse_skill(skill_path)
        require(metadata.get("name") == skill_name, f"{skill_path.relative_to(ROOT)} has an incorrect skill name")
        require(bool(metadata.get("description")), f"{skill_path.relative_to(ROOT)} has no description")
        require(len(metadata.get("description", "")) <= 1024, f"{skill_path.relative_to(ROOT)} description is too long")
        require(bool(body), f"{skill_path.relative_to(ROOT)} has no instructions")
        for reference in re.findall(r"references/[A-Za-z0-9._/-]+", body):
            reference = reference.rstrip(".,;:)")
            require((skill_path.parent / reference).is_file(), f"{skill_path.relative_to(ROOT)} references missing resource {reference}")


def validate_pqs() -> None:
    data = load_json(ROOT / "data" / "pqs-rubric.json")
    if not isinstance(data, dict):
        return
    criteria = data.get("criteria", [])
    require(isinstance(criteria, list) and len(criteria) == 10, "PQS must define ten criteria")
    if isinstance(criteria, list):
        weights = [item.get("weight") for item in criteria if isinstance(item, dict)]
        require(all(isinstance(weight, int) for weight in weights), "PQS weights must be integers")
        require(sum(weight for weight in weights if isinstance(weight, int)) == 100, "PQS weights must sum to 100")
        identifiers = [item.get("id") for item in criteria if isinstance(item, dict)]
        require(len(identifiers) == len(set(identifiers)), "PQS criterion identifiers must be unique")
    bands = data.get("bands", [])
    require(isinstance(bands, list) and len(bands) == 5, "PQS must define five score bands")


def validate_scenarios() -> None:
    data = load_json(ROOT / "tests" / "scenarios.json")
    if not isinstance(data, dict):
        return
    scenarios = data.get("scenarios", [])
    require(isinstance(scenarios, list) and len(scenarios) >= 10, "at least ten manual scenarios are required")
    identifiers = [item.get("id") for item in scenarios if isinstance(item, dict)]
    require(len(identifiers) == len(set(identifiers)), "scenario identifiers must be unique")
    for scenario in scenarios:
        if not isinstance(scenario, dict):
            continue
        for field in ("id", "language", "request", "expected_skill", "expected_behavior"):
            require(field in scenario, f"scenario is missing {field}")
        require(
            scenario.get("expected_skill") in EXPECTED_SKILLS | {"none"},
            f"scenario {scenario.get('id')} names an unknown skill",
        )


def validate_assets() -> None:
    primary = ROOT / "assets" / "logo.png"
    dimensions = png_dimensions(primary) if primary.is_file() else None
    require(dimensions == (1024, 1024), "primary logo.png must be 1024 by 1024")
    social = ROOT / "assets" / "github-social-preview.png"
    social_dimensions = png_dimensions(social) if social.is_file() else None
    require(social_dimensions == (1280, 640), "GitHub social preview must be 1280 by 640")
    palette = load_json(ROOT / "assets" / "brand-colors.json")
    if isinstance(palette, dict):
        colors = palette.get("colors", {})
        require(colors.get("background", {}).get("hex") == "#2D4B72", "brand background color differs from approved palette")
        require(colors.get("angle_bracket", {}).get("hex") == "#99C03C", "bracket color differs from approved palette")
        require(colors.get("dash", {}).get("hex") == "#EEC357", "dash color differs from approved palette")


def validate_required_docs() -> None:
    required = [
        "README.md",
        "README.ar.md",
        "LICENSE",
        "CHANGELOG.md",
        "CONTRIBUTING.md",
        "CODE_OF_CONDUCT.md",
        "SECURITY.md",
        "THIRD_PARTY_NOTICES.md",
        "docs/ARCHITECTURE.md",
        "docs/WORKFLOWS.md",
        "docs/PQS.md",
        "docs/TESTING.md",
        "docs/COMPATIBILITY.md",
        "docs/SUBMISSION.md",
        "docs/REFERENCES.md",
        "examples/01-create-from-brief.md",
        "examples/02-estimated-pqs.md",
        "examples/03-context-pack.md",
        "examples/04-safety-review.md",
        ".github/workflows/validate.yml",
    ]
    for relative in required:
        require((ROOT / relative).is_file(), f"required project file is missing: {relative}")


def main() -> int:
    validate_manifest()
    validate_skills()
    validate_pqs()
    validate_scenarios()
    validate_assets()
    validate_required_docs()
    if errors:
        print("Package validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print("Package validation passed.")
    print(f"- {len(EXPECTED_SKILLS)} skill entry points found.")
    print("- Manifest, references, images, palette, PQS weights, scenarios, and required docs are structurally valid.")
    print("- Manual model behavior scenarios were not executed by this script.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
