#!/usr/bin/env python3
"""Author replay scheduler for the P2-free PG(6,3) exclusion of 123; run without -O.
Export exact pinned files to the directory containing this program.
Previously proved geometric lemmas are checked separately by the prior package.
"""
import argparse, subprocess, sys
from pathlib import Path

assert __debug__
D=Path(__file__).resolve().parent
N="2026-12-11-pg63-N123-"
OLD="2026-12-11-pg63-N124-"
jobs={}
def put(group, name, *args, old=False):
    jobs.setdefault(group, []).append(((OLD if old else N)+name, *map(str,args)))

put("geometry", "K19-all34-reflag-verify.py",old=True)
for g in ("G2","G3","G4","G5","G6","G7","G8"):
    put("no9","bad20-native-verify.py","--memfd",g)
put("no9","J10-dynamic-verify.py","--memfd")
for a,b in ((0,19),(19,21),(21,25),(25,34)):
    put("no9","J9-K19-H47-double-verify.py",a,b)
for ids in ((3,5,12),(21,26,28,32)):
    put("no9","J9-K19-mixed-verify.py","--memfd",*ids)
put("class19","J9-K19-Class19-four-families-replay.py","--memfd",19)
put("class19","J9-K19-Class19-double45-joint-fast-resume-v3-verify.py","--memfd",19)
for ids in (
 (0,1,2,3,5,7,8,9,11,12,13,14,16,17,18,20,22,23,24,25,26,27,30,31,32),
 (33,35,36,37,38,40,41,43,44,46,47,50,51,56,57,63,64,66,67,68,69,70,72,74,76),
 (77,78,79,80,81,82,83,84,85,86,87,88,89,91,92,95,102,103,104,105,106,107,113,118),
):
    put("no9","J9-K18-all-roofs-other-K19J9-verify.py","--memfd",*ids)
put("low","max44-live-new-pairs-verify.py","--memfd")
put("low","max45-K18-mixed-verify.py","--memfd")
put("middle","4bank-integer-pack-verify.py","Delta")
for f in ("Gamma-fourbank-affine-integer-verify.py","Delta-triple-quota13-bound28-verify.py",
          "Delta-triple28-four-quotas-verify.py","Gamma-triple28-four-quotas-verify.py",
          "H48-double-K19-22-24-verify.py"):
    put("middle",f)
B=N+"ordinary-K19-four-true-quota-farkas-"
for k,m,f in (("Gamma","base",2),("Delta","base",3),("Delta","extra11",1)):
    put("middle","ordinary-K19-four-true-quota-integer-verify.py",k,m,
        *(B+k+"-"+m+"-certificate-part"+str(i)+".txt" for i in range(f)))
for d in (8,9):
    put("middle","ordinary-K19-H48-mixed-stream-verify.py","Delta",d)
for k,a,b in (("Delta",0,3000),("Delta",3000,17154),("Gamma",0,3825)):
    put("middle","ordinary-K19-doubleH47-verify.py",k,a,b)
put("high","high-v3-coverage-check.py")
small = [(0,7,0),(0,9,39),(0,12,41),
         (1,5,0),(1,7,38),(1,9,40),(1,11,42),(1,12,44),
         (2,5,0),(2,6,39),(2,8,40),(2,10,42),
         (3,5,37),(3,7,40),(3,9,42),
         (4,5,39),(4,6,41),(4,8,42),(4,9,44,180,320),(5,5,41),(5,6,42)]
assert len(small)==21
for args in small:
    put("high","high-small-P2disabled-v3-verify.py","--memfd",*args)
put("high","high-negative-first-r0-s13-v1-verify.py","--memfd",0,13)
for args in ((2,11), (3,10), (4,9,0,90), (4,9,90,180), (4,9,320,444)):
    put("high","high-negative-first-extreme-v1-verify.py","--memfd",*args)
for r,s,intervals in ((5,7,[(0,2544)]),(5,8,[(0,600),(600,2544)]),
                      (6,6,[(0,12653)]),(6,7,[(0,1500),(1500,12475),(12475,12653)])):
    for a,b in intervals:
        put("high","high-large-negative-allow-raw-verify.py","--memfd",r,s,a,b)
p=argparse.ArgumentParser()
p.add_argument("--group",choices=tuple(jobs),action="append")
p.add_argument("--list",action="store_true")
ns=p.parse_args()
for g in ns.group or tuple(jobs):
    for f,*ar in jobs[g]:
        cmd=[sys.executable, f, *ar]
        print(g," ".join(cmd),flush=True)
        if not ns.list:
            subprocess.run(cmd,check=True,cwd=D)
print("N123 selected replay jobs complete" if not ns.list else "N123 listed jobs",
      sum(len(jobs[g]) for g in ns.group or tuple(jobs)),flush=True)
