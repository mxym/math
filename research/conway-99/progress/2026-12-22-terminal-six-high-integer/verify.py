#!/usr/bin/env python3
"""Use prior public 3d9c83e verify.py, its six inputs, and the gzip proof here."""
import sys, hashlib, gzip, json
from pathlib import Path
from fractions import Fraction as F
old, *inputs, proof = list(map(Path,sys.argv[1:]))
assert len(inputs)==6
source=old.read_bytes()
assert hashlib.sha256(source).hexdigest()=="59274faea6646cad1e1900aed2668abd575addaa3b38ebc690918fa1fe655a35"
assert hashlib.sha256(proof.read_bytes()).hexdigest()=="11707d667dae1f1aabefd3bf7fe5fb4b7a76d7c0227b8743555c0b94d0679e7a"
records=json.loads(gzip.decompress(proof.read_bytes()))
original_args=sys.argv
sys.argv=[str(old),*map(str,inputs)]
g={"__file__":str(old)}
exec(compile(source.decode().split("\nhashes=")[0],str(old),"exec"),g)
ee,ii,opts,O,ex=g["build_case"](0,0,1)
ii["conditional.floor"]=-opts["maxB"]-100365*O
seen=set()
for r in records:
 assert (r["H"],r["Q"],r["T"],r["E"],r["GX"],r["floor"],r["ceil"],r["j0"],r["stock"]) == (0,1,0,0,-1,100365,0,-1,-1)
 k=r["target"]
 assert k in ("minJ0","maxJ0") and k not in seen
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
 assert len(out)==156 and out==opts[k+"i"]
 assert ("e","_o") in used
 val=F(r["rhs"])
 assert val>263 if k=="minJ0" else val>-264
 print(k,val,len(used),"terms")
assert seen=={"minJ0","maxJ0"}
print("Q=1,T=E=0: B>=100365 forces 263<J0<264; impossible.")
