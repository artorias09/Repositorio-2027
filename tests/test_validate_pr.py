import unittest
from scripts.validate_pr import valid_branch, valid_subject

class ValidationTests(unittest.TestCase):
    def test_branch(self):
        for value in ("feature/pagina-wiki", "fix/link", "docs/protocolo"):
            self.assertTrue(valid_branch(value))
        for value in ("main", "feature/Bad", "feat/test", "feature/a/b", "feature/"):
            self.assertFalse(valid_branch(value))

    def test_subject(self):
        for value in ("feat: adiciona página", "fix: corrige link", "docs: atualiza guia"):
            self.assertTrue(valid_subject(value))
        for value in ("update", "feat: Update", "fix: changes", "docs: texto.", "feat:"):
            self.assertFalse(valid_subject(value))

if __name__ == "__main__":
    unittest.main()
