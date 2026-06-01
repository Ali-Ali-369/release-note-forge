from __future__ import annotations

import unittest

from release_note_forge.parser import parse_commits


class ParserTests(unittest.TestCase):
    def test_parses_scoped_conventional_commit(self) -> None:
        commits = parse_commits("feat(cli): add JSON output\n")

        self.assertEqual(commits[0].type, "feat")
        self.assertEqual(commits[0].scope, "cli")
        self.assertEqual(commits[0].description, "add JSON output")

    def test_hash_prefix_is_removed(self) -> None:
        commits = parse_commits("a1b2c3d fix(parser): handle git output\n")

        self.assertEqual(commits[0].type, "fix")
        self.assertEqual(commits[0].scope, "parser")

    def test_breaking_footer_marks_previous_commit(self) -> None:
        commits = parse_commits("feat!: change config format\nBREAKING CHANGE: config renamed\n")

        self.assertTrue(commits[0].breaking)


if __name__ == "__main__":
    unittest.main()
