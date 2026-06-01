from __future__ import annotations

import json
from dataclasses import asdict

from .models import Commit, ReleasePlan


def render_markdown(plan: ReleasePlan) -> str:
    title = f"Release Notes"
    if plan.next_version:
        title += f" - v{plan.next_version}"

    lines = [
        f"# {title}",
        "",
        f"- Recommended bump: {plan.bump}",
    ]
    if plan.version and plan.next_version:
        lines.append(f"- Version: {plan.version} -> {plan.next_version}")

    section_order = [
        "Breaking Changes",
        "Features",
        "Fixes",
        "Performance",
        "Documentation",
        "Tests",
        "Maintenance",
        "Other",
    ]
    for section in section_order:
        commits = plan.sections.get(section, ())
        if not commits:
            continue
        lines.extend(["", f"## {section}", ""])
        for commit in commits:
            lines.append(f"- {_format_commit(commit)}")

    return "\n".join(lines).rstrip() + "\n"


def render_json(plan: ReleasePlan) -> str:
    return json.dumps(asdict(plan), indent=2, sort_keys=True) + "\n"


def _format_commit(commit: Commit) -> str:
    scope = f"**{commit.scope}:** " if commit.scope else ""
    breaking = " **BREAKING**" if commit.breaking else ""
    return f"{scope}{commit.description}{breaking}"
