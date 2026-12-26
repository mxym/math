"""Run the arithmetic checks for the spectral-family drafts, including the calculator."""
from pathlib import Path
import subprocess
import sys

TESTS = [
    ("upper-end-check", []),
    ("upper-coefficients-check", []),
    ("upper-disk-check", []),
    ("frobenius-204-check", []),
    ("uniform-purity-check", []),
    ("flat-subtractions-check", []),
    ("two-level-extrema", ["--self-test"]),
    ("hyperplane-uniform-check", []),
    ("cubic-radii-check", []),
    ("four-nine-check", []),
    ("five-concentration-check", []),
    ("five-row-check", []),
    ("simultaneous-traces-check", []),
    ("five-graphs-check", []),
    ("five-flip-check", []),
    ("schmidt-purity-check", []),
    ("second-weight-check", []),
    ("rank-nineteen-check", []),
    ("rank-thirteen-check", []),
    ("conditional-row-check", []),
    ("rank-twelve-check", []),
    ("rank-five-check", []),
    ("weighted-cubic-check", []),
    ("coupled-rank-check", []),
    ("weighted-spectra-check", []),
    ("bounded-subtractions-check", []),
    ("signed-compression-check", []),
    ("alternating-compression-check", []),
    ("joint-compression-check", []),
    ("two-modes-check", []),
    ("centered-schatten-check", []),
]


def main():
    if sys.version_info < (3, 10):
        raise SystemExit("Please use Python 3.10 or newer.")
    root = Path(__file__).resolve().parent
    for index, (name, args) in enumerate(TESTS, start=1):
        print(f"[{index}/{len(TESTS)}] {name}", flush=True)
        subprocess.run([sys.executable, "-I", "-B", str(root / (name+".py")), *args],
                       cwd=root, check=True)
    print("All arithmetic checks passed. The analytic proofs require separate review.")


if __name__ == "__main__":
    main()
