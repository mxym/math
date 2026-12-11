#!/usr/bin/env python3
"""Reproduce all finite certificates for exclusion of a 130-cap in PG(6,3)."""
from argparse import ArgumentParser
from pathlib import Path
import subprocess,sys,time
assert __debug__, "Do not run using -O."
prefix="2026-12-11-pg63-"
groups={
  "foundation":[
    ("N131-dep-complete19-verify.py",),("N131-dep-match25-verify.py",),
    ("N130-bad20-verify.py",),("N130-no9-glue-verify.py",),
    ("N130-moment-and-griesmer-verify.py",)],
  "h46":[
    ("N130-deficit-plane-verify.py",),("N130-j8-types-verify.py",),
    ("N130-h46-special-verify.py",)],
  "h47":[
    ("N131-h47-hill-classification-verify.py","D"),
    ("N131-h47-hill-classification-verify.py","G"),
    ("N130-h47-pair-bitset.py","D",0,17154),
    ("N130-h47-pair-bitset.py","G",0,23000),
    ("N130-h47-pair-bitset.py","G",23000,46000),
    ("N130-h47-pair-bitset.py","G",46000,68770)],
  "h48":[
    ("N130-h47-with-gamma20-verify.py","G",1,85000),
    ("N130-h47-with-gamma20-verify.py","G",85001,98876),
    ("N130-four-gamma-hill-match35-verify.py",),
    *[("N131-dep-alien-low-verify.py",t,d,4,39) for t in "DG" for d in (1,2)],
    ("N130-h48-pair-k19-verify.py",),
    ("N130-h48-pair-k18-verify.py","D"),("N130-h48-pair-k18-verify.py","G"),
    ("N130-h48-radical-verify.py",)],
  "h49to56":[
    ("N130-h44-with-delta20-verify.py",44),("N130-h45-with-delta20-verify.py",45),
    ("N131-h46-47-with-delta20-verify.py",46),("N131-h46-47-with-delta20-verify.py",47),
    ("N130-four-delta-hill-match37-verify.py",),
    *[("N130-delta-high-near-verify.py",r,8-r) for r in (4,3,2,1,0)]],
}
parser=ArgumentParser()
parser.add_argument("--group",choices=groups,action="append")
parser.add_argument("--memfd",action="store_true",help="compile the h46 C++ checker in memory on Linux")
parser.add_argument("--list",action="store_true")
args=parser.parse_args()
root=Path(__file__).resolve().parent
work=args.group or list(groups)
for group in work:
  for name,*params in groups[group]:
    if args.memfd and name=="N130-h46-special-verify.py":params.append("--memfd")
    src=root/(prefix+name)
    assert src.is_file() or args.list,src
    print(group,src.name,*params,flush=True)
    if not args.list:
      t=time.monotonic()
      subprocess.run([sys.executable,"-u",str(src),*map(str,params)],check=True)
      print("PASS",src.name,*params,f"{time.monotonic()-t:.2f}s",flush=True)
if not args.list:print("N=130 exact certificate verification complete for:",",".join(work),flush=True)
