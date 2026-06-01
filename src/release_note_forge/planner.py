from __future__ import annotations

from collections import defaultdict

from .models import Commit, ReleasePlan

SECTION_NAMES = {
    "feat": "Features",
    "fix": "Fixes",
    "docs": "Documentation",
    "test": "Tests",
    "refactor": "Maintenance",
    "chore": "Maintenance",
    "ci": "Maintenance",
    "build": "Maintenance",
    "perf": "Performance",
    "other": "Other",
}


def plan_release(commits: tuple[Commit, ...], version: str | None = None) -> ReleasePlan:
    bump = recommend_bump(commits)
    sections: dict[str, list[Commit]] = defaultdict(list)
    breaking = [commit for commit in commits if commit.breaking]

    for commit in commits:
        section = SECTION_NAMES.get(commit.type, "Other")
        sections[section].append(commit)
    if breaking:
        sections["Breaking Changes"] = breaking + [
            commit for commit in sections.get("Breaking Changes", []) if commit not in breaking
        ]

    next_version = bump_version(version, bump) if version else None
    return ReleasePlan(
        version=version,
        next_version=next_version,
        bump=bump,
        commits=commits,
        sections={key: tuple(value) for key, value in sections.items()},
    )


def recommend_bump(commits: tuple[Commit, ...]) -> str:
    if any(commit.breaking for commit in commits):
        return "major"
    if any(commit.type == "feat" for commit in commits):
        return "minor"
    if any(commit.type in {"fix", "perf"} for commit in commits):
        return "patch"
    return "none"


def bump_version(version: str, bump: str) -> str:
    major, minor, patch = _parse_version(version)
    if bump == "major":
        return f"{major + 1}.0.0"
    if bump == "minor":
        return f"{major}.{minor + 1}.0"
    if bump == "patch":
        return f"{major}.{minor}.{patch + 1}"
    return version


def _parse_version(version: str) -> tuple[int, int, int]:
    parts = version.removeprefix("v").split(".")
    if len(parts) != 3:
        raise ValueError("version must look like 1.2.3")
    return int(parts[0]), int(parts[1]), int(parts[2])
