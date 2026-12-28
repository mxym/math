"""Exact high/complete-blind projection. Python standard library only."""
import itertools as I
from collections import Counter
from pathlib import Path
ROWS=[53,77,83,106,154,166,169,212]
def mother():
    deck=[sum(1<<(8+j)for j in range(8)if r>>j&1)for r in ROWS]+[sum(1<<i for i,r in enumerate(ROWS)if r>>j&1)for j in range(8)]
    defs=[[p for p in I.combinations(range(off,off+8),2) if (deck[p[0]]&deck[p[1]]).bit_count()==1]for off in (0,8)]
    assert [len(v)for v in defs]==[8,8]
    assert all(sorted((deck[i]&deck[j]).bit_count()for j in range(i//8*8,i//8*8+8)if j!=i)==[1,1,2,2,2,2,2]for i in range(16))
    allow={}
    for a,b in I.product(*defs):
        ss=a+b;m=sum(1<<u for u in ss); d={u:(deck[u]&m).bit_count()for u in ss}
        if max(d.values())<=1:allow[a,b]=(ss,d)
    out=Counter();off=Counter()
    for perm in I.permutations(defs[1]):
        p=list(zip(defs[0],perm))
        if any(x not in allow for x in p):continue
        b=[allow[x]for x in p]
        pairs=Counter((u,v)for ss,_ in b for u in ss[:2] for v in ss[2:])
        if any(w>2-((deck[u]>>v)&1)for(u,v),w in pairs.items()):continue
        hv=[0]*16;jv=[0]*16
        for ss,d in b:
            for i,v in enumerate(ss):
                hv[v]+=1-d[v];jv[v]+=d[ss[i^1]]
        # The independently derived single-anchor pair quota bounds hv[v] by one.
        if max(hv)>1:continue
        assert sum(hv)+sum(jv)==32 and sum(hv)%2==0 and min(jv)>=0
        out[sum(hv)]+=1
        if sum(hv)==16:
            H=[sum(1<<x for x in b[j][0])for j in(0,1,2,3,4,5,7,6)]
            assert all((H[i]&H[j]).bit_count()==(2 if (i-j)%8 in(1,7)else 0)for i in range(8)for j in range(i))
            assert all(sum((deck[v]&h).bit_count()for v in range(16)if h>>v&1)==2 for h in H)
            P=[next(v for v in range(8)if H[i]&H[i-1]&1<<v)for i in range(8)]
            N=[next(v for v in range(8,16)if H[i]&H[i-1]&1<<v)for i in range(8)]
            ds={tuple(j for j in range(8)if deck[P[i]]>>N[(i+j)%8]&1)for i in range(8)}
            assert len(ds)==1
            off.update(ds)
    assert out=={0:52,2:184,4:336,6:344,8:486,10:248,12:136,14:32,16:2}
    print('PASS all 40320 high pairings, 1820 necessary boards:',sorted(out.items()))
    assert off == {(1,2,4,6):1,(2,3,5,7):1}

from itertools import combinations as C,combinations_with_replacement as R
from collections import Counter,defaultdict
import sys
B=[m for m in range(256)if not(m & (((m<<1)&255)|(m>>7))) and 2<=m.bit_count()<=4]
opts=[[m for m in B if m.bit_count()==k] for k in range(5)]
def orbit(row,edge):
 def im(x,s,d):return sum(1<<((s+d*i)%8)for i in range(8)if x>>i&1)
 return min((im(edge,s,d),tuple(sorted(im(m,s,d)for m in row))) for s in range(8)for d in(-1,1))
def gen():
 # one H--H edge can be cyclic distance 2,3,4, or none
 ans=set()
 for g in (0,5,9,17):
  for n4 in range(3):
   n2=n4+(1 if not g else -1)
   if n2<0:continue
   n3=11-n4-n2
   for four in C(opts[4],n4):
    trip=[m for m in opts[3]if all((m&b).bit_count()<=2 for b in four)]
    for three in C(trip,n3):
     Q=four+three;deg=[4+((g>>i)&1)-sum(m>>i&1 for m in Q)for i in range(8)]
     if min(deg)<0 or max(deg)>n2:continue
     P=list(C(range(8),2));pairs=[(1<<i)|(1<<j)for i,j in P]
     val=[2 - 2*int((i-j)%8 in(1,7)) - int(g==mask)-sum(m&mask==mask for m in Q)for (i,j),mask in zip(P,pairs)]
     if min(val)<0:continue
     two=[m for m in opts[2]if all(deg[i]for i in range(8)if m>>i&1) and val[pairs.index(m)]]
     for short in R(two,n2):
      if any(sum(m>>i&1 for m in short)!=v for i,v in enumerate(deg)):continue
      if any(val[pairs.index(m)]<short.count(m)for m in short):continue
      row=tuple(sorted(Q+short));ans.add(orbit(row,g))
 return sorted(ans)

def bg(Q):
 di=[x.bit_count()-2 for x in Q];n=len(Q);bs=[0]*n
 def rec(i):
  if i==n:
   for v in range(n):
    for w in range(v):
     if (Q[v]&Q[w]).bit_count()+(bs[v]&bs[w]).bit_count()>2-(bs[v]>>w&1):return
   yield tuple(bs);return
  L=[j for j in range(i+1,n)if di[j] and (Q[i]&Q[j]).bit_count()<2]
  if di[i]<0:return
  for J in C(L,di[i]):
   for j in J:bs[i]|=1<<j;bs[j]|=1<<i;di[j]-=1
   if all(sum(Q[j]>>h&1 for j in range(n)if bs[i]>>j&1)<=2-(Q[i]>>h&1)for h in range(8)):yield from rec(i+1)
   for j in J:bs[i]^=1<<j;bs[j]^=1<<i;di[j]+=1
 yield from rec(0)

if __name__=='__main__':
 mother();res=gen();assert Counter(e for e,q in res)=={0:40}
 assert sum(sum(1 for unused in bg(q))for e,q in res)==3521
 print('PASS: 2 saturated cores; all 1-edge high cases empty; 40 blind masks, 3521 labelled-distant edge layouts on these representatives')
