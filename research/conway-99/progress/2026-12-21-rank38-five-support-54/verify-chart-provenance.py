#!/usr/bin/env python3
"""Compare the published 54/56 certificate rows with a regenerated station chart."""
import argparse
import gzip
import json
import re
from pathlib import Path

from flint import fmpq, fmpq_mat


def read(p):
    with gzip.open(p, "rt") as f:
        return json.load(f)


def matrix(rows):
    return fmpq_mat([[fmpq(x) for x in row] for row in rows])


def key(obj):
    return json.dumps(obj, separators=(",", ":"))


def verify(chart, index, cert_dir):
    lookup = dict(chart["ie"])
    native = chart["native"]
    raw = {key(x): i for i, x in enumerate(index["raw"])}
    basis = matrix([
        native[label] if isinstance(label, str)
        else lookup[f"atom{raw[key(label)]}"]
        for label in index["final"]
    ])
    assert basis.nrows() == basis.ncols() == 138 and basis.det()
    synthetic = re.compile(r"(?:no\d{3}|no024-tangent-\d+|parity-tangent-\d+|Fano-four|Fano-198|theta6-cap6802)")
    for suffix in ("faces", "floors"):
        package = read(cert_dir / f"{suffix}.json.gz")
        names = sorted(package["native"])
        assert matrix([package["native"][k] for k in names]) * basis == matrix([native[k] for k in names])
        names = sorted(package["rows"].keys() & lookup.keys())
        assert matrix([package["rows"][k] for k in names]) * basis == matrix([lookup[k] for k in names])
        for k in package["rows"].keys() - lookup.keys():
            if k in native:
                assert matrix([package["rows"][k]]) * basis == matrix([native[k]])
            else:
                assert synthetic.fullmatch(k), k
        print(f"{suffix}: {len(names)} regenerated chart rows match exactly")


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("chart", type=Path)
    p.add_argument("atom_index", type=Path)
    p.add_argument("--certificate-dir", type=Path, default=Path(__file__).parent)
    args = p.parse_args()
    verify(read(args.chart), read(args.atom_index), args.certificate_dir)
