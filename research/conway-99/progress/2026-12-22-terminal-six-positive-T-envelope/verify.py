#!/usr/bin/env python3
"""Replay the full-deck price in each positive-T terminal-six case."""
import sys,json,gzip,hashlib
from fractions import Fraction as F
from pathlib import Path
old=Path(sys.argv[1]);inputs=list(map(Path,sys.argv[2:8]));proofs=list(map(Path,sys.argv[8:]))
assert len(inputs)==6 and len(proofs)==6
source=old.read_bytes()
assert hashlib.sha256(source).hexdigest()=="59274faea6646cad1e1900aed2668abd575addaa3b38ebc690918fa1fe655a35"
pins=["b1f68c741938d1cf46ea219bac31631d2c2bf3d7dc7715c4115b40d002e7c5f8","e33fda9215db609d38308f98eb5bb8db77b21c69528dd01e8c3fd4566d929c07","a17aefdac21679d49b5943cbca59922f86c8be8e9fa9a3f1711261c9c77be822","ccd22be528eb9d552ceb6ea3fa28fdf91e2256e4525149c3b6cf5770cd6819a3","0a8499daca75d9b0f458f9b8949d908d1ca24b195e10d52e88e6b3d8ac10df0c","f902aaa4ec7b3b53e6881d130cba240d909b75580c8b61fd69b584502816586c"]
records=[]
for p,sha in zip(proofs,pins):
  b=p.read_bytes();assert hashlib.sha256(b).hexdigest()==sha
  records.extend(json.loads(gzip.decompress(b)))
src=source.decode().split("\nhashes=")[0]
anchor="    opts={'empty':"
assert src.count(anchor)==1
src=src.replace(anchor,'''    scale=(12,8,4,4,6,0,2,0,0,0,0)
    bill=sum((a*m for a,m in zip(scale,ms)),0*O)
    ii['rho.double-full.iso']=N-SS-3*Z-bill
    ii['rho.double-full.good']=2*RG-9*SS+3*N-3*Z-2*bill
'''+anchor)
sys.argv=[str(old),*map(str,inputs)]
g={"__file__":str(old)}
exec(compile(src,str(old),"exec"),g)
table={
  (0,0):(99468,99960,1),
  (1,0):(99385,100172,2),
  (2,0):(99438,100035,2),
  (3,0):(99523,99906,1),
  (1,2):(99540,99997,2),
  (2,2):(99662,99830,2)}
seen=set()
for r in records:
  q,e=r["Q"],r["E"];key=(q,e);target=r["target"]
  assert (r["H"],r["T"],r["GX"],r["floor"],r["ceil"],r["j0"],r["stock"])==(0,-1,-1,0,0,-1,-1)
  assert key in table and (q,e,target) not in seen and target in ("minB","maxB","maxT")
  seen.add((q,e,target))
  ee,ii,opts,O,ex=g["build_case"](-1,e,q)
  opts["maxT"]=-ex(g["T"])
  bound=F(r["rhs"]);out=0*O;used=set()
  for mode,label,w in r["mult"]:
    w=F(w)
    assert (mode,label) not in used and (mode=="i" and w>0 or mode=="e" and w!=0)
    used.add((mode,label))
    if ":" in label and label.split(":",1)[0] in g["sources"]:
      nm,a,b,c=label.split(":");assert b==mode
      lab,row,weight=g["sources"][nm][int(a)][mode][int(c)]
      assert row is not None and lab[0] in ("cone","color")
      assert lab[0]=="color" if mode=="e" else F(weight)>0
      x=ex(g["sparse"](row))
    elif mode=="i":
      assert label not in ("N337_floor","conditional.floor","conditional.ceil")
      x=ii[label]
    elif label=="_o":
      assert w==bound
      x=O
    else:x=ee[label]
    out+=w*x
  assert len(out)==(165 if e else 162) and out==opts[target] and ("e","_o") in used
  mn,mx,t=table[key]
  assert bound>{"minB":mn-1,"maxB":-mx-1,"maxT":-t-1}[target]
  print(key,target,bound,len(used),"terms")
assert seen=={(q,e,k) for (q,e) in table for k in ("minB","maxB","maxT")}
print("Six full positive-T branches verified. On the terminal six-face T<=2 and E=2 implies T=2.")
