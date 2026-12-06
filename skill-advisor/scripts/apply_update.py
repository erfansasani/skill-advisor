"""Review and apply an update for a plain, manually managed Linux installation."""
import argparse
from contextlib import contextmanager
import ctypes
import hashlib
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile

from compare_contents import compare_manifests, manifest


def fingerprint(contents):
    return hashlib.sha256(json.dumps(contents, sort_keys=True).encode()).hexdigest()


def review(args):
    roots = (args.installed, args.baseline, args.proposed)
    resolved = [path.resolve() for path in roots]
    for index, path in enumerate(resolved):
        for other in resolved[index + 1:]:
            if path == other or path in other.parents or other in path.parents:
                raise ValueError("Installation and snapshots must be separate directories")
    current, baseline, proposed = map(manifest, roots)
    result = compare_manifests(current, baseline, proposed)
    target = {
        "installation": str(resolved[0]),
        "source": args.source,
        "version": args.version,
        "baseline_digest": fingerprint(baseline),
        "target_digest": fingerprint(proposed),
    }
    result.update(target)
    if result["status"] == "different":
        result["approval"] = fingerprint(target)
    return result


def exchange(first, second):
    if sys.platform != "linux":
        raise ValueError("Atomic installation requires Linux renameat2 support")
    rename = getattr(ctypes.CDLL(None, use_errno=True), "renameat2", None)
    if rename is None:
        raise ValueError("Atomic installation requires Linux renameat2 support")
    if rename(-100, os.fsencode(first), -100, os.fsencode(second), 2) != 0:
        code = ctypes.get_errno()
        raise OSError(code, os.strerror(code))


@contextmanager
def installation_lock(installed):
    lock = installed.with_name(f".{installed.name}.skill-advisor.lock")
    lock.mkdir(mode=0o700)
    try:
        yield
    finally:
        lock.rmdir()


def verify(path, digest):
    if fingerprint(manifest(path)) != digest:
        raise ValueError("Contents differ from the reviewed snapshot")


def apply(args):
    if args.decision == "decline":
        return {"status": "declined"}
    reviewed = review(args)
    if reviewed.get("approval") is None or reviewed["approval"] != args.approval:
        raise ValueError("Approval does not match an eligible review")
    with installation_lock(args.installed):
        backup = Path(tempfile.mkdtemp(prefix="skill-advisor-backup-", dir=args.installed.parent))
        previous = backup / "previous"
        preserve = False
        try:
            shutil.copytree(args.proposed, previous, symlinks=True)
            verify(previous, reviewed["target_digest"])
            verify(args.installed, reviewed["baseline_digest"])
            exchange(args.installed, previous)
            preserve = True
            try:
                verify(args.installed, reviewed["target_digest"])
            except (OSError, ValueError) as error:
                try:
                    exchange(args.installed, previous)
                    verify(args.installed, reviewed["baseline_digest"])
                    preserve = False
                except (OSError, ValueError) as rollback_error:
                    raise ValueError(f"Rollback could not be verified; inspect {backup}") from rollback_error
                return {"status": "rolled back", "reason": str(error)}
            return {"status": "installed", "backup": str(previous)}
        finally:
            if not preserve:
                shutil.rmtree(backup)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("review", "apply"))
    for name in ("installed", "baseline", "proposed"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--source", required=True)
    parser.add_argument("--version", required=True)
    parser.add_argument("--decision", choices=("approve", "decline"))
    parser.add_argument("--approval")
    args = parser.parse_args()
    if args.action == "apply" and args.decision is None:
        parser.error("apply requires an explicit decision")
    try:
        result = review(args) if args.action == "review" else apply(args)
        print(json.dumps(result))
        return int(result["status"] == "rolled back")
    except (OSError, ValueError) as error:
        parser.exit(2, f"Update stopped: {error}\n")


if __name__ == "__main__":
    sys.exit(main())
