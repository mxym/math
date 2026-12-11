#!/usr/bin/env python3
"""Replay the five independent stdlib certificates accompanying the PG(6,3) upper bound 133."""
from pathlib import Path
from hashlib import sha256
from subprocess import run
import sys

if not __debug__:
    raise SystemExit("Do not use python -O.")
spec = (
    ("pg63-N134-no9solid-verify.py","d26e7303d258c9e9dbef8647f1ef3e5ae2b1405c3ac109905e47a35334cee291"),
    ("pg63-N134-no53-verify.py","ec29886574bdc7ee4a0733a829d7e47f373138fed9d22d778e46848d3f098b4e"),
    ("pg63-N134-max50to52-verify.py","1e50c3f7c8353146a961369e22b386dbdb09bb5cd40e7e5d9ac59223d9cb2c95"),
    ("pg63-N134-max48-verify.py","e2fc794e2fd53f57b467aba912301861bbc53d8fcc30acb6c6bbfb6ad4af6ebc"),
    ("pg63-N134-max47-verify.py","f06032198838afcf59e268c56799d4fa3fe4dda1943fdbc7d97896726d62acf2"),
)
root = Path(__file__).resolve().parent
for name, want in spec:
    p = root / name
    actual = sha256(p.read_bytes()).hexdigest()
    if actual != want:
        raise SystemExit(f"SHA-256 mismatch for {name}: expected {want}, got {actual}")
for name, _ in spec:
    print(f"\n== {name} ==", flush=True)
    run([sys.executable, str(root / name)], check=True)
print("\nAll five exact component verifiers passed. Read the proof for the geometric and literature inputs.", flush=True)
