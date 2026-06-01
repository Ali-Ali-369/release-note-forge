from __future__ import annotations

import argparse
import sys
from pathlib import Path
from typing import TextIO

from .parser import parse_commits
from .planner import plan_release
from .report import render_json, render_markdown


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="release-note-forge",
        description="Draft release notes from conventional commit text.",
    )
    parser.add_argument("commits", type=Path, help="Path to commit text.")
    parser.add_argument("--version", help="Current semantic version, e.g. 0.4.2.")
    parser.add_argument(
        "--format",
        choices=("markdown", "json"),
        default="markdown",
        help="Report format.",
    )
    return parser


def main(argv: list[str] | None = None, stdout: TextIO | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    out = stdout or sys.stdout

    try:
        text = args.commits.read_text(encoding="utf-8")
        plan = plan_release(parse_commits(text), args.version)
    except OSError as exc:
        parser.error(f"could not read {args.commits}: {exc}")
    except ValueError as exc:
        parser.error(str(exc))

    rendered = render_json(plan) if args.format == "json" else render_markdown(plan)
    out.write(rendered)
    return 0
