"""Compare a plain installation to two independently verified, staged skill trees."""
import argparse
import hashlib
import json
from pathlib import Path


def manifest(root):
    if root.is_symlink() or not root.is_dir() or not (root / "SKILL.md").is_file():
        raise ValueError("Expected a plain skill directory containing SKILL.md")
    result = {}
    for item in sorted(root.rglob("*")):
        if item.is_symlink() or not (item.is_file() or item.is_dir()):
            raise ValueError("Unsupported entry in skill directory")
        if item.is_file():
            result[item.relative_to(root).as_posix()] = (
                hashlib.sha256(item.read_bytes()).hexdigest(),
                item.stat().st_mode & 0o111,
            )
    return result


def compare(installed, baseline, proposed):
    current, previous, target = map(manifest, (installed, baseline, proposed))
    return compare_manifests(current, previous, target)


def compare_manifests(current, previous, target):
    if current != previous:
        return {"status": "local changes", "changed": []}
    changes = sorted(name for name in previous.keys() | target.keys()
                     if previous.get(name) != target.get(name))
    return {"status": "different" if changes else "current", "changed": changes}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("installed", "baseline", "proposed"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(compare(args.installed, args.baseline, args.proposed)))
    except (OSError, ValueError) as error:
        parser.exit(2, f"Comparison unavailable: {error}\n")
