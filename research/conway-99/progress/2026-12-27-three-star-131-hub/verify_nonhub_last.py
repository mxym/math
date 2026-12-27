#!/usr/bin/env python3
"""Exclusion of the last two nonhub cases by exact signed reflections. Standard library only."""
from itertools import combinations, permutations, product
from collections import Counter
from functools import lru_cache
def inds(m):
 while m:
  l=m&-m;yield l.bit_length()-1;m-=l
def bm(ns):return sum(1<<i for i in ns)
def add(F,m):
 return tuple(v|(((m>>j)&1)<<len(F))for j,v in enumerate(F))+(m,)
def pair_rows(F):
 return [(i,j,2-(F[i]>>j&1)-(F[i]&F[j]).bit_count())for i,j in combinations(range(len(F)),2)]
def pop(x):
 while x:
  b=x&-x;yield b.bit_length()-1;x-=b
def allm(A):
 conflict=[0]*25
 for i,j in combinations(range(25),2):
  if (A[i]&A[j]).bit_count()==2-(A[i]>>j&1):
   conflict[i]|=1<<j;conflict[j]|=1<<i
 def visit(m,o,k):
  if k==0:
   if all((r&m).bit_count()+(m>>j&1)<=2 for j,r in enumerate(A)):yield m
   return
  while o:
   b=o&-o;o-=b
   yield from visit(m|b,o&~conflict[b.bit_length()-1],k-1)
 out=[]
 for p in range(128):
  if p.bit_count()>3:continue
  ban=0
  for s in pop(p):ban|=conflict[s]
  if ban&p:continue
  out.extend(visit(p,((1<<25)-128)&~ban,p.bit_count()+2))
 return sorted(out)

def lifted(A,D,t):
 X=list(t)
 full=list(A)+X
 for i in range(25):
  for j,m in enumerate(X):
   if m>>i&1: full[i]|=1<<(25+j)
 pair=list(combinations(range(28),2))
 rhs=[71]+[14-m.bit_count() for m in full]+[2-(full[i]>>j&1)-(full[i]&full[j]).bit_count() for i,j in pair]
 assert min(rhs)>=0
 ban=[0]*28
 for a,(i,j) in zip(rhs[29:],pair):
  if a==0:ban[i]|=1<<j;ban[j]|=1<<i
 stars=[(m&127)|(1<<(25+j)) for j,m in enumerate(X)]
 def cols():
  for d in D:
   if d in X:continue
   for s in range(8):
    m=d|(s<<25)
    if any((k&m).bit_count()>1 for k in stars):continue
    if any(ban[i]&m for i in pop(m)):continue
    if any((a&m).bit_count()+(m>>j&1)>2 for j,a in enumerate(full)):continue
    yield m
 return pair,rhs,cols()

CASES=[[7,[4205440,8410496,16877184,9306880,17964032,6592512,3760128,2055,4107,1037,534,177,306,65,66,36,68,24,40,72,80,96,33,10,20],[12812369,17178850,30425132]],[7,[4205440,8410496,16877184,9306880,17964032,6592512,3760128,2055,4107,1037,534,177,306,65,66,36,68,24,40,72,80,96,33,10,20],[13141073,17178850,30425132]],[11,[26496,4295040,8526464,21239040,9995776,19412992,3620864,1031,4107,2069,153,550,300,33,65,18,66,68,72,48,80,96,10,20,40],[5775564,12869682,21135969]],[11,[26496,4295040,8526464,21239040,9995776,19412992,3620864,1031,4107,2069,153,550,300,33,65,18,66,68,72,48,80,96,10,20,40],[5775564,12869682,25330017]]]

def mesh(A,t,F,D,mode):
 n=len(F);U=127|(7<<25);M=(1<<n)-1
 z=[2*(1 if k<7 else -1 if k<25 else 0)-3*((1<<k)&U!=0)-1+(r&U).bit_count()for k,r in enumerate(F)]
 piv=z.index(2) if 2 in z else -1
 useh=piv>=0
 h=z[:] if not useh else [w-3*(i==piv)+(F[piv]>>i&1)for i,w in enumerate(z)]
 if max(h)>1 or min(h)<-1:return None
 pm=bm(i for i,v in enumerate(h)if v==1);ng=bm(i for i,v in enumerate(h)if v==-1)
 nplus=11 if useh else 10;nminus=11 if useh else 21
 if nplus<pm.bit_count()or nminus<ng.bit_count():return None
 epos=sum((f&pm).bit_count()for i,f in enumerate(F)if pm>>i&1)//2
 eneg=sum((f&ng).bit_count()for i,f in enumerate(F)if ng>>i&1)//2
 if useh and max(epos,eneg)>2:return None
 if not useh and any((f&pm).bit_count()>1 for i,f in enumerate(F)if pm>>i&1):return None
 for i in inds(pm):
  if not useh:
   for j in inds(F[i]&pm):
    if F[i]&F[j] and not F[i]&F[j]&ng:return None
 mps=nplus-pm.bit_count();mns=nminus-ng.bit_count()
 def possible(v,dp,dn,free):
  # H zero-charge or Z one-charge.
  dif=4*v+(0 if useh else 2)+dp-dn
  # nNewMinus - nNewPlus = dif
  low=max(0,-dif);high=min(mps,mns-dif,(free-dif)//2)
  return low<=high
 if any(not possible(h[i],(f&pm).bit_count(),(f&ng).bit_count(),14-f.bit_count())for i,f in enumerate(F)):return None
 rows=pair_rows(F)
 if any(u<0 for i,j,u in rows):return None
 req=[99-n]+[14-f.bit_count()for f in F]+[u for i,j,u in rows]+[mps,mns]
 ii=[];jj=[];UB=[];O=[];colrows=[];nid=1+n;pp={(i,j):nid+k for k,(i,j,u)in enumerate(rows)}
 ban=[0]*n
 for i,j,u in rows:
  if u==0:ban[i]|=1<<j;ban[j]|=1<<i
 pe=npairs=0;up1=[];up2=[]
 pst=[F[i]&pm for i in range(n)]
 for d in D:
  wp=(d&127).bit_count()
  if wp>2:continue
  if any(ban[i]&d for i in inds(d)):continue
  for ext in range(1<<(n-25)):
   m=d|ext<<25
   if any(ban[i]&m for i in inds(m&~((1<<25)-1))):continue
   if any((f&m).bit_count()+(m>>i&1)>2 for i,f in enumerate(F)):continue
   # Negative caps for all three-star 341 arrow inverses
   if any(((r&127)|(1<<(25+j)))&m and (((r&127)|(1<<(25+j)))&m).bit_count()>1 for j,r in enumerate(t)):continue
   zz=(m&U).bit_count()-1
   if not -1<=zz<=1:continue
   hv=zz+((m>>piv&1) if useh else 0)
   if not -1<=hv<=1:continue
   a=tuple(inds(m));dp=(m&pm).bit_count();dn=(m&ng).bit_count()
   if not possible(hv,dp,dn,14-len(a)):continue
   if not useh:
    if hv==1 and (dp>1 or any(pst[k]for k in inds(m&pm))):continue
    if hv!=-1 and any((m&pst[k])for k in inds(m&pm)):continue
   if useh:
    if hv==1 and dp>2-epos or hv==-1 and dn>2-eneg:continue
    up1.append(dp if hv==1 else 0);up2.append(dn if hv==-1 else 0)
   k=len(O);O.append(m)
   l=[0]+[i+1 for i in a]+[pp[(i,j)]for i,j in combinations(a,2)]+([len(req)-2] if hv==1 else [len(req)-1] if hv==-1 else [])
   colrows.append(tuple(l))
 return O,colrows,req,([up1,up2],[2-epos,2-eneg])if useh else ([],[])

def initial(A,t):
 D=allm(A);P,r,cols=lifted(A,D,t);F=tuple(A);U=127|(7<<25)
 for v in t:F=add(F,v)
 V=[2*(1 if i<7 else -1 if i<25 else 0)-3*((U>>i)&1)-1+(f&U).bit_count()for i,f in enumerate(F)]
 assert min(V)==-1 and max((m&U).bit_count() for m in cols)==2
 return F,D,V
def refls(F,z,depth=3,cap=24):
 n=len(F);q=[(tuple(z),1,(0,)*n,0)];seen={tuple(z)};out=[]
 while q:
  v,sg,h,l=q.pop(0);P=bm(i for i,a in enumerate(v)if a==1);N=bm(i for i,a in enumerate(v)if a==-1)
  if min(v)<-1 or max(v)>1 or P.bit_count()>10 or N.bit_count()>21:return None
  edges=[]
  for i in inds(P):
   mi=F[i]&P
   if mi.bit_count()>1:return None
   for j in inds(mi):
    if i>=j:continue
    if F[i]&F[j] and not F[i]&F[j]&N:return None
    edges.append((i,j))
  out.append((P,N,sg,tuple((i,x)for i,x in enumerate(h)if x),edges))
  if l>=depth:continue
  for i,j in edges:
   w=tuple(3*((a==i)+(a==j))-(F[a]>>i&1)-(F[a]>>j&1)-v[a] for a in range(n))
   if w in seen or len(seen)>=cap:continue
   seen.add(w);c=[-x for x in h];c[i]+=1;c[j]+=1
   q.append((w,-sg,tuple(c),l+1))
 return out

def extra(F,P,depth=3):
 if P is None:return None
 O,C,r,orig=P;n=len(F);U=127|(7<<25)
 z=[2*(1 if k<7 else -1 if k<25 else 0)-3*int(bool((1<<k)&U))-1+(f&U).bit_count()for k,f in enumerate(F)]
 fields=refls(F,z,depth)
 if fields is None:return None
 from itertools import chain
 RR=[];UB=[];bb=[];keep=[True]*len(O);inc=[list(l)for l in C]
 for pf,mg,sg,w,ed in fields:
  v=[sg*((m&U).bit_count()-1)-sum(c*((m>>i)&1)for i,c in w)for m in O]
  remp=10-pf.bit_count();remn=21-mg.bit_count()
  rowsP=[((F[i]&pf).bit_count(),i)for i in inds(pf)]
  for i,f in enumerate(F):
   a0=1 if pf>>i&1 else (-1 if mg>>i&1 else 0)
   dif=4*a0+2+(f&pf).bit_count()-(f&mg).bit_count()
   if max(0,-dif)>min(remp,remn-dif,(14-f.bit_count()-dif)//2):return None
  off=len(r)+len(RR)
  for k,(a,m)in enumerate(zip(v,O)):
   if not keep[k]:continue
   dp=(m&pf).bit_count();dn=(m&mg).bit_count();dif=4*a+2+dp-dn
   if not -1<=a<=1 or max(0,-dif)>min(remp,remn-dif,(14-m.bit_count()-dif)//2):keep[k]=False;continue
   if a==1 and (dp>1 or any(m>>i&1 and (v1 or (F[i]&m&~mg))for v1,i in rowsP)):keep[k]=False;continue
   if a!=-1 and any((m>>i)&(m>>j)&1 for i,j in ed):keep[k]=False;continue
   if a==1:inc[k].append(off)
   if a==-1:inc[k].append(off+1)
  RR.extend([remp,remn])
  for ex,i in rowsP:
   UB.append([int(a==1)*(m>>i&1)for a,m in zip(v,O)]);bb.append(1-ex)
  UB.append([int(a==1)*(m&pf).bit_count()for a,m in zip(v,O)]);bb.append(remp)
 kk=[j for j in range(len(O))if keep[j]]
 return ([O[j]for j in kk],[inc[j]for j in kk],r+RR,([[w[j]for j in kk]for w in UB],bb))
def verifyall(tid,T,extensions):
 sig,A,t=CASES[tid];F,D,V=initial(A,t);assert V.count(2)==int(tid==2)
 H=Counter();seen=set()
 def walk(f,d,path,stage=0,prev=None):
  if d=='open':
   assert stage==0 and tuple(path) in extensions
   seen.add(tuple(path))
   return walk(f,extensions[tuple(path)],path,1)
  X=mesh(A,t,f,D,None)
  if d=='local':assert X is None;H['local']+=1;return
  assert X is not None
  if stage and prev is not None:
   O,C,r,(a,b)=X
   pp=set(prev);mask=(1<<(len(f)-1))-1
   ix=[i for i,m in enumerate(O)if m&mask in pp]
   X=([O[k]for k in ix],[C[k]for k in ix],r,([[w[k]for k in ix]for w in a],b))
  if stage:X=extra(f,X)
  if d=='reflection-local':assert X is None;H['reflect-local']+=1;return
  assert X is not None
  O,C,r,(a,b)=X
  if d=='empty':assert not O;H['empty']+=1;return
  if d[0]in('cert','rp'):
   y=dict(d[1]);assert len(y)==len(d[1]) and all(type(i)==int and 0<=i<len(r)+len(b) and type(v)==int for i,v in y.items())
   assert all(y.get(len(r)+i,0)>=0 for i in range(len(b)))
   target=sum(y.get(i,0)*v for i,v in enumerate(r+b))
   assert target<0
   low=min(sum(y.get(i,0)for i in ss)+sum(y.get(len(r)+i,0)*w[k]for i,w in enumerate(a))for k,ss in enumerate(C))
   assert low>=0
   H['leaves']+=1;H['reflected']+=stage;H['columns']+=len(O);H['worst']=min(H['worst'],target);return
  assert d[0]in('node','br')
  if d[0]=='node':
   i,j=inds(d[1]);assert i<7 and j<7 and 2-(f[i]>>j&1)-(f[i]&f[j]).bit_count()==1
   O2=[m for m in O if (m&127)==d[1]]
  else:
   i,j=d[1];assert 0<=i<j<len(f) and 2-(f[i]>>j&1)-(f[i]&f[j]).bit_count()>=1
   O2=[m for m in O if(m>>i)&(m>>j)&1]
  branches={int(k):v for k,v in d[2].items()};assert set(O2)==set(branches) and len(O2)==len(branches)
  H['nodes']+=1
  for m in O2:walk(add(f,m),branches[m],path+[m],stage,O if stage else None)
 walk(F,T,[])
 assert seen==set(extensions)
 return H

if __name__=='__main__':
 from json import loads
 from pathlib import Path
 import base64,zlib
 DATA=loads(zlib.decompress(base64.b64decode(Path(__file__).with_name('nonhub-prices.b64').read_text())))
 expected={1:(144,22,261653,-710),3:(188,16,324726,-706)}
 for tid in (1,3):
  tree,ext=DATA[str(tid)]
  h=verifyall(tid,tree,{tuple(p):v for p,v in ext})
  q=(h['leaves'],h['reflected'],h['columns'],h['worst'])
  assert q==expected[tid]
  print(tid,'original layout:',CASES[tid][0],dict(h),flush=True)
 print('PASS: all nonhub three-center cases excluded')
