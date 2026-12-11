#!/usr/bin/env python3
"""Author certificate driver for exclusion of a 129-cap in PG(6,3)."""
from argparse import ArgumentParser
from pathlib import Path
import sys, subprocess, time
assert __debug__, "Do not use python -O."
prefix="2026-12-11-pg63-"
groups={
 "foundation":[
  ("N131-dep-complete19-verify.py",),("N131-dep-match25-verify.py",),
  ("N130-bad20-verify.py",),("N129-bad20-mixed-verify.py",),
  ("N129-no9-glue-verify.py",)],
 "h46":[
  ("N130-j8-types-verify.py",),("N130-h46-special-verify.py",),("N129-h46-balanced-verify.py",)],
 "h47":[
  ("N131-h47-hill-classification-verify.py","D"),("N131-h47-hill-classification-verify.py","G"),
  ("N130-h47-pair-bitset.py","G",0,23000),("N130-h47-pair-bitset.py","G",23000,46000),
  ("N130-h47-pair-bitset.py","G",46000,68770),("N129-h47-balanced-verify.py","D",0,17154)],
 "h48":[
  ("N130-h47-with-gamma20-verify.py","G",1,85000),("N130-h47-with-gamma20-verify.py","G",85001,98876),
  ("N129-gamma-match26-verify.py",),("N129-four-gamma-match36-verify.py",),
  *[("N131-dep-alien-low-verify.py",t,d,4,39) for t in "DG" for d in (1,2)],
  ("N129-h48-pair-k19-verify.py",),("N129-h48-pair-k18-verify.py","D"),
  ("N129-h48-pair-k18-verify.py","G"),("N129-h48-h47-mixed-verify.py","D",0,12),
  ("N129-radical-9cell-verify.py",)],
 "h49to56":[
  ("N130-h44-with-delta20-verify.py",44),("N130-h45-with-delta20-verify.py",45),
  ("N131-h46-47-with-delta20-verify.py",46),("N131-h46-47-with-delta20-verify.py",47),
  ("N130-four-delta-hill-match37-verify.py",),
  *[("N129-delta-high-verify.py",r,9-r) for r in (4,3,2,1,0)]],
}
compiles={"N130-h46-special-verify.py","N129-h46-balanced-verify.py","N129-radical-9cell-verify.py"}
p=ArgumentParser()
p.add_argument("--group",choices=groups,action="append")
p.add_argument("--memfd",action="store_true",help="Linux-only C++ build without filesystem temporary objects")
p.add_argument("--list",action="store_true")
a=p.parse_args()
root=Path(__file__).resolve().parent
work=a.group or list(groups)
for name in work:
 for file,*args in groups[name]:
  if a.memfd and file in compiles:args+=["--memfd"]
  path=root/(prefix+file)
  print(name,path.name,*args,flush=True)
  if not a.list:
   assert path.is_file(),path
   t=time.monotonic()
   subprocess.run([sys.executable,"-u",str(path),*map(str,args)],check=True)
   print("PASS",path.name,*args,f"{time.monotonic()-t:.2f}s",flush=True)
if not a.list:print("N=129 verification complete:",",".join(work),flush=True)
