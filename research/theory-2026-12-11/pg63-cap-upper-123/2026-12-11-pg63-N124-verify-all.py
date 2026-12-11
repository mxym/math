#!/usr/bin/env python3
"""N=124 proof component schedules. Python 3.10+, GNU g++/ld on Linux x86-64."""
from pathlib import Path
from collections import defaultdict
import argparse, subprocess, sys
P=Path(__file__).parent
N="2026-12-11-pg63-N124-"
O="2026-12-11-pg63-N125-"
G=defaultdict(list)
def add(group,file,*args,prefix=N):
 G[group].append([prefix+file,*map(str,args)])
def native(group,file,*args,prefix=N):
 add(group,file,"--memfd",*args,prefix=prefix)
add("geometry","pencil-arithmetic-verify.py")
add("geometry","K19-all34-reflag-verify.py")
for label in ("G2","G3","G4","G5","G6","G7","G8"):
 native("bad20","bad20-native-verify.py",label)
for r in (range(4),range(4,7),range(7,10)):
 native("no9","J10-dynamic-verify.py",*r)
add("no9","J9-K19-H47-double-verify.py")
for r in ((3,5,12),(19,),(21,26,28,32)):
 native("no9","J9-K19-mixed-verify.py",*r)
K18=[0,1,2,3,5,7,8,9,11,13,14,17,20,22,25,26,27,30,35,36,37,40,41,44,46,47,50,68,72,76,80,81,87,88,89,91,92,103,104,105,106,113,118]
assert len(K18)==43
for r in ((0,1,40),(2,3,5,7,8,9,11,13,14,17),(20,22,25,26,27,30,35,36,37,41),(44,46,47,50,68,72,76,80,81,87),(88,89,91,92,105,113,118)):
 assert set(r)<=set(K18)
 native("no9","J9-K18-two-deficit-verify.py",*r)
native("no9","J9-K18-hard-roofs-verify.py",103,104,106)
native("low","max44-live-new-pairs-verify.py",243,249,256,440,441)
for r in ((1,2,6),(8,11,14,19)):
 native("low","max45-new-pairs-verify.py",*r)
for label in ("Delta","Gamma"):
 add("middle",label+"-four-quota13-balance41-verify.py")
native("middle","Gamma20-H44-classification-verify.py",1,16570)
add("middle","H48-double-K19-23-24-verify.py")
add("middle","H48-H47-K19-24-24-verify.py","D",0,12)
for args in [(0,7,0),(0,9,40),(0,12,42),(1,5,0),(1,7,39),(1,9,41),(1,11,43),(2,5,0),(2,6,40),(2,8,41),(2,10,43),(3,5,38),(3,7,41),(3,9,43),(4,5,0),(4,6,42),(4,8,43,0,200),(4,8,43,200,444)]:
 native("high","high-small-fractional-union-P2disabled-v2-verify.py",*args)
for args in [(5,5,42),(5,6,43)]:
 native("high","high-small-fractional-colex-P2disabled-v2-verify.py",*args)
for args in [(5,7),(6,6,0,1000),(6,6,1000,50000)]:
 native("high","high-large-negative-verify.py",*args)
# Optional earlier local empty cases as a from-scratch cross-check, not new pair cases.
e18=[12,16,18,23,24,31,32,33,38,43,51,56,57,63,64,66,67,69,70,74,77,78,79,82,83,84,85,86,95,102,107]
assert len(e18)==31 and not(set(e18)&set(K18))
native("prior_empty","J9-K18-balanced-26-27-verify.py",*e18,prefix=O)
p=argparse.ArgumentParser()
p.add_argument("--group",choices=G)
p.add_argument("--list",action="store_true")
a=p.parse_args()
args=G[a.group] if a.group else [x for g,W in G.items() if g!="prior_empty" for x in W]
for file,*argv in args:
 print("RUN",file,*argv,flush=True)
 if not a.list:subprocess.run([sys.executable,str(P/file),*argv],cwd=P,check=True)
print("N124 selected component jobs",len(args),"listed" if a.list else "passed",flush=True)
