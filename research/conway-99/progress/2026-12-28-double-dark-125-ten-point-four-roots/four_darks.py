import json,runpy,itertools
from collections import Counter
from pathlib import Path
def init(G0):
 global G,R,A,Z,ids,f,perm
 G=G0;R=G['row'];A=G['A'];Z=G['zz'];ids=G['ids'];f=[1]*8+[-1]*8;perm=tuple(itertools.permutations(range(3)))
def ty(b):
 p,q=b.index(0),b.index(1)
 return tuple((Z[t]+(3 if i==p else -(A[i]>>p&1))-(3 if i==q else -(A[i]>>q&1)))//2-f[i] for i,t in enumerate(b))
def half(b,t,a):
 y=ty(b);v=1 if t==7 else -1
 ed=sum(i<j and y[i]==v==y[j]for i in range(16)for j in ids(A[i]))
 old=[i for i,x in enumerate(b)if x==t];oldopp=[i for i,x in enumerate(b)if x==15-t];W=[i for i,k in enumerate(b)if k in (3,4,5,6)and R[k][t]]
 c=[m for m,k in G['model'](b)[2]if k==t]
 sq=sum(1<<i for i in oldopp)
 c=[m for m in c if sum(y[i]==v for i in ids(m))+ed<=a]
 pair=[(i,j,2-int(A[i]>>j&1)-(A[i]&A[j]).bit_count())for i,j in itertools.combinations(range(16),2)]
 out=[]
 for raw in itertools.combinations_with_replacement(sorted(c),3-len(old)):
  mm=[A[i]for i in old]+list(raw)
  if any(sum(m>>i&1 for m in mm)!=1 for i in W):continue
  if any((m1&m2&~sq).bit_count()>1 or(m1&m2).bit_count()>2 for m1,m2 in itertools.combinations(mm,2)):continue
  if ed+sum(sum(y[i]==v for i in ids(m))for m in raw)>a:continue
  if any(sum(bool((m>>i&1)and(m>>j&1))for m in raw)>v0 for i,j,v0 in pair):continue
  out.append(raw)
 return old,out
def dark(b,a,full=True):
 plus,P=half(b,7,a);minus,M=half(b,8,a);y=ty(b)
 if not full:return len(P),len(M)
 fP=P;fl=plus+[16+i for i in range(3-len(plus))];ml=minus+[19-len(plus)+i for i in range(3-len(minus))];N=22-len(plus)-len(minus)
 opts=[];ls=b+[7]*(3-len(plus))+[8]*(3-len(minus));oldy=list(y)+[1]*(3-len(plus))+[-1]*(3-len(minus))
 for pp in P:
  for mm in M:
   old=tuple(pp+mm)
   for per in perm:
    if any((i1<16 and i2<16 and (A[i1]>>i2&1)!=int(j!=per[i]))or(i1<16<=i2 and (old[i2-16]>>i1&1)!=int(j!=per[i]))or(i2<16<=i1 and (old[i1-16]>>i2&1)!=int(j!=per[i])) for i,i1 in enumerate(fl)for j,i2 in enumerate(ml)):continue
    h=list(A)+list(old)
    for ii,m in enumerate(old):
     for k in ids(m):h[k]|=1<<(16+ii)
    for i,u in enumerate(fl):
     for j,v in enumerate(ml):
      if j!=per[i]:h[u]|=1<<v;h[v]|=1<<u
    if any((h[i]&h[j]).bit_count()>2-(h[i]>>j&1)for i,j in itertools.combinations(range(N),2)):continue
    if any(any(n>R[t][k]for k,n in Counter(ls[j]for j in ids(h[i])).items())for i,t in enumerate(ls)if t!=9):continue
    opts.append((h,ls))
 return opts
