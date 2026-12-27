"""Exact compatibility of two 016 cores with a common one-edge diagram."""
from itertools import combinations, permutations, product
from collections import Counter
from functools import lru_cache
from math import comb
R=(53,77,83,106,154,166,169,212)
N=tuple(r<<8 for r in R)+tuple(sum(((r>>j)&1)<<i for i,r in enumerate(R)) for j in range(8))
V=range(16);F=(1<<16)-1
def bit(s,i):return s>>i&1
def ed(i,j):return bit(N[i],j)
def bm(xs):return sum(1<<v for v in xs)
def members(s):return [v for v in V if bit(s,v)]
def sz(i,j): return sum((N[i]&N[v]).bit_count()-1 for v in range(8) if v!=i and ed(j,v))
sh=[]
for p,b in permutations(range(8),2):
 for q,y in permutations(range(8,16),2):
  if (N[p]&N[b]).bit_count()!=(1) or (N[q]&N[y]).bit_count()!=1:continue
  if ed(p,q) and not(ed(p,y) or ed(b,q) or ed(b,y)):sh.append((p,q,b,y))
assert len(sh)==16
# All shore-preserving symmetries of the positive deficiency 8-cycle that lift.
cy=(0,3,7,6,2,5,1,4);gg=[]
for off,sg in product(range(8),(-1,1)):
 pi={cy[k]:cy[(off+sg*k)%8] for k in range(8)}
 for j in range(8,16):
  m=bm(pi[k] for k in members(N[j]))
  if m not in N[8:]:break
  pi[j]=N.index(m,8)
 else:
  assert len(set(pi.values()))==16
  assert all(ed(i,j)==ed(pi[i],pi[j]) for i,j in combinations(V,2))
  gg.append(pi)
reps=sorted(set(min(tuple(t[v] for v in s)for t in gg) for s in sh))
assert len(reps)==2 and sorted(sz(p,q)for p,q,b,y in reps)==[2,3]
# Full mask of neighbors of one neutral outside station in an 016.
ext=[]
for h in range(3):
 for pos,neg in product(combinations(range(8),h),combinations(range(8,16),h)):
  vs=pos+neg; w=bm(vs)
  if any((N[i]&N[j]).bit_count()>=2-ed(i,j)for i,j in combinations(vs,2)):continue
  if all((N[i]&w).bit_count()<=2-bit(w,i)for i in V):ext.append(w)
def solve(x,y,one=False):
 cores=(x,y); S=tuple(bm(v)for v in cores); prs=tuple(tuple(members(F^s))for s in S)
 tags=[(b,i)for b in (0,1)for i in prs[b]]
 ds=[]
 for b,i in tags:
  need=bm(v for a,v in zip(cores[b],cores[1-b])if ed(i,a))
  ds.append([w for w in ext if w&S[1-b]==need and
    all((N[i]&N[a]).bit_count()+(w&N[v]&(F^S[1-b])).bit_count()<=2-ed(i,a)
      for a,v in zip(cores[b],cores[1-b]))])
 @lru_cache(None)
 def ok(k,l,w,t):
  b,i=tags[k]; c,j=tags[l]
  if b==c:
   return not(ed(i,j) and w.bit_count()==4 and t.bit_count()==4) and ((N[i]&N[j]).bit_count()+(w&t&(F^S[1-b])).bit_count()<=2-ed(i,j))
  return bit(w,j)==bit(t,i) and (w&N[j]).bit_count()+(t&N[i]&(F^S[b])).bit_count()<=2-bit(w,j)
 def rec(d):
  while True:
   changed=False
   for k in range(len(tags)):
    z=[w for w in d[k] if all(k==l or any(ok(k,l,w,t) for t in d[l])for l in range(len(tags)))]
    if not z:return 0
    if len(z)!=len(d[k]):changed=True;d[k]=z
   if not changed:break
  opts=[(len(z),k)for k,z in enumerate(d)if len(z)>1]
  if not opts:return 1
  _,k=min(opts);out=0
  for w in d[k]:
   dd=d[:];dd[k]=[w];out+=rec(dd)
   if one and out:break
  return out
 return rec(ds)
import sys
full='--full' in sys.argv
for i,x in enumerate(reps):
 for y in reps[i:]:
  tt=tuple(sorted([sz(*x[:2]),sz(*y[:2])]))
  z=solve(x,y,one=not full)
  if tt==(2,2):assert z==(3600 if full else 1)
  else:assert z==0
  print("core types",tt,":",z, "(complete)" if full or not z else "(local witness only)",flush=True)
# A 2-square edge has a unique blind deficiency partner on either shore.
for p in range(8):
 for q in range(8,16):
  if ed(p,q) and sz(p,q)==2:
   assert all(sum(not ed(v,j) and (N[i]&N[v]).bit_count()==1 for v in ss if v!=i)==1
       for i,j,ss in [(p,q,range(8)),(q,p,range(8,16))])
# Recheck the edge-profile hull using the already established limb inventory.
upper=(0,1,2,3,4,5,6,7,7,6,5,4,4,3,3,2,1,1,1,0,0)
rr=[(r,x) for r,m in enumerate(upper)for x in range(m+1)
       if 8*r<=144+2*(x//2) and r!=18]
assert max(r for r,x in rr)==17 and max(2*r+3*x for r,x in rr)==37
assert (693*37)//(2*32+3*16)==228
print("PASS: 112D<=25641, D<=228.")
