"""Verify the stronger motif bounds and the crossing bound with integers."""
import base64
import gzip
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import subprocess
import tempfile
import zlib

if not __debug__:
    raise RuntimeError("Run without -O.")
here = Path(__file__).resolve().parent
source = here.parents[2] / "conway-99-involution/uncovered-squares"


def dimension(code):
    """Cycle rank of the split arc graph."""
    blocks = [{v} for v in range(14)]
    k = 0
    for i, j in combinations(range(7), 2):
        arrow = code >> (j*(j-1) + 2*i) & 3
        assert arrow != 3
        if arrow:
            a, b = (i, j+7) if arrow == 1 else (j, i+7)
            left = next(s for s in blocks if a in s)
            right = next(s for s in blocks if b in s)
            if left == right:
                k += 1
            else:
                blocks.remove(right)
                left.update(right)
    return k


def tables():
    data = zlib.decompress(base64.b64decode((here/"supplement.b64").read_bytes()))
    assert sha256(data).hexdigest() == "b50a5ae6b17fcf332324836a6fc85f2a8c9a3e6a5b31bbf1ccc05e249491b2e6"
    extra = {}
    for row in data.splitlines():
        c, scale, *x = map(int, row.split())
        assert c not in extra and len(x) == 21*dimension(c) + 105
        extra[c] = [scale, *x]
    assert len(extra) == 506
    # Five zero-cost codes omitted by the original low-degree table.
    missing = {45141371560, 45141371520, 45141371392, 10747945640, 42991782400}
    for code in missing:
        assert any(all(not (code >> (j*(j-1)+2*i) & 3)
                       for i,j in combinations(quad,2))
                   for quad in combinations(range(7),4))
    seen = set()
    for directory, count, digest in [
        ("covered-root", 9057, "357b4bc5997457fec0b8eb6dd9769bc89ce093d6dcbeaff4a48dae390ebd3faf"),
        ("nice-triangle", 2096, "dc360c08cdfc1917bcae67a2ba7c2938a63a9bc7139f67b65266e75e5b383168"),
    ]:
        raw = gzip.decompress((source/directory/"bounds.txt.gz").read_bytes())
        assert sha256(raw).hexdigest() == digest and len(raw.splitlines()) == count
        for row in raw.splitlines():
            nums = iter(map(int, row.split()))
            c = next(nums)
            assert c not in seen and 0 < c < 4**21
            seen.add(c)
            cert = [100000]
            for size in (21*dimension(c), 105):
                z = [0]*size
                last = -1
                for _ in range(next(nums)):
                    i, a = next(nums), next(nums)
                    assert last < i < size
                    z[i] = a
                    last = i
                cert.extend(z)
            assert not list(nums)
            yield [c, *extra.pop(c, cert)]
    assert not extra and len(seen) == 11153 and not seen & missing


def endpoints():
    # A paired component uses four grids per two roots, a singleton three.
    def cap(g):
        return max(x for x in range(g+1) if 3*x-2*(x//2) <= g)
    for n in (1605, 1608, 1611, 1614):
        remaining = {}
        for g in range(2079//9+1):
            delta = n + 9*g - 2079
            if delta < 0:
                continue
            budget = 9*(2*n-2772-8*g)
            for v in range(budget//12+1):
                y = min(99, 2*delta+4*v, (14*delta+4*v)//3)
                x = 99-y
                h = 2*x+5*max(0, x-cap(g))+6*max(0, x-2*g//3)
                if 12*v+h <= budget:
                    remaining.setdefault(g, []).append(v)
        bounds = {g: (min(t), max(t)) for g,t in remaining.items()}
        print("n =", n, "grid counts and outer V ranges:", bounds)
        if n < 1614:
            assert not remaining
    assert (4158-1614)//3 == 848 and 209286+1614 == 210900


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp)/"bound"
        subprocess.run(["c++", "-O3", "-std=c++17", str(here/"bound.cpp"),
                        "-o", str(exe)], check=True)
        with (Path(tmp)/"input").open("w+") as f:
            for certificate in tables():
                print(*certificate, file=f)
            f.seek(0)
            subprocess.run([str(exe)], stdin=f, check=True)
    endpoints()
