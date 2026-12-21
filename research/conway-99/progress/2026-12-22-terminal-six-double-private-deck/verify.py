#!/usr/bin/env python3
"""Use prior public 3d9c83e verify.py, its six inputs, and the gzip proof here."""
import sys, hashlib, gzip, json
from pathlib import Path
from fractions import Fraction as F
old, *inputs, proof = list(map(Path,sys.argv[1:]))
assert len(inputs)==6
source=old.read_bytes()
assert hashlib.sha256(source).hexdigest()=="59274faea6646cad1e1900aed2668abd575addaa3b38ebc690918fa1fe655a35"
proof_bytes=proof.read_bytes()
assert hashlib.sha256(proof_bytes).hexdigest()=="83c26a9c0058c4b494913486fd7f8379ac821961e2fafec3325ed63b7862d017"
records=json.loads(gzip.decompress(proof_bytes))
original_args=sys.argv
sys.argv=[str(old),*map(str,inputs)]
g={"__file__":str(old)}
exec(compile(source.decode().split("\nhashes=")[0],str(old),"exec"),g)
ee,ii,opts,O,ex=g["build_case"](0,0,1)
V=g["Vec"]
ms=[V((F(0),)*143+tuple(F(i==j)for j in range(13)))for i in range(11)]
profiles=((0,6,6),(1,4,2),(2,3,0),(2,2,2),(2,2,0),(3,3,0),(3,1,0),(4,1,0),(4,0,0),(5,0,0),(6,0,0))
delta=sum(((max(0,6-2*b)-u)*m for (b,_,u),m in zip(profiles,ms)),0*O)
step=ms[4]+delta
ii["rho.double-wide.iso"]=ii["rho.with-m4.iso"]-step
ii["rho.double-wide.good"]=ii["rho.with-m4.good"]-2*step
ii["rho.double-full.iso"]=ii["rho.double-wide.iso"]-2*ms[6]
ii["rho.double-full.good"]=ii["rho.double-wide.good"]-4*ms[6]
seen=set()
for r in records:
 assert (r["H"],r["Q"],r["T"],r["E"],r["GX"],r["floor"],r["ceil"],r["j0"],r["stock"]) == (0,1,0,0,-1,0,0,-1,-1)
 k=r["target"]
 assert k in ("minB","maxB") and k not in seen
 seen.add(k)
 out=0*O
 used=set()
 for m,n,w in r["mult"]:
  w=F(w)
  assert (m,n) not in used and (m=="i" and w>0 or m=="e" and w!=0)
  used.add((m,n))
  if ":" in n and n.split(":",1)[0] in g["sources"]:
   nm,a,b,c=n.split(":")
   assert b==m
   lab,row,weight=g["sources"][nm][int(a)][m][int(c)]
   assert row is not None and lab[0] in ("cone","color")
   assert lab[0]=="color" if m=="e" else F(weight)>0
   x=ex(g["sparse"](row))
  elif m=="i":
   assert n not in ("N337_floor",)
   x=ii[n]
  elif n=="_o":
   assert w==F(r["rhs"])
   x=O
  else:x=ee[n]
  out+=w*x
 assert len(out)==156 and out==opts[k]
 assert ("e","_o") in used
 val=F(r["rhs"])
 assert val>99306 if k=="minB" else val>-100291
 print(k,val,len(used),"terms")
assert seen=={"minB","maxB"}
print("Q=1,T=E=0: 99307 <= B <= 100290.")
