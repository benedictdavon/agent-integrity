import tempfile
import unittest
from pathlib import Path

from validate_skill import ROOT, validate_skill


class ValidationTests(unittest.TestCase):
    def test_repository_skill(self):
        self.assertEqual(validate_skill(ROOT / "skills" / "agent-integrity"), [])

    def fixture(self, content):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        directory = Path(temp.name) / "example"
        directory.mkdir()
        (directory / "SKILL.md").write_text(content, encoding="utf-8")
        return directory

    def test_bad_name(self):
        self.assertTrue(validate_skill(self.fixture("---\nname: Wrong\ndescription: Test\n---\nBody\n")))

    def test_missing_link(self):
        self.assertTrue(validate_skill(self.fixture("---\nname: example\ndescription: Test\n---\n[Missing](references/missing.md)\n")))

    def test_valid_minimal_skill(self):
        self.assertEqual(validate_skill(self.fixture("---\nname: example\ndescription: Test\n---\nBody\n")), [])

    def test_evals_in_installable_skill(self):
        directory = self.fixture("---\nname: example\ndescription: Test\n---\nBody\n")
        (directory / "evals").mkdir()
        self.assertTrue(validate_skill(directory))


if __name__ == "__main__":
    unittest.main()
