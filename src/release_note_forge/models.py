from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Commit:
    raw: str
    type: str
    scope: str | None
    description: str
    breaking: bool = False


@dataclass(frozen=True)
class ReleasePlan:
    version: str | None
    next_version: str | None
    bump: str
    commits: tuple[Commit, ...]
    sections: dict[str, tuple[Commit, ...]]
