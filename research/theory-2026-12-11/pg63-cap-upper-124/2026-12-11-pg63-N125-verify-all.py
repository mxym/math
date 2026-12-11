#!/usr/bin/env python3
"""Exact additions for the N=125 author computation. Uses Linux/GNU native mode."""
from pathlib import Path
import argparse, os, subprocess, sys
from collections import defaultdict
ROOT=Path(__file__).parent
def f(v):return str(v)
PFX="2026-12-11-pg63-N125-"
OLD="2026-12-11-pg63-N126-"
G=defaultdict(list)
def run(g,file,*args,old=False):
    G[g].append([(OLD if old else PFX)+file,*(str(a) for a in args)])
def native(g,file,*args,old=False):run(g,file,"--memfd",*args,old=old)
for v in ("G2","G4","G5","G8"):run("no9","bad20-physical-verify.py",v)
native("no9","J10-physical-verify.py")
run("no9","J9-H47-double-physical-verify.py")
for a,b in [(0,12),(12,23),(23,34)]:native("no9","J9-H46-mixed-physical-verify.py",*range(a,b))
native("no9","J9-H47-H45-physical-verify.py",2,4,5,19,20,21,23,24,26,27,33)
run("no9","J9-K18-projective-cover-verify.py",old=True)
native("no9","J9-K18-balanced-26-27-verify.py")
run("low","J8-three-orbit-verify.py",old=True)
run("low","max44-K17-projective-cover-verify.py")
native("low","max44-K17-pairs-verify.py")
run("low","max45-K18-J8-projective-cover-verify.py",old=True)
native("low","max45-K18-26-27-verify.py")
for t in ("Delta","Gamma"):
    run("middle",t+"-triple-balanced28-verify.py")
    run("middle",t+"-four-balanced40-verify.py")
for t in ("D","G"):native("middle","ordinary-K19-H44-classification-verify.py",t)
run("middle","H48-double-K19-24-24-verify.py")
for a,b in [(1,4000),(4001,8000),(8001,11165)]:native("high","Delta20-H43-classification-verify.py",a,b)
run("high","Delta-four-quota13-verify.py")
for a,b in [(0,7),(1,5),(2,5),(3,5),(4,5)]:native("high","Delta-high-raw-verify.py",a,b,0)
for a,b,g in [(0,9,41),(1,7,40),(1,9,42),(2,6,41),(2,8,42),(3,7,42),(4,6,43)]:
    native("high","Delta-high-coupled-footprint-P2disabled-v2-verify.py",a,b,g)
for a,b,g in [(0,12,43),(1,11,44),(2,10,44),(3,9,44)]:
    native("high","Delta-high-fractional-union-P2disabled-v2-verify.py",a,b,g)
for z,w in [(0,160),(160,260),(260,350),(350,444)]:
    native("high","Delta-high-fractional-union-P2disabled-v2-verify.py",4,8,44,z,w)
for a,b in [(5,5),(5,6)]:native("high","Delta-high-raw-verify.py",a,b,33+a+b)
native("high","high-r5r6-negative-exact-verify.py",5,7)
native("high","high-r5r6-negative-exact-verify.py",6,6,0,1000)
native("high","high-r5r6-negative-exact-verify.py",6,6,1000,50000)

p=argparse.ArgumentParser()
p.add_argument("--group",choices=G)
p.add_argument("--list",action="store_true")
a=p.parse_args()
Q=G[a.group] if a.group else [z for W in G.values() for z in W]
for file,*args in Q:
    print("RUN",file,*args,flush=True)
    if not a.list:
        subprocess.run([sys.executable,str(ROOT/file),*args],check=True,cwd=ROOT)
print("N125 scheduled component count",len(Q),"listed" if a.list else "all selected passed",flush=True)
