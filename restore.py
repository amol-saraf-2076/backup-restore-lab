"""Restore a local directory snapshot to a new destination and compare inventories."""
import hashlib
import json
from pathlib import Path
import shutil
import tempfile


def inventory(root):
    if root.is_symlink() or not root.is_dir():
        raise ValueError("Expected a regular directory")
    files = {}
    for item in sorted(root.rglob("*")):
        if item.is_symlink() or not (item.is_file() or item.is_dir()):
            raise ValueError("Unsupported snapshot entry")
        if item.is_file():
            with item.open("rb") as stream:
                files[item.relative_to(root).as_posix()] = hashlib.file_digest(stream, "sha256").hexdigest()
    if not files:
        raise ValueError("Empty snapshot")
    return files


def restore(source, dest, expected):
    if dest.resolve().is_relative_to(source.resolve()):
        raise ValueError("Destination overlaps snapshot")
    if inventory(source) != expected:
        raise ValueError("Snapshot differs from manifest")
    shutil.copytree(source, dest, symlinks=True)
    if inventory(dest) != expected:
        raise ValueError("Restored bytes differ")
    return len(expected)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        count = restore(Path("snapshot"), Path(tmp)/"recovered",
                        json.loads(Path("manifest.json").read_text()))
        print(json.dumps({"verified_files": count}))
