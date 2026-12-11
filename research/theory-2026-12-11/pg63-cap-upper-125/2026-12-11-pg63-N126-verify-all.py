#!/usr/bin/env python3
"""Replay the new N=126 component certificates. See the manifest for independent inherited local inputs."""
import argparse, pathlib, subprocess, sys
ROOT=pathlib.Path(__file__).resolve().parent
PRE="2026-12-11-pg63-N126-"
def spread(a,b):return tuple(map(str, range(a,b+1)))
G={
 "foundation":[
   ("bad20-verify.py",(f"G{g}",)) for g in range(2,9)
 ]+[
   ("J10-H46-pair-verify.py",("--memfd",)),
   ("J9-K19-H47-pair-verify.py",()),
   ("J9-K19-H46-pair-verify.py",("--memfd",)+spread(0,11)),
   ("J9-K19-H46-pair-verify.py",("--memfd",)+spread(12,22)),
   ("J9-K19-H46-pair-verify.py",("--memfd",)+spread(23,33)),
   ("J9-K18-projective-cover-verify.py",()),
   ("J9-K18-74-representatives-verify.py",("--memfd",)),
 ],
 "low":[
   ("Delta-four-delete39-verify.py",()),
   ("Gamma-four-delete39-verify.py",()),
   ("Gamma-intact20-H45-verify.py",("--memfd","G")),
   ("H48-pair-K19-2425-local-verify.py",()),
   ("H48-H47-K19-2525-local-verify.py",("D","0","-1")),
   ("J8-three-orbit-verify.py",()),
   ("max45-quotient-deficits-verify.py",()),
   ("max45-K18-J8-projective-cover-verify.py",()),
   ("max45-K18-J8-dynamic-positive-verify.py",("--memfd",)),
   ("max45-K18-J8-seven-representatives-verify.py",("--memfd",)),
 ],
 "high":[("high-r0-r4-verify.py",("--memfd",str(r),str(s))) for r,s in
    [(0,i) for i in range(7,13)]+[(1,5),(2,5),(3,5),(4,5),(1,11),(2,10),(3,9),(4,8)]]
   +[("high-r5-r6-negative-first-verify.py",("--memfd",str(r),str(s))) for r,s in [(5,5),(5,6),(5,7),(6,6)]],
}
p=argparse.ArgumentParser();p.add_argument("--group", choices=list(G));p.add_argument("--list", action="store_true");o=p.parse_args()
for g,x in G.items():
 if o.group and g!=o.group:continue
 for f,a in x:
  name=PRE+f
  print(g,sys.executable,name,*a,flush=True)
  if not o.list:subprocess.run([sys.executable,str(ROOT/name),*a],check=True)
if not o.list:print("requested new N126 certificates passed",o.group or "all",flush=True)
