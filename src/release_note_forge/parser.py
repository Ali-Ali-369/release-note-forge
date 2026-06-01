from __future__ import annotations

import re

from .models import Commit

COMMIT_PATTERN = re.compile(
    r"^(?P<type>[a-zA-Z]+)(?:\((?P<scope>[^)]+)\))?(?P<bang>!)?: (?P<description>.+)$"
)


def parse_commits(text: str) -> tuple[Commit, ...]:
    commits: list[Commit] = []
    pending: Commit | None = None

    for raw_line in text.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.lower().startswith("breaking-change:") or line.lower().startswith("breaking change:"):
            if pending:
                commits[-1] = Commit(
                    raw=pending.raw,
                    type=pending.type,
                    scope=pending.scope,
                    description=pending.description,
                    breaking=True,
                )
                pending = commits[-1]
            continue

        normalized = _strip_hash_prefix(line)
        match = COMMIT_PATTERN.match(normalized)
        if match:
            commit = Commit(
                raw=line,
                type=match.group("type").lower(),
                scope=match.group("scope"),
                description=match.group("description").strip(),
                breaking=bool(match.group("bang")),
            )
        else:
            commit = Commit(raw=line, type="other", scope=None, description=normalized)

        commits.append(commit)
        pending = commit

    return tuple(commits)


def _strip_hash_prefix(line: str) -> str:
    parts = line.split(maxsplit=1)
    if len(parts) == 2 and re.fullmatch(r"[0-9a-fA-F]{7,40}", parts[0]):
        return parts[1]
    return line
