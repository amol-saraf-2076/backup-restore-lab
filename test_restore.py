import tempfile
import unittest
from pathlib import Path
from restore import inventory, restore


class Recovery(unittest.TestCase):
    def setUp(self):
        root = tempfile.TemporaryDirectory()
        self.addCleanup(root.cleanup)
        self.src = Path(root.name)/"snap"
        self.dst = Path(root.name)/"out"
        self.src.mkdir()
        (self.src/"file").write_text("original")
        self.expected = inventory(self.src)

    def test_roundtrip(self):
        self.assertEqual(restore(self.src, self.dst, self.expected), 1)

    def test_corruption(self):
        (self.src/"file").write_text("different")
        with self.assertRaises(ValueError):
            restore(self.src, self.dst, self.expected)

    def test_overwrite(self):
        self.dst.mkdir()
        with self.assertRaises(FileExistsError):
            restore(self.src, self.dst, self.expected)

    def test_recursion(self):
        with self.assertRaises(ValueError):
            restore(self.src, self.src/"copy", self.expected)
