#!/usr/bin/env python3
"""The seven exact standard-library supplements for the PG(6,3) upper bound 132."""
from pathlib import Path
from hashlib import sha256
from subprocess import run
import sys

if not __debug__:
    raise SystemExit("Do not use python -O.")
files = (
    ("pg63-N133-d4-verify.py","e5c846d5815deaa17dacf893ffbfa86f5473f586e1722f663c7e92d3cb3ace70"),
    ("pg63-N133-d1-alien-verify.py","fff4a34b61494b0e902f726d242259dfb3eaf0d75d5548c8f0b8ea9ba1454366"),
    ("pg63-N133-high-local-verify.py","930e26bce990d69c1eb5aa77e6624c909c40d45b44b817395bebdc9b8f0eec43"),
    ("pg63-N133-spectrum-verify.py","025caaa8e7fa36a9f0308395e82055afdb35a3ec1e2470a22673b17de8df979e"),
    ("pg63-N133-middle-verify.py","a80a07f5c7499cacd8e371fc370ae78841e12211cafe683a1dc6841fa4c08b1e"),
    ("pg63-N133-max48-verify.py","8b43d3a8551e5a6b126705c6e64cb4b8c542d7683d0fbedc1d4d984599053590"),
    ("pg63-N133-max47-verify.py","07305d70febe436ac307650a88447583b932d3b6c92a00ed835b45ff0b112d72"),
)
here = Path(__file__).resolve().parent
for name, want in files:
    actual = sha256((here / name).read_bytes()).hexdigest()
    if actual != want:
        raise SystemExit(f"SHA-256 mismatch for {name}: expected {want}, got {actual}")
for name, _ in files:
    print(f"\n== {name} ==", flush=True)
    run([sys.executable, str(here / name)], check=True)
print("\nAll seven exact supplements passed. See the proof and the antecedent bound-133 certificates.", flush=True)
