"""Run python3 verify.py with NumPy and SciPy; no solver is used."""
import itertools,json,sys
from collections import Counter
def canon(paths): return tuple(sorted(min(tuple(p),tuple(reversed(p))) for p in paths))
def typelist():
 paths=[p for r in (1,2,3,4) for p in itertools.product(range(3),repeat=r)
        if p<=p[::-1] and all(x!=y for x,y in zip(p,p[1:]))
        and all(not (b==0 and a==c or b!=0 and a==c==0) for a,b,c in zip(p,p[1:],p[2:]))]
 def gen(i,left,four,P):
  if not sum(left):
   z=canon(P); mirror=canon([[(3-v if v else 0) for v in Q] for Q in P])
   if z<=mirror and len(P)>=4:yield z
   return
  for j in range(i,len(paths)):
   p=paths[j];r=[left[t]-p.count(t) for t in range(3)]
   if min(r)>=0 and not(four and len(p)==4):yield from gen(j,r,four or len(p)==4,P+[p])
 return sorted(gen(0,[2,4,4],False,[]),key=lambda t:(10-len(t),t))
def matrix(P):
 E=[[0]*16 for _ in range(16)];G=[set()for _ in range(12)];C=set();L=set();R=set(); groups=[C,L,R];n=[1]*12+[8,8,17,54];g=10-len(P);k=2
 def edge(i,j):G[i].add(j);G[j].add(i);E[i][j]=E[j][i]=1
 for path in P:
  for j,c in enumerate(path):
   groups[c].add(k)
   if c!=2:edge(0,k)
   if c!=1:edge(1,k)
   if j:edge(k-1,k)
   k+=1
 cl=sum(len(G[v]&L)for v in C);cr=sum(len(G[v]&R)for v in C)
 E[0][12]=E[1][13]=8
 for i in range(2,12):
  E[i][12]=2-E[i][0]-len(G[i]&(C|L));E[i][13]=2-E[i][1]-len(G[i]&(C|R))
  E[i][14]=6+len(G[i]-{0,1})-2*len(G[i]&{0,1})
  E[i][15]=14-sum(E[i][:15])
 for i in range(12):
  for j in range(12,16):E[j][i]=E[i][j]
 E[12][12]=2*(1+cl);E[13][13]=2*(1+cr);E[12][13]=E[13][12]=6+g
 E[12][14]=E[14][12]=14-cl-g;E[13][14]=E[14][13]=14-cr-g;E[14][14]=2*(g+1)
 for i in range(12,16):E[i][15]=E[15][i]=14*n[i]-sum(E[i][:15])
 assert E==list(map(list,zip(*E))) and all(sum(E[i])==14*n[i] for i in range(16))
 return E,G,(C,L,R),n
import numpy as np
from scipy.sparse import csr_matrix
from itertools import combinations
def join(T,detail=False):
 E,G,(C,L,R),orig=matrix(T);K=set(range(2,12));n=[1]*12+[8,8,22,6,43]
 X=[]
 for i in range(17):
  if i<12:
   S=G[i];v=[[int(j in S)for j in range(12)]+E[i][12:14]];m=[(S,E[i][14],v[0])]
  else:
   m=[]
   for mask in range(1024):
    S={j for j in K if (mask>>(j-2))&1}
    if i<14:S.add(i-12)
    if any(int(b in G[a])+len(G[a]&G[b])>=2 for a,b in combinations(S,2)):continue
    if any((j in S)+len(G[j]&S)>2 for j in range(12)):continue
    if any(E[j][12+(i-12 if i in (12,13)else 2 if i in (14,15) else 3)]==0 for j in S):continue
    a=2-(0 in S)-len(S&(C|L));b=2-(1 in S)-len(S&(C|R))
    F0=(6 if i==16 else 2+int(0 in S)+int(1 in S))-len(S&C)-a-b
    if min(a,b,F0)<0 or (i in (14,15) and (F0>2 or F0!=len(S)-2)):continue
    m.append((S,F0,[int(j in S)for j in range(12)]+[a,b]))
  for S,F0,d0 in m:
   et=int(0 in S)+int(1 in S)
   neg=i in C or i in (12,13,15)
   for h in ([0]if i<2 or i==14 else range(4)):
    # pointwise fixed class, w = b+1-h+eta except roots and M
    w= -1 if i<2 else 0 if i==14 else 1+h*0-int(neg)-h+et
    if w not in (-1,0,1):continue
    if w==1 and not ((i in C and h==1) or (i in (12,13) and h==0) or (i==16 and not h)):continue
    if i>=2 and h==3 and i not in K:continue
    if i==14:dm,dc=4,F0
    else:dm,dc=2*h,F0-h
    do=14-sum(d0)-dm-dc
    d=d0+[dm,dc,do]
    if min(d)<0 or any(x>n[j]-(i==j)for j,x in enumerate(d)):continue
    X.append((i,d,w,h))
 I=np.array([i for i,d,w,h in X]);V=np.array([d for i,d,w,h in X],dtype=np.int16);W=np.array([w for i,d,w,h in X]);H=np.array([h for i,d,w,h in X]);A=[];B=[];tag=[]
 def add(k,v,b):tag.append(k);A.append(v);B.append(b)
 for i in range(len(n)):
  mi=(I==i);add(('n',i),mi,n[i])
  for j in range(i+1,len(n)):add(('edge',i,j),mi*V[:,j]-(I==j)*V[:,i],0)
  for j in range(i,len(n)):add(('A2',i,j),V[:,i]*(V[:,j]-(i==j))+mi*V[:,j],2*n[i]*(n[j]-(i==j)))
  add(('w',i),W*(V[:,i]+4*mi),-6*n[i])
  add(('h',i),H*(V[:,i]+5*mi),(22-4*(i==14))*n[i])
 add(('Hw',),W*H,-66);add(('w+',),W>0,1);add(('w-',),W<0,34);add(('h2',),H*(H-1)//2,44)
 return csr_matrix(np.array(A,dtype=np.int16)),np.array(B),tag,X
if __name__=='__main__':
 import base64,zlib,pathlib
 rays=json.loads(zlib.decompress(base64.b64decode(pathlib.Path(__file__).with_name('rays.b64').read_text())))
 T=typelist();assert len(T)==151
 live=[0,1,2,3,4,5,6,7,8,9,12,13,14,16,19,20,21,22,23,24,48]
 assert sorted(set(range(151))-set(map(int,rays)))==live
 count=Counter();gap=[];cols=0
 for k,vec in rays.items():
  i=int(k);A,b,t,X=join(T[i]);q=np.zeros(len(b),dtype=np.int64)
  assert len({j for j,v in vec})==len(vec) and all(type(j)==type(v)==int and 0<=j<len(q) and abs(v)<100000 for j,v in vec)
  for j,a in vec:q[j]=a
  # At most 344 rows of magnitude <10^5 and coefficient <2*99^2: all accumulations fit signed 64 bits.
  assert max(q@A)<=0 and q@b>0
  gap.append(int(q@b));cols+=A.shape[1];count[10-len(T[i])]+=1
 print('151 enumerated, 130 exact exclusions, 21 unexcluded:',live)
 print('excluded by K edges:',[count[g]for g in range(7)],'minimum margin:',min(gap),'columns:',cols)
 assert [count[g]for g in range(7)]==[0,0,0,6,32,50,42]
