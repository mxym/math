#!/usr/bin/env python3
"""Rank-38 eleven-Fano endpoint; exact replay. Zhang, Yongxian.
Usage: python -I verify.py [0|1|2|3|4|5|6]. Requires NumPy; array arithmetic is integer only.
All graph reductions after the pairing test operate on exact Python integer bitsets.
"""
from itertools import combinations, permutations, product
from collections import Counter
from math import prod,comb
TARGET=11
def oldships(spec):
 G=[[0 if i==j else 1 if (min(i,j),max(i,j)) in spec else 2 for j in range(4)]for i in range(4)]
 sets={()}
 for k in range(4):
  ps=[p for p in permutations(range(k+1))if all(G[i][j]==G[p[i]][p[j]]for i in range(k+1)for j in range(i))]
  pc=[[sum(((x>>i)&1)<<p[i]for i in range(k+1))for x in range(1<<(k+1))]for p in ps]
  fr=set()
  for T in sets:
   D=sorted(Counter(T).items())
   def rec(i,rem,B,c):
    if i==len(D):
     if c!=G[k][:k]or len(T)+rem>11:return
     Z=B+[1<<k]*rem
     if not any(x==(1<<(k+1))-1 for x in Z):return
     if any((x&y).bit_count()>3 for x,y in combinations(Z,2)):return
     fr.add(min(tuple(sorted(P[x]for x in Z))for P in pc) if k==3 else tuple(sorted(Z)));return
    m,n=D[i]
    for v in range(min(rem,n)+1):
     z=[a+v*(m>>j&1)for j,a in enumerate(c)]
     if all(z[j]<=G[k][j] for j in range(k)):
      rec(i+1,rem-v,B+[m]*(n-v)+[m|1<<k]*v,z)
   rec(0,4,[],[0]*k)
  sets=fr
 return sorted(sets)
SPECS=[[],[(0,1)],[(0,1),(0,2)],[(0,1),(2,3)],[(0,1),(0,2),(0,3)],[(0,1),(0,2),(1,2)],[(0,1),(1,2),(2,3)]]

import numpy as np
def embeddings(spec):
    # physical 3-root Gram is nonsingular; its determinant 2*m01*m02*m12 is a square in F7.
    H=np.array([[0 if i==j else 2 if (min(i,j),max(i,j)) in spec else 4 for j in range(4)]for i in range(4)],dtype=np.int16)
    G=H[:3,:3]; det=(2*int(G[0,1])*int(G[0,2])*int(G[1,2]))%7
    assert det in (1,2,4)
    # symmetric inverse by enumerating exact basis preimages
    I=np.eye(3,dtype=np.int16)
    allh=np.array(list(product(range(7),repeat=3)),dtype=np.int16)
    Inv=np.array([next(v for v in allh if np.all((G@v)%7==e))for e in I],dtype=np.int16);assert np.all((G@Inv)%7==I)
    m=H[3,:3];norm=int(m@Inv@m)%7
    hs=allh[(allh*allh).sum(axis=1)%7==(-norm)%7]
    reps=[v for v in hs if not np.any(v)][:1]+[v for v in hs if np.any(v)][:1]
    return H,Inv,allh,reps

def features(T,inv,k3,allh,P4):
 S=[sum(1<<j for j,g in enumerate(T)if g>>i&1)for i in range(4)]
 bad=[(1<<i)|(1<<j)for i,j in combinations(range(len(T)),2) if (T[i]&T[j]).bit_count()>=3]
 Q=[];lookup={}
 for pp in combinations(range(14),4):
  P=sum(1<<a for a in pp)
  if any(P&b==b for b in bad):continue
  l=[(s&P).bit_count()for s in S]
  if max(l)>2:continue
  m=tuple(2**a for a in l)
  if m not in lookup:
   mm=np.array(m[:3],dtype=np.int16)
   valid=(allh*allh).sum(axis=1)%7==(-int(mm@inv@mm))%7
   valid&=(allh@k3)%7==(m[3]-int(mm@inv@P4))%7
   lookup[m]=[tuple(a)for a in allh[valid]]
  for c in lookup[m]:Q.append((P,m[:3],c))
 N=len(Q);A=[]
 nm=np.array([m for p,m,h in Q],dtype='int16');hh=np.array([h for p,m,h in Q],dtype='int16');pp=np.array([p for p,m,h in Q],dtype='int16');lut=np.array([1<<i.bit_count()if i.bit_count()<=2 else 0 for i in range(1<<14)],dtype='int16')
 for lo in range(0,N,64):
  sl=slice(lo,min(N,lo+64));a=((nm[sl,:]@inv)@nm.T+hh[sl,:]@hh.T)%7
  mm=lut[pp[sl,None]&pp[None,:]];ar=np.packbits((a==mm)&(mm!=0),axis=1,bitorder='little')
  A.extend(int.from_bytes(row.tobytes(),'little')for row in ar)
 return S,Q,A
def matchings(T):
 n=len(T);z=14-n;D=list(range(n))
 distinct=[];gs=set()
 for p in permutations(range(4)):
  ch={x:sum(((x>>i)&1)<<p[i]for i in range(4))for x in T}
  if sorted(ch[x]for x in T)!=list(T):continue
  ind={v:[i for i,x in enumerate(T)if x==v]for v in set(T)}
  keys=sorted(ind)
  for ids in product(*(permutations(ind[ch[x]]) for x in keys)):
   a=[None]*n
   for x,ys in zip(keys,ids):
    for i,j in zip(ind[x],ys):a[i]=j
   gs.add(tuple(a))
 if not gs:gs={tuple(range(n))}
 def rec(rem,pr,un):
  if not rem:
   if len(un)>z or (z-len(un))%2:return
   key=tuple(sorted(pr))
   if key!=min(tuple(sorted(tuple(sorted((P[i],P[j])))for i,j in pr))for P in gs):return
   pp=pr+[(i,n+k)for k,i in enumerate(un)]+[(i,i+1)for i in range(n+len(un),14,2)]
   distinct.append(tuple(pp));return
  i,*r=rem
  rec(r,pr,un+[i])
  for j in r:
   if T[i]&T[j]:continue
   rec([v for v in r if v!=j],pr+[(i,j)],un)
 rec(D,[],[]);return distinct
def solve(T,inv,k3,allh,P4):
 import time
 t0=time.monotonic()
 S,Q,A=features(T,inv,k3,allh,P4);fixed=matchings(T);nodes=Counter();terms=Counter();tot=0;examples=[];vcounts=Counter()
 for igr,group in enumerate(fixed):
  def validfp(p):return all(not(p>>i&1 and p>>j&1)for i,j in group)
  y=T.index(15);fc=next(c for c in group if y in c);fmask=sum(1<<a for a in fc)
  D=[i for i,(p,m,s)in enumerate(Q)if validfp(p)]
  P0=sum(1<<i for i in D);groups=set(range(7))
  pm=[0]*len(Q);om=[0]*len(Q)
  def masks(p):
   chosen={g:0 if p>>i&1 else 1 for g,(i,j)in enumerate(group)if p>>i&1 or p>>j&1}
   pp=0;orr=0
   for q,(i,j)in enumerate(combinations(range(7),2)):
    if i in chosen and j in chosen:pp|=1<<(4*q+2*chosen[i]+chosen[j])
    if i not in chosen and j not in chosen:orr|=1<<(4*q)
   return pp,orr
  for i in D:pm[i],om[i]=masks(Q[i][0])
  pms=[masks(p)for p in S];ss=0;oo=0
  pairs=list(combinations(range(7),2));lut={a:j for j,a in enumerate(pairs)}
  oranged={}
  def orange(p):
   if p in oranged:return oranged[p]
   j,k,l=[i for i,(a,b)in enumerate(group)if not (p>>a&1 or p>>b&1)]
   l1,l2,l3=(4*lut[g]for g in [(j,k),(j,l),(k,l)])
   opts=tuple((1<<(l1+2*u+v))|(1<<(l2+2*(1-u)+w))|(1<<(l3+2*(1-v)+1-w)) for u,v,w in product(range(2),repeat=3))
   oranged[p]=opts;return opts
  initp=[*S]
  from functools import lru_cache
  @lru_cache(maxsize=30000)
  def orangecache(ss,chosen):
   ps=initp+list(chosen);depth=len(chosen)
   ops=[tuple(o for o in orange(p)if not(o&ss))for p in ps]
   if not all(ops):return False
   while True:
    union=0;forced=[]
    for v in ops:
     b=v[0]
     for x in v[1:]:b&=x
     if union&b:return False
     forced.append(b);union|=b
    future=[tuple(o for o in v if not(o&(union^b)))for v,b in zip(ops,forced)]
    if not all(future):return False
    if future==ops:break
    ops=future
   if depth<7:return True
   def confirm(opts,occ):
    if not opts:return True
    if not all(opts):return False
    j=min(range(len(opts)),key=lambda a:len(opts[a]));v=opts[j];rem=opts[:j]+opts[j+1:]
    return any(confirm([tuple(a for a in w if not(a&o))for w in rem],occ|o)for o in v)
   return confirm(ops,0)
  O1=sum(1<<(4*i)for i in range(21))
  def exceed(pp,oo):
   # one integer per nibble, n of unused actual orange+ used positive sites >4
   x=(pp&O1)+((pp>>1)&O1)+((pp>>2)&O1)+((pp>>3)&O1)+oo
   return (x+3*O1)&(O1<<3)
  for pp,oo1 in pms:ss|=pp;oo+=oo1
  if exceed(ss,oo):continue
  rowsP=[sum(1<<i for i in D if pm[i]>>j&1)for j in range(84)]
  rowsM=[sum(1<<i for i in D if om[i]>>(4*j)&1)for j in range(21)]
  def cut(m,p,ss,oo,tb,skip=0):
   # At a newly full pair of groups pre-delete every extension introducing a fresh label.
   score=(ss&O1)+((ss>>1)&O1)+((ss>>2)&O1)+((ss>>3)&O1)+oo
   s4=(score>>2)&O1; new=s4&~skip
   if new:
    while new:
     b=new&-new;new^=b;j=(b.bit_length()-1)//4;v=rowsM[j]
     for u in range(4):
      if not(ss>>(4*j+u)&1):v|=rowsP[4*j+u]
     m&=~v
   while tb:
    b=tb&-tb;tb^=b;m&=~rowsP[b.bit_length()-1]
   return m,s4
  xy=[0,0]
  for j,(a,b)in enumerate(combinations(range(7),2)):
   gi=group.index(fc)
   if gi not in (a,b):continue
   for u in range(4):
    z=(u//2 if gi==a else u%2);xy[z]|=1<<(4*j+u)
  def focuscut(mask,ss,fs):
   for L in xy:
    n=(ss&L).bit_count()
    if n>fs:return 0
    if n==fs:
     v=L&~ss
     while v:
      b=v&-v;v^=b;mask&=~rowsP[b.bit_length()-1]
   return mask
  def rec(mask,pick,ss,oo,tt,dd,s4,nb,need):
   # First choose all lines using the focal group, then all lines missing it.
   if not orangecache(ss,tuple(sorted(Q[i][0] for i in pick))):return
   if nb<=need:mask=focuscut(mask,ss,need+5)
   if nb<need and (mask&FOCUS).bit_count()<need-nb:return
   if (mask&~FOCUS).bit_count()<7-len(pick)-(need-nb):return
   nonlocal tot
   nodes[len(pick)]+=1
   if len(pick)==7:
    sz=[(g and sum(bool(g&p)for p in S+[Q[i][0]for i in pick])) for g in [sum(1<<a for a in gg)for gg in group]]
    if min((z for z in sz if z>=7),default=14)!=need+4:return
    if sum(Q[i][0]>>y&1 for i in pick)+4<(need+5)//2:return
    tot+=1
    if len(examples)<2:examples.append((group,[Q[i][0]for i in pick]))
    return
   if mask.bit_count()+len(pick)<7:return
   sMask=(mask&FOCUS) if nb<need else (mask&~FOCUS)
   left=sMask;order=[];cols=[];c=0
   while left:
    v=left;c+=1
    while v:
     b=v&-v;i=b.bit_length()-1;left^=b;v&=~(b|A[i]);order.append(i);cols.append(c)
   for ii in range(len(order)-1,-1,-1):
    if cols[ii]<(need-nb if nb<need else 7-len(pick)):return
    i=order[ii];fp=pm[i];o2=oo+om[i];s2=ss|fp
    if not(exceed(s2,o2)or fp&tt):
     child,vs4=cut(mask&A[i],fp,s2,o2,(dd&fp)&~tt,s4)
     rec(child,pick+[i],s2,o2,tt|(dd&fp),dd|(ss&fp),vs4,nb+int(nb<need),need)
    mask^=1<<i
  dd=0;tt=0;b=0
  for f,_ in pms:tt|=dd&f;dd|=b&f;b|=f
  P0,s4=cut(P0,0,ss,oo,tt)
  # A candidate must leave some physical negative triangle both on itself and each anchor.
  for i in D:
   if P0>>i&1 and not orangecache(ss|pm[i],(Q[i][0],)):P0^=1<<i
  FOCUS=sum(1<<i for i in D if Q[i][0]&fmask)
  # Group of true residual isometries fixing the four old roots.
  vecs=list(product(range(7),repeat=3));kc=tuple(int(x)for x in k3)
  def norm(a):return sum(x*x for x in a)%7
  def dp(a,b):return sum(x*y for x,y in zip(a,b))%7
  refl=[a for a in vecs if norm(a) and not dp(a,kc) and next(x for x in a if x)==1]
  un=set(vecs);reps={}
  while un:
   v=min(un);q=[v];orb={v}
   while q:
    w=q.pop()
    for a in refl:
     k=2*dp(a,w)*pow(norm(a),-1,7)%7
     u=tuple((x-k*z)%7 for x,z in zip(w,a))
     if u not in orb:q.append(u);orb.add(u)
   assert orb<=un;un-=orb
   for w in orb:reps[w]=v
  anchored=sum(1<<z for a,b in group if a<len(T)or b<len(T)for z in (a,b))
  orb={}
  for i in D:
   if not (FOCUS>>i&1)or not(P0>>i&1):continue
   p,m,h=Q[i];key=(p&anchored,(p&~anchored).bit_count(),reps[tuple(h)])
   orb[key]=orb.get(key,0)|(1<<i)
  for need in (3,4,5,6,7):
   if len(T)-1>need+5:continue
   mask=focuscut(P0,ss,need+5)
   for oo1 in sorted(orb.values(), key=lambda m:-m.bit_count()):
    omask=mask&oo1
    if omask:
     i=(omask&-omask).bit_length()-1;fp=pm[i];o2=oo+om[i];s2=ss|fp
     if not(exceed(s2,o2)or fp&tt):
      child,vs4=cut(mask&A[i],fp,s2,o2,(dd&fp)&~tt,s4)
      rec(child,[i],s2,o2,tt|(dd&fp),dd|(ss&fp),vs4,1,need)
    mask&=~oo1
  if igr%10==0:print('matching',T,igr,len(fixed),'total',tot,'nodes',sum(nodes.values()),'sec',round(time.monotonic()-t0,1),flush=True)
 print('type',T,'matchings',len(fixed),'nodes',nodes,'terminal',tot,'time',round(time.monotonic()-t0,2),flush=True)
 assert tot==0
 return len(fixed)
import sys
def main(case):
 spec=SPECS[case];H,inv,allh,reps=embeddings(spec);ran=[]
 for old_i,T in enumerate(oldships(spec)):
  for rep_i,k3 in enumerate(reps):
   print('BEGIN',spec,T,k3,flush=True)
   ran.append(solve(T,inv,k3,allh,H[3,:3]))
 assert ran==[[6,4],[40,40,15,15],[39,46],[35],[12,25],[17],[86,86]][case]
 print('CASE PASS',case,ran,flush=True)
if __name__=='__main__':
 for case in ([int(sys.argv[1])] if len(sys.argv)>1 else range(7)):main(case)
 print('PASS',flush=True)
