from __future__ import annotations

import unittest

from release_note_forge.parser import parse_commits
from release_note_forge.planner import bump_version, plan_release, recommend_bump


class PlannerTests(unittest.TestCase):
    def test_recommends_minor_for_features(self) -> None:
        commits = parse_commits("feat: add release grouping\nfix: handle typo\n")

        self.assertEqual(recommend_bump(commits), "minor")

    def test_major_beats_feature_and_fix(self) -> None:
        commits = parse_commits("fix!: remove old flag\n")

        self.assertEqual(recommend_bump(commits), "major")

    def test_bumps_version(self) -> None:
        self.assertEqual(bump_version("0.4.2", "minor"), "0.5.0")

    def test_plan_groups_sections(self) -> None:
        plan = plan_release(parse_commits("docs: update readme\n"), "1.2.3")

        self.assertIn("Documentation", plan.sections)
        self.assertEqual(plan.next_version, "1.2.3")


if __name__ == "__main__":
    unittest.main()
