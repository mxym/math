#!/usr/bin/env python3
"""Use prior public 3d9c83e verify.py, its six inputs, and the gzip proof here."""
import sys, hashlib, gzip, json
from pathlib import Path
from fractions import Fraction as F
import os
old=Path(sys.argv[1]);inputs=list(map(Path,sys.argv[2:8]));proof=Path(sys.argv[8])
assert len(inputs)==6
source=old.read_bytes()
assert hashlib.sha256(source).hexdigest()=="59274faea6646cad1e1900aed2668abd575addaa3b38ebc690918fa1fe655a35"
raw=proof.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="75d4a6db85472278aa047e19bb48e4f149a4493a9d10cf015fda1ba1045607c0"
package=json.loads(gzip.decompress(raw))
assert (package['cutoff'],package['stronger'],package['low'],package['q'])==(99315,99315,True,1)
sys.argv=[str(old),*map(str,inputs)]
g={"__file__":str(old)}
exec(compile(source.decode().split("\nhashes=")[0],str(old),"exec"),g)
ee,ii,opts,O,ex=g["build_case"](0,0,1)
V=g["Vec"]
ms=[V((F(0),)*143+tuple(F(i==j)for j in range(13)))for i in range(11)]
profiles=((0,6,6),(1,4,2),(2,3,0),(2,2,2),(2,2,0),(3,3,0),(3,1,0),(4,1,0),(4,0,0),(5,0,0),(6,0,0))
delta=sum(((max(0,6-2*b)-u)*m for (b,_,u),m in zip(profiles,ms)),0*O)
step=ms[4]+delta
ii["rho.with-m4x2.iso"]=ii["rho.with-m4.iso"]-ms[4]
ii["rho.with-m4x2.good"]=ii["rho.with-m4.good"]-2*ms[4]
ii["rho.double-wide.iso"]=ii["rho.with-m4.iso"]-step
ii["rho.double-wide.good"]=ii["rho.with-m4.good"]-2*step
ii["rho.double-full.iso"]=ii["rho.double-wide.iso"]-2*ms[6]
ii["rho.double-full.good"]=ii["rho.double-wide.good"]-4*ms[6]
for nm, records in g["sources"].items():
  for k,r in enumerate(records):
    for j,(lab,row,w) in enumerate(r["e"]):
      if lab[0]=="color" and row:
        ee[f"{nm}:{k}:e:{j}"]=ex(g["sparse"](row))
ee.pop("_o",None)
C=len(O)
try:
  if os.environ.get("CONWAY_PURE_PYTHON")=="1":raise ImportError
  from flint import fmpq_mat,fmpq
  rr,rank=fmpq_mat([list(map(str,r)) for r in ee.values()]).rref()
  R=rr.tolist()
  rat=fmpq
except ImportError:
  # Pure Python exact fallback, slower; the equality pivots need no numeric solver.
  R=[list(map(F,row)) for row in ee.values()];rank=0;rat=F
  for col in range(C):
    z=next((j for j in range(rank,len(R)) if R[j][col]),None)
    if z is None:continue
    R[rank],R[z]=R[z],R[rank]
    d=R[rank][col]
    R[rank]=[a/d for a in R[rank]]
    for j, row in enumerate(R):
      if j!=rank and row[col]:
        d=row[col]
        R[j]=[a-d*b for a,b in zip(row,R[rank])]
    rank+=1
assert rank==98
piv=[next(i for i,x in enumerate(R[j])if x)for j in range(rank)]
assert [R[j][p]for j,p in enumerate(piv)]==[1]*rank
free=[i for i in range(C)if i not in piv]
rp=[tuple(R[j][i]for i in free)for j in range(rank)]
def project(row):
  out=[rat(str(row[i])) for i in free]
  for j,p in enumerate(piv):
    if row[p]:
      d=rat(str(row[p]))
      out=[a-d*b for a,b in zip(out,rp[j])]
  return tuple(out)
def plus(X,Y,a=1):
  return tuple(x+a*y for x,y in zip(X,Y))
OZ=project(O);ZERO=tuple(0*x for x in OZ)
assert any(OZ)
n,v,T,E,R0,P,D,G,S,J0,X,K,W,Y,Q0,I=(
    g[k] for k in ("n","v","T","E","R","P","D","G","Sg","J0","X339","K236","W","Y","Q0","I"))
B=opts["minB"]
nA=7*S-2*R0+4*(P+G)+2*X
# Only actually used branch coordinates are included here.
wforms={"B":B,"J0":opts["minJ0i"],"Spar":F(1,2)*(ex(S)-O),"Ihalf":F(1,2)*ex(I),
        "Rhalf":F(1,2)*ex(R0),"GX":ex(G),"P":ex(P),"D":ex(D),"X":ex(X),"K":ex(K),"W":ex(W),
        "Y":ex(Y),"ndiffhalf":F(1,2)*ex(nA-S)}
for k in ("G014","G123","G333","G335","G222"):wforms[k]=ex(g["lift"](v[k]))
for j in range(11):wforms["m"+str(j)]=ms[j]
wf={k:project(x)for k,x in wforms.items()}
names=package["keys"];assert len(set(names))==len(names)
wbranch=set();base_cache={}
def getbase(k):
  if k not in base_cache:
    if ":" in k and k.split(":",1)[0] in g["sources"]:
      nm,a,b,c=k.split(":");assert b=="i"
      lab,row,weight=g["sources"][nm][int(a)][b][int(c)]
      assert row is not None and lab[0] in ("cone","color") and F(weight)>0
      x=ex(g["sparse"](row))
    else:
      assert k not in ("N337_floor","conditional.floor")
      x=ii[k]
    base_cache[k]=project(x)
  return base_cache[k]
nodes=leaves=intervals=0
def ver_combo(mul,target,trail,cut):
  D=int(mul[0]);assert D>0
  out=ZERO;seen=set()
  for j,c in mul[1]:
    assert type(j)is int and 0<=j<len(names) and j not in seen
    seen.add(j)
    k=names[j];c=int(c);assert c>0
    if k.startswith("branch."):
      h=int(k.split(".")[1]);assert 0<=h<len(trail)
      x=trail[h]
    elif k=="conditional.ceil":x=plus(tuple(-x for x in wf["B"]),OZ,cut)
    else:x=getbase(k)
    out=plus(out,x,c)
  assert out==tuple(D*x for x in target)
def walk(node,trail=()):
  global nodes,leaves,intervals
  nodes+=1
  mode=node[0]
  if mode==0:
    assert len(node)==2
    ver_combo(node[1],tuple(-x for x in OZ),trail,99315)
    leaves+=1
  elif mode==1:
    z,k,a,L,R=node;assert type(a)is int and k in wf
    wbranch.add(k)
    w=wf[k]
    walk(L,trail+(plus(tuple(-x for x in w),OZ,a),))
    walk(R,trail+(plus(w,OZ,-(a+1)),))
  elif mode==2:
    z,k,a,b,l,lp,h,hp,kids=node
    assert type(a)is int and type(b)is int and k in wf
    wbranch.add(k);intervals+=1
    l,h=F(l),F(h)
    w=wf[k]
    ver_combo(lp,plus(w,OZ,-rat(str(l))),trail,99315)
    ver_combo(hp,plus(tuple(-x for x in w),OZ,-rat(str(h))),trail,99315)
    assert a==-((-l.numerator)//l.denominator)
    assert b==(-h).numerator//(-h).denominator
    assert len(kids)==max(0,b-a+1)
    if not kids:leaves+=1
    for j,kid in zip(range(a,b+1),kids):
      walk(kid,trail+(plus(tuple(-x for x in w),OZ,j),plus(w,OZ,-j)))
  else:raise AssertionError(mode)
walk(package["tree"])
assert (nodes,leaves)==(910,532)
print("Used integer coordinates:",", ".join(sorted(wbranch)))
print("Verified exact tree:",nodes,"nodes,",leaves,"closed leaves,",intervals,"certified interval nodes")
print("Q=1,T=E=0: G337>=99316.")
