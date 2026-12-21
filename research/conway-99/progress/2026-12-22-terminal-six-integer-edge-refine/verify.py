#!/usr/bin/env python3
"""Use prior public 3d9c83e verify.py, its six inputs, and the gzip proof here."""
import sys, hashlib, gzip, json
from pathlib import Path
from fractions import Fraction as F
old=Path(sys.argv[1]);inputs=list(map(Path,sys.argv[2:8]));proofs=list(map(Path,sys.argv[8:]))
assert len(inputs)==6 and len(proofs)==3
source=old.read_bytes()
assert hashlib.sha256(source).hexdigest()=="59274faea6646cad1e1900aed2668abd575addaa3b38ebc690918fa1fe655a35"
hashes=["e028c85be5f9854680220015df2878113bc02e855f1634a2d4ab28601ba494a5","99c20448433f4414135ab8233297794bf23b60e7b7abaa14657f77b6b4ddccfa","b3048f049e759a4ea9339bd8ae2442a3ae1342c55a87ea77ba0a8111041b3b01"]
records=[]
for proof,sha in zip(proofs,hashes):
 b=proof.read_bytes();assert hashlib.sha256(b).hexdigest()==sha
 records.extend(json.loads(gzip.decompress(b)))
sys.argv=[str(old),*map(str,inputs)]
g={"__file__":str(old)}
exec(compile(source.decode().split("\nhashes=")[0],str(old),"exec"),g)
ee0,ii0,opts,O,ex=g["build_case"](0,0,1)
V=g["Vec"]
ms=[V((F(0),)*143+tuple(F(i==j)for j in range(13)))for i in range(11)]
profiles=((0,6,6),(1,4,2),(2,3,0),(2,2,2),(2,2,0),(3,3,0),(3,1,0),(4,1,0),(4,0,0),(5,0,0),(6,0,0))
delta=sum(((max(0,6-2*b)-u)*m for (b,_,u),m in zip(profiles,ms)),0*O)
step=ms[4]+delta
ii0["rho.double-wide.iso"]=ii0["rho.with-m4.iso"]-step
ii0["rho.double-wide.good"]=ii0["rho.with-m4.good"]-2*step
ii0["rho.double-full.iso"]=ii0["rho.double-wide.iso"]-2*ms[6]
ii0["rho.double-full.good"]=ii0["rho.double-wide.good"]-4*ms[6]
J=opts['minJ0i'];I=ex(g["I"]);B=opts['minB']
common={"minJ0":J,"maxJ0":-J,"minI":I,"maxI":-I,"empty":-O}
# strict lower bound on the signed target, or its exact value for 'empty'.
expected={
 (100285,0,-1,-1,"minJ0"):259,
 (100285,0,-1,-1,"maxJ0"):-261,
 (100285,0,-1,-1,"minI"):1040,
 (100285,0,-1,-1,"maxI"):-1044,
 (100285,0,1042,260,"empty"):-1,
 (0,99310,-1,-1,"minI"):1096,
 (0,99310,-1,-1,"maxI"):-1100,
 (0,99310,1098,-1,"minJ0"):287,
 (0,99310,1098,-1,"maxJ0"):-288}
seen=set()
for r in records:
 assert (r["H"],r["Q"],r["T"],r["E"],r["GX"],r["stock"]) == (0,1,0,0,-1,-1)
 k=r["target"];flo,cap,i,j=r["floor"],r["ceil"],r.get("ifield",-1),r["j0"]
 key=(flo,cap,i,j,k);assert key in expected and key not in seen
 seen.add(key)
 ee=ee0.copy();ii=ii0.copy()
 if flo:ii["conditional.floor"]=B-flo*O
 if cap:ii["conditional.ceil"]=cap*O-B
 if i>=0:ee["I.fix"]=I-i*O
 if j>=0:ee["J0.fix"]=J-j*O
 out=0*O;used=set();rhs=F(r["rhs"])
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
   assert label!="N337_floor"
   x=ii[label]
  elif label=="_o":
   assert k!="empty" and w==rhs
   x=O
  else:x=ee[label]
  out+=w*x
 assert len(out)==156 and out==common[k]
 if k=="empty":assert rhs==-1 and ("e","_o") not in used
 else:assert rhs>expected[key] and ("e","_o") in used
 print(key,rhs,len(used),"terms")
assert seen==set(expected)
print("Actual I even, J0 integer: 99311 <= B <= 100284.")
