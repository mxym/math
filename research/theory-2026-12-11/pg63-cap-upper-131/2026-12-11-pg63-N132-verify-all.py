#!/usr/bin/env python3
"""From a directory with the fixed files named exactly as in the manifest."""
import argparse, os, pathlib, subprocess, sys, time
ROOT=pathlib.Path(__file__).parent
PREFIX="2026-12-11-pg63-N132-"
CHECKS=[("bad20-verify.py",[]),("match25-verify.py",[]),("near-hill-verify.py",[])]
for k in "DG":
 for d,r,z in [(1,4,49),(2,3,48),(3,2,47)]:
  CHECKS.append(("alien-low-verify.py",[k,str(d),str(r),str(z)]))
 for d,r,z in [(4,0,44),(4,1,46),(5,0,45)]:
  CHECKS.append(("alien-high-verify.py",[k,str(d),str(r),str(z)]))
CHECKS.extend((s+"-verify.py",[]) for s in ["h53-energy","h52-energy","h51-energy","h48-catalog","h48-flag","max46","delta-negative"])
parser=argparse.ArgumentParser()
parser.add_argument("--skip-delta",action="store_true",help="Run everything except the separately replayable longest part.")
parser.add_argument("--only-delta",action="store_true")
parser.add_argument("--old-no9",type=pathlib.Path,help="Optional pinned pg63-N134-no9solid-verify.py as an additional local check.")
op=parser.parse_args()
if op.skip_delta and op.only_delta:parser.error("select at most one partial mode")
if op.only_delta:CHECKS=CHECKS[-1:]
if op.skip_delta:CHECKS=CHECKS[:-1]
T=time.monotonic()
env=dict(os.environ);env.pop("PYTHONOPTIMIZE",None)
if op.old_no9:subprocess.run([sys.executable,str(op.old_no9)],check=True,env=env)
for name,args in CHECKS:
 name=PREFIX+name
 print("CHECK",name,*args,flush=True)
 subprocess.run([sys.executable,"-u",str(ROOT/name),*args],check=True,env=env)
print("PASS",len(CHECKS),"sections",round(time.monotonic()-T,1),"seconds",flush=True)
