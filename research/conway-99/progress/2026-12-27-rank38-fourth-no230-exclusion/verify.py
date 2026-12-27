"""Exact replay of the two no-230 lower bounds. Python standard library only."""
import base64
import gzip
import hashlib
import io
import json
import tarfile
import zipfile
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
N = 138  # 137 station coordinates, then the constant


def require(condition, message):
    if not condition:
        raise ValueError(message)


def pinned(data, digest):
    require(hashlib.sha256(data).hexdigest() == digest, "input hash mismatch")
    return json.loads(data)


def read_data():
    loc = ROOT / "2026-12-23-rank38-four-family-overlap-2986"
    chunks = [(loc / ("rank38-four-families.zip.b64.%02d" % i)).read_bytes()
              for i in range(13)]
    raw = base64.b64decode(b"".join(chunks))
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        atlas = pinned(gzip.decompress(z.read("atlas.json.gz")),
                       "a19e8033e417c81449f0d0143160f105bbb4c768786fd08c27a13b1da6556459")
        colors = pinned(gzip.decompress(z.read("unres.json.gz")),
                        "cb563fb07cb43c016c60f2c3f3e2d75d95b76b5f888318771b590254fe6668c7")
    src = ROOT / "2026-12-21-rank38-six-type-convex" / "replay.tar.gz"
    with tarfile.open(src, "r:gz") as t:
        cones = pinned(gzip.decompress(t.extractfile("./certificates.json.gz").read()),
                       "fa54659cb5d05514427fee9ec77dd9734e6b23ef96b9b21a5c326566b1ba0de5")
    src = ROOT / "2026-12-26-rank38-fourth-angle-five" / "joint.b64"
    joint = pinned(gzip.decompress(base64.b64decode(src.read_bytes())),
                   "a5aa1b037c738949b4382764d7dc06748e0e044d05498432b3ce23c7503b183b")
    return atlas, colors, cones, joint


def lin(*terms):
    out = [Q(0)] * N
    for factor, row in terms:
        require(len(row) == N, "wrong row size")
        factor = Q(factor)
        for i, x in enumerate(row):
            if x:
                out[i] += factor * Q(x)
    return tuple(out)


def inputs():
    atlas, colors, cones, joint = read_data()
    native = atlas["native"]
    one = (0,) * (N - 1) + (1,)
    ge = {k: v for k, v in atlas["ie"]
          if k.startswith("atom") or k.startswith("('triWminusC',")}
    eq = {}

    def atoms(row):
        return lin(*[(v, ge["atom" + k]) for k, v in row.items()])

    def register(rows, name, v):
        if name in rows:
            require(rows[name] == v, "inconsistent duplicate " + name)
        rows[name] = v

    for cert in colors:
        for kind, rows in (("e", eq), ("i", ge)):
            for label, coeff, _ in cert[kind]:
                if label[0] == "color":
                    register(rows, str(label), atoms(coeff))
    for cert in cones:
        for label, coeff, _ in cert["i"]:
            if label[0] == "cone":
                name = "cone/" + json.dumps(label[1], separators=(",", ":"))
                register(ge, name, atoms(coeff))
    for name, data in joint.items():
        if name.startswith("allfourth/"):
            register(ge, name, atoms(data[0]))

    half = Q(1, 2)
    d = lin((half, native["G016"]))
    u = lin((344, native["U228"]))
    eq["abs18"] = lin((half, native["G018"]))
    eq["absT"] = lin((half, native["G026"]), (-4, native["G121"]))
    v = lin((344, native["U230"]))
    ge["121all"] = lin((2772, one), (-1, native["G121"]))
    ge["FanoCoc"] = lin((1, native["G222"]), (-1, native["G014"]))

    # Rebuild the raw-edge inequality with the literal triangle-pair count.
    s = lin((1, native["C123"]), (-99, one))
    e = lin((693, ge["atom770"]))
    theta = lin((693, ge["atom3803"]))
    psi = lin((295218, ge["atom912"]), (-96, s), (10, e))
    r = lin((693, ge["atom486"]), (-26, s), (6, e), (2, theta), (4, psi))
    w = lin((half, native["C028"]), (-6, s), (1, e))
    j = native["C222"]
    ell = lin((1, native["C339"]), (-231, one), (-22, j))
    require(4158 + 3696 - 16 * 63 == 6846, "literal constant")
    ge["prism042"] = lin(
        (half, native["C042"]), (-6846, one), (4, ell),
        (-560, s), (132, e), (-14, theta), (-27, psi),
        (-1155, j), (-140, w), (3, r))
    return ge, eq, lin((1, d), (Q(-1, 4), u), (Q(1, 16), v)), one


def verify(data, name, sizes, floor_bound):
    ge, eq, objective, one = data
    cert = json.loads((HERE / name).read_text())
    terms = []
    for tag, rows, count in (("i", ge, sizes[0]), ("e", eq, sizes[1])):
        weights = cert[tag]
        require(len(weights) == len(dict(weights)) == count, "row count")
        for key, raw in weights:
            value = Q(raw)
            require(value > 0 if tag == "i" else value != 0, "bad sign")
            if name == "reduced.json":
                require(not key.startswith("allfourth/"), "unexpected joint row")
            terms.append((value, rows[key]))
    v = Q(cert["v"])
    require(floor_bound < v < floor_bound + 1, "lower bound")
    require(lin(*terms, (v, one)) == objective, "certificate identity")
    # At V = 0 the rooted square inequality holds for these same D,U.
    require(3792 * floor_bound > 572913 and 3792 * Q(1, 4) > 176,
            "insufficient to contradict the upper bound")
    print(f"PASS {name} over {N} entries, {sizes[0]} positive and {sizes[1]} signed")
    print(f"  D - U/4 + V/16 > {floor_bound}. For V = 0, D >= {floor_bound + 1}.")


if __name__ == "__main__":
    data = inputs()
    verify(data, "bound.json", (65, 71), 168)
    verify(data, "reduced.json", (67, 69), 155)
    print("At V = 0 both bounds contradict 3792 D <= 572913 + 176 U for U >= 0.")
    print("Rank 38 without genuine 018 and 026 requires genuine 230.")
