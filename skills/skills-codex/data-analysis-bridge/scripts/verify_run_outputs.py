"""Run a chosen replication command and check the files it actually produced."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path


def stamp(file: Path):
    if not file.exists():
        return None
    if not file.is_file():
        raise ValueError("expected a regular output file")
    st = file.stat()
    return st.st_ino, st.st_size, st.st_mtime_ns


def target(root: Path, name: str) -> Path:
    path = root / name
    if Path(name).is_absolute() or root not in path.resolve().parents or path.is_symlink():
        raise ValueError(f"Expected a project-relative output: {name}")
    return path


def inspect(path: Path, before) -> dict:
    after = stamp(path)
    if after is None:
        return {"state": "missing"}
    if not after[1]:
        return {"state": "empty"}
    if after == before:
        return {"state": "stale"}
    if path.suffix.lower() == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as stream:
            rows = csv.reader(stream, strict=True)
            header = next(rows, [])
            if not any(header) or not any(any(field.strip() for field in row) for row in rows):
                return {"state": "empty"}
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    if after != stamp(path):
        return {"state": "changed_during_check"}
    return {"state": "produced", "bytes": after[1], "sha256": digest.hexdigest()}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", default=".", type=Path)
    parser.add_argument("--expect", action="append", required=True, metavar="RELATIVE_FILE")
    parser.add_argument("--data", choices=("sample", "study"), required=True)
    parser.add_argument("command", nargs=argparse.REMAINDER, help="-- COMMAND [ARGS...]")
    args = parser.parse_args()
    command = args.command
    if command[:1] != ["--"] or len(command) < 2:
        parser.error("supply an explicit command after --")
    root = args.project.resolve()
    try:
        before = {name: stamp(target(root, name)) for name in args.expect}
        # Shell expansion, command selection and access approvals stay with the caller.
        status = subprocess.run(command[1:], cwd=root, stdout=sys.stderr).returncode
        outputs = {name: inspect(target(root, name), prior) for name, prior in before.items()}
    except (OSError, ValueError, csv.Error) as exc:
        print(f"Could not check outputs: {exc}", file=sys.stderr)
        return 2
    produced = status == 0 and all(item["state"] == "produced" for item in outputs.values())
    print(json.dumps({"data": args.data, "exit_code": status, "outputs": outputs,
                      "outputs_produced": produced}, indent=2))
    return 0 if produced else 1


if __name__ == "__main__":
    raise SystemExit(main())
