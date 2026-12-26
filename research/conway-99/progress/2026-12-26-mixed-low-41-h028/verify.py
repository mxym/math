"""Exact replay; standard library only."""
from itertools import permutations,combinations
from collections import Counter,defaultdict
R=(53,77,83,106,154,166,169,212)
def bits(a):return sum(1<<i for i in a)
def inds(s):return [i for i in range(8)if s>>i&1]
def two(s):return [bits(k) for k in combinations(inds(s),2)]
def transpose(rows):return tuple(bits(i for i,u in enumerate(rows)if u>>j&1)for j in range(8))
RT=transpose(R)
def action(t,z):return bits(t[i]for i in inds(z))
def aut():
 return [p for p in permutations(range(8))if {action(p,s)for s in RT}==set(RT)]
def sheets():
 B=sorted(k for k in two(255)if sum(s&k==k for s in RT)==1)
 C=sorted(k for k in two(255)if sum(s&k==k for s in R)==1);assert len(B)==len(C)==8
 for perm in permutations(C):
  hh=list(zip(B,perm))
  if any((R[i]&s).bit_count()==2 for t,s in hh for i in inds(t)):continue
  if any((RT[j]&t).bit_count()==2 for t,s in hh for j in inds(s)):continue
  if any(sum(bool((t>>i)&(s>>j)&1)for t,s in hh)>2-(R[i]>>j&1)for i in range(8)for j in range(8)):continue
  yield hh
def rooted(R):
 for x,T in enumerate(R):
  centers=bits(i for i,s in enumerate(R)if i!=x and (s&T).bit_count()==2)
  rem,=set(two(T))-{s&T for i,s in enumerate(R)if centers>>i&1}
  assert centers.bit_count()==5
  for a in two(centers):
   for b in two(centers^a):
    if a<b:yield x,a,b,rem
def run():
 # Normalizing one f shore loses nothing: transpose is row/column isomorphic.
 assert any({action(p,s)for s in R}==set(RT)for p in permutations(range(8)))
 g=aut();assert len(g)==8
 def canon(x,a,b):return min((p[x],min(action(p,a),action(p,b)),max(action(p,a),action(p,b)))for p in g)
 roots=list(rooted(R));charts=set(canon(x,a,b)for x,a,b,_ in roots);assert len(charts)==15
 # Even forgetting all matching sheets, at most two roots for fixed f/028 pair:
 simple=Counter(sum(i not in P and all((R[i]&R[j]).bit_count()==2 for j in P)for i in range(8))for P in combinations(range(8),4))
 assert simple=={0:38,1:24,2:8}
 n=0;kept=set();bycap=Counter();doubles=0;rootmatrix=Counter()
 for H in sheets():
  n+=1;rows=[(R,H),(RT,[(b,a)for a,b in H])];sides=[]
  for s,(rs,m)in enumerate(rows):
   tab=defaultdict(list);seenroots=set()
   for x,a,b,e in (roots if s==0 else rooted(rs)):
    q,=[p for p,t in m if t==e]
    if q&((1<<x)|a|b):continue
    # q neighbors contain exactly one unused two-parent f-site; the other is a one-parent site.
    assert sum((rs[x]&rs[i]).bit_count()==2 for i in inds(q))==1
    if s==0:kept.add(canon(x,a,b))
    tab[a,b].append((x,e,q));seenroots.add(x)
   sides.append(len(seenroots))
   if s==0:
    bycap[max(map(len,tab.values()),default=0)]+=1
    for ll in tab.values():
     if len(ll)>1:
      (x,e,q),(y,d,v)=ll;assert (rs[x]&rs[y]).bit_count()==1 and e!=d and q!=v and q&v==0
      assert (rs[x]&d).bit_count()==(rs[y]&e).bit_count()==1
      doubles+=1
  assert sides[0]==sides[1];rootmatrix[sides[0]]+=1
 assert n==1820 and len(kept)==6 and bycap=={0:52,1:1360,2:408} and doubles==1344
 print('PASS: support orbits 15 -> 6, sheets',n,'four-point root histogram',sorted(simple.items()),'sheet max per signed partition',sorted(bycap.items()),'two-root occurrences',doubles,'root counts per shore',sorted(rootmatrix.items()))
if __name__=='__main__':run()
