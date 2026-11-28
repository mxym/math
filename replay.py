#!/usr/bin/env python3
"""Check archive digests and replay both finite consistency checks."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent

for manifest, expected_count in (("SHA256SUMS", 6), ("RELEASE-SHA256SUMS", 10)):
    rows = (root / manifest).read_text(encoding="utf-8").splitlines()
    assert len(rows) == expected_count, (manifest, len(rows))
    seen = set()
    for row in rows:
        want, name = row.split(maxsplit=1)
        assert name == Path(name).name and name not in seen, name
        seen.add(name)
        assert hashlib.sha256((root / name).read_bytes()).hexdigest() == want, name
    print(f"PASS: {manifest} matched {len(rows)} files", flush=True)

results = (root / "RESULTS.txt").read_text(encoding="utf-8").splitlines()
for name, header in (
    ("verify_definition.py", "Expected output, python3 verify_definition.py (SymPy):"),
    ("verify_cells.py", "Expected output, python3 verify_cells.py (standard library):"),
):
    start = results.index(header) + 1
    stop = results.index("", start)
    expect = "\n".join(results[start:stop]) + "\n"
    got = subprocess.run(
        [sys.executable, "-B", str(root / name)],
        cwd=root,
        env={**os.environ, "PYTHONIOENCODING": "utf-8"},
        check=True,
        capture_output=True,
    ).stdout.decode("utf-8")
    assert got.replace("\r\n", "\n") == expect, (name, got, expect)
    print(got, end="")
