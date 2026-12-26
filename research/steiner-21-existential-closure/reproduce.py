"""Reproduce the finite proof with Python 3.9+ and a C++20 compiler."""

import argparse
import hashlib
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from pathlib import Path
import re
import subprocess
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
DIGEST = "3db99d3791d7361c855d6bbad9e1349eaf2afefe4d63bc0b7d4f8f55a4495cb5"
EXPECTED = (219104, 1195, 3915244507, 0)


def require(ok, description):
    if not ok:
        raise RuntimeError(description)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jobs", type=int, default=1,
                        help="number of concurrent search processes")
    parser.add_argument("--compiler", default="c++")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--audit-only", action="store_true",
                      help="generate roots, verify their orbit mass and test the order 19 control")
    mode.add_argument("--crosscheck", action="store_true",
                      help="use the second enumeration instead of the first")
    args = parser.parse_args()
    if not 1 <= args.jobs <= 64:
        parser.error("--jobs must be between 1 and 64")
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        program = "crosscheck" if args.audit_only or args.crosscheck else "search"
        for name in ("roots", "audit", program):
            subprocess.run([args.compiler, "-std=c++20", "-O3", "-march=native",
                            str(HERE / (name + ".cpp")), "-o", str(folder / name)], check=True)
        data = folder / "roots.txt"
        with data.open("wb") as out:
            subprocess.run([str(folder / "roots")], stdout=out, check=True)
        digest = hashlib.sha256(data.read_bytes()).hexdigest()
        require(digest == DIGEST, f"Unexpected root list SHA-256 {digest}")
        print("Checked root file", digest, flush=True)
        with data.open("rb") as source:
            subprocess.run([str(folder / "audit")], stdin=source, check=True)

        if args.audit_only:
            subprocess.run([str(folder / "crosscheck")], input=b"", stdout=subprocess.PIPE, check=True)
            print("Audit only. The order 21 completion search was skipped.")
            return

        parts = [folder / f"part-{i}" for i in range(args.jobs)]
        with data.open("rb") as source, ExitStack() as stack:
            streams = [stack.enter_context(part.open("wb")) for part in parts]
            for i, line in enumerate(source):
                streams[i % args.jobs].write(line)

        def solve(part):
            with part.open("rb") as source:
                run = subprocess.run([str(folder / program)], stdin=source,
                                     stdout=subprocess.PIPE, check=True, text=True)
            print(part.name, run.stdout.strip(), flush=True)
            if args.crosscheck:
                match = re.fullmatch(
                    r"Independent test checked (\d+) roots, (\d+) calls\n", run.stdout
                )
                require(match is not None, run.stdout)
                return tuple(map(int, match.groups()))
            match = re.fullmatch(
                r"roots (\d+) fano (\d+) nodes (\d+) leaves (\d+) survivors 0\n",
                run.stdout,
            )
            require(match is not None, run.stdout)
            return tuple(map(int, match.groups()))

        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            result = tuple(map(sum, zip(*pool.map(solve, parts))))
        expected = (219104, 3925424153) if args.crosscheck else EXPECTED
        require(result == expected, f"Unexpected totals {result}")
        print("Verified totals", result, "with zero survivors.")


if __name__ == "__main__":
    main()
