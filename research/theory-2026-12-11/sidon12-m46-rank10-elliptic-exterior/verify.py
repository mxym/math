#!/usr/bin/env python3
"""Exact certificates for the ambient m46/rank10/nontrivial-radical, exterior rank-2 case."""
from collections import Counter
import json
assert __debug__
CERT=json.loads(r'''{"0,0":[["+0:Aodd",48],["+1:b4",15],["+1:A1",2],["+2:b4",15],["+2:A1",2],["+3:b4",15],["+3:A1",2],["+total odd",48],["-1:A2",1],["-2:A2",1],["-3:A2",1]],"0,1":[["+0:Aodd",48],["+1:b4",15],["+1:A1",2],["+2:b4",15],["+2:A1",2],["+3:b4",15],["+3:A1",2],["+total odd",48],["-1:b12",49],["-1:A2",1],["-2:b12",49],["-2:A2",1],["-3:A2",1]],"1,0":[["+0:Aodd",48],["+1:b4",15],["+1:A1",2],["+2:b4",15],["+2:A1",2],["+3:b4",15],["+3:A1",2],["+total odd",48],["-1:b12",49],["-1:A2",1],["-2:b12",49],["-2:A2",1],["-3:A2",1]],"1,1":[["+0:Aodd",48],["+1:b4",15],["+1:A1",2],["+2:b4",15],["+2:A1",2],["+3:b4",15],["+3:A1",2],["+total odd",48],["-1:b12",49],["-1:A2",1],["-2:b12",49],["-2:A2",1],["-3:A2",1]],"2,0":[["+0:A1",7683],["+0:A2",2477],["+0:Aodd",29232],["+1:A2",143],["+1:A3",52],["+2:b4",16821],["+2:A1",5751],["+2:A2",54],["+3:A2",143],["+3:A3",52],["+total odd",39312],["-0:A3",67],["-0:A4",13],["-1:A1",390],["-1:A4",13],["-2:A3",37],["-2:A4",13],["-3:A1",390],["-3:A4",13]],"2,1":[["+0:A1",7683],["+0:A2",2477],["+0:Aodd",29232],["+1:A2",143],["+1:A3",52],["+2:b4",16821],["+2:A1",5751],["+2:A2",54],["+3:A2",143],["+3:A3",52],["+total odd",39312],["-0:A3",67],["-0:A4",13],["-1:A1",390],["-1:A4",13],["-2:A3",37],["-2:A4",13],["-3:A1",390],["-3:A4",13]],"4,0":[["+0:A1",7683],["+0:A2",2477],["+0:Aodd",29232],["+1:b4",16821],["+1:A1",5751],["+1:A2",54],["+2:A2",143],["+2:A3",52],["+3:A2",143],["+3:A3",52],["+total odd",39312],["-0:A3",67],["-0:A4",13],["-1:A3",37],["-1:A4",13],["-2:A1",390],["-2:A4",13],["-3:A1",390],["-3:A4",13]],"4,1":[["+0:A1",7683],["+0:A2",2477],["+0:Aodd",29232],["+1:b4",16821],["+1:A1",5751],["+1:A2",54],["+2:A2",143],["+2:A3",52],["+3:A2",143],["+3:A3",52],["+total odd",39312],["-0:A3",67],["-0:A4",13],["-1:A3",37],["-1:A4",13],["-2:A1",390],["-2:A4",13],["-3:A1",390],["-3:A4",13]],"6,1":[["+0:A1",7683],["+0:A2",2477],["+1:b4",693],["+1:A1",1980],["+1:A2",700],["+2:b4",693],["+2:A1",1980],["+2:A2",700],["+3:A2",353],["+3:A3",67],["+3:Aodd",14112],["+total odd",10080],["-0:A3",67],["-0:A4",13],["-1:A4",13],["-2:A4",13],["-3:A1",1815],["-3:A4",13]],"8,0":[["+0:A1",7683],["+0:A2",2477],["+0:Aodd",29232],["+1:A2",143],["+1:A3",52],["+2:A2",143],["+2:A3",52],["+3:b4",16821],["+3:A1",5751],["+3:A2",54],["+total odd",39312],["-0:A3",67],["-0:A4",13],["-1:A1",390],["-1:A4",13],["-2:A1",390],["-2:A4",13],["-3:A3",37],["-3:A4",13]],"8,1":[["+0:A1",7683],["+0:A2",2477],["+0:Aodd",29232],["+1:A2",143],["+1:A3",52],["+2:A2",143],["+2:A3",52],["+3:b4",16821],["+3:A1",5751],["+3:A2",54],["+total odd",39312],["-0:A3",67],["-0:A4",13],["-1:A1",390],["-1:A4",13],["-2:A1",390],["-2:A4",13],["-3:A3",37],["-3:A4",13]],"9,1":[["+0:Aodd",48],["+1:b4",15],["+1:A1",2],["+2:b4",15],["+2:A1",2],["+3:b4",15],["+3:A1",2],["+total odd",48],["-1:b12",49],["-1:A2",1],["-2:b12",49],["-2:A2",1],["-3:A2",1]]}''')
SIGN=lambda x,z:1-2*((x&z).bit_count()&1)
N=512
B_ORDINARY=[((0,239),(8,272)),((4,448),(12,64)),((4,448),(12,64)),((4,464),(12,48))]
WA={0:(-15,-11,-7,-3,1,5,9,13),4:(-7,-3,1,5,9),8:(-3,1,5),12:(1,)}
C=[(z,b,w) for z in range(4) for b,n in B_ORDINARY[z] for w in WA[b]]
K=len(C)
cases=0
for key,Y in CERT.items():
 A,flag=map(int,key.split(','))
 a=[(A>>i)&1 for i in range(4)]
 eta=[0,0,0,flag]
 for x in range(4):
  for y in range(x):
   if a[x] and a[y]:assert x^y==3 and flag==1
 M={}
 def row(name,coeff,b,signs=(1,-1)):
  for s in signs:
   M[('+' if s==1 else '-')+name]=({i:s*x for i,x in coeff.items()},s*b)
 for z in range(4):
  for b,n in B_ORDINARY[z]:
   row(f'{z}:b{b}',{i:1 for i,(zz,bb,w) in enumerate(C) if zz==z and bb==b},n)
  ah=sum(x*SIGN(i,z) for i,x in enumerate(a))
  eh=sum(x*SIGN(i,z) for i,x in enumerate(eta))
  for j,r in enumerate([ah,45+2*eh,133*ah,5985+524*eh],1):
   v={i:w**j for i,(zz,b,w) in enumerate(C) if zz==z}
   if j==3:
    v.update({K+i:-6*N*SIGN(i,z) for i in range(4)})
   if j==4:
    v.update({K+4+i:-24*N*SIGN(i,z) for i in range(4)})
   row(f'{z}:A{j}',v,N*r-(45**j if z==0 else 0))
  q={i:1 for i,(zz,b,w) in enumerate(C) if zz==z and w%8==1}
  row(f'{z}:Aodd',q,288,(1,))
  row(f'{z}:Aodd',q,224,(-1,))
 row('total odd',{i:(1 if z else -1) for i,(z,b,w) in enumerate(C) if w%8==1},512)
 co=[0]*(K+8);right=0
 for name,v in Y:
  assert type(v) is int and v>0
  p,s=M[name]
  right+=s*v
  for i,x in p.items():co[i]+=v*x
 assert min(co)>=0 and right<0, (key,min(co),right)
 cases+=1
 print('case',A,'eta3',flag,'rows',len(Y),'strict gap',-right)
expected=set()
for A in range(16):
 for f in range(2):
  a=[i for i in range(4) if A>>i&1]
  if all((x^y)==3 and f for i,x in enumerate(a) for y in a[:i]):
   expected.add(str(A)+','+str(f))
assert set(CERT)==expected and cases==12
print('Verified 12 physical cases with nonnegative integer rows and negative RHS.')
