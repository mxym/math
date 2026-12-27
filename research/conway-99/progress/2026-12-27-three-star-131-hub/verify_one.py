#!/usr/bin/env python3
"""Independent exact 31-station inverse check. No external dependencies."""
from itertools import combinations, permutations, product
from collections import Counter
from functools import lru_cache
def inds(m):
 while m:
  l=m&-m;yield l.bit_length()-1;m-=l
def bm(ns):return sum(1<<i for i in ns)
Cases=[[5,[4205440,8410496,16877184,17695488,5381120,10786816,3760128,2055,4107,1037,534,177,306,65,66,36,68,24,40,72,80,96,17,34,12],[5537994,8560980,29885537]],[8,[58240,4263296,8783488,21500672,9452544,19027968,4030464,2055,4107,1037,534,178,312,17,33,65,66,36,68,72,80,96,10,20,40],[4368460,13648482,25362769]],[8,[58240,4263296,8783488,21500672,9452544,19027968,4030464,2055,4107,1037,534,178,312,17,33,65,66,36,68,72,80,96,10,20,40],[5382754,12634188,25362769]],[10,[58240,4263296,8783488,25694976,17841152,6445056,4030464,2055,4107,1037,534,178,312,17,33,65,66,36,68,72,80,96,34,12,24],[4858196,10511434,30408929]],[10,[58240,4263296,8783488,25694976,17841152,6445056,4030464,2055,4107,1037,534,178,312,17,33,65,66,36,68,72,80,96,34,12,24],[4858196,16958538,30408929]],[10,[58240,4263296,8783488,25694976,17841152,6445056,4030464,2055,4107,1037,534,178,312,17,33,65,66,36,68,72,80,96,34,12,24],[10511434,16990548,30408929]]]
def add(F,m):
 return tuple(v|(((m>>j)&1)<<len(F))for j,v in enumerate(F))+(m,)
def pair_rows(F):
 return [(i,j,2-(F[i]>>j&1)-(F[i]&F[j]).bit_count())for i,j in combinations(range(len(F)),2)]
def fine(A,xs):
 F=tuple(A)
 for x in xs:F=add(F,x)
 p=6; posit=127; neg=((1<<25)-1)^127
 vals=[2*(1 if j<7 else -1 if j<25 else 0)-3*(j<7 or j>=25)-1+(f&127).bit_count()+(f>>25).bit_count()for j,f in enumerate(F)]
 s7=[i for i,v in enumerate(vals) if v>0];minus=[i for i,v in enumerate(vals)if v<0]
 assert len(s7)==7 and set(s7)&set(range(7))=={p} and max(vals)==1 and min(vals)==-1
 ng=bm(minus); C=A[p]; loose=C&~(xs[0]|xs[1]|xs[2]);aa=list(inds(loose));assert len(aa)==3
 half=[next(i for i in s7 if i!=p and x&y&(1<<i))for x,y in combinations(xs,2)]
 spokes=[next(i for i in s7 if i not in half+[p] and (x>>i&1)) for x in xs]
 pairs=[bm((a,b)) for a,b in combinations(range(7),2)if (F[a]&F[b]).bit_count()==1]
 assert len(pairs)==3
 rows=pair_rows(F);zero=[(1<<i)|(1<<j)for i,j,u in rows if u==0]
 assert min(u for _,_,u in rows)>=0
 ds=[]
 for w in pairs:
  bank=set()
  for a,b in combinations(aa,2):
   legs=(1<<a)|(1<<b)
   for c,d in combinations(inds(neg&~C),2):
    m=w|legs|(1<<c)|(1<<d)
    if any(m&zz==zz for zz in zero):continue
    if any((f&m).bit_count()+(m>>k&1)>2 for k,f in enumerate(F)):continue
    if any((w&x).bit_count()>1 for x in xs):continue
    bank.add(m)
  ds.append(sorted(bank))
 tabs=set();tried=0
 for x,y,z in product(*ds):
  t=(x,y,z)
  if len({m&loose for m in t})!=3:continue
  # Up to one edge may join the three new positives.
  for edge in [(),(0,1),(0,2),(1,2)]:
   ff=F
   for i,m in enumerate(t):ff=add(ff,m|((1<<(28+edge[0])) if edge and i==edge[1] else 0))
   if any(u<0 for _,_,u in pair_rows(ff)):continue
   L=[28+next(i for i,m in enumerate(t) if (m>>a)&(m>>b)&1)for a,b in combinations(aa,2)]
   sites=[p]+L+half+spokes;pm=bm(sites)
   good=True
   for i,f in enumerate(ff):
    pos=(pm>>i)&1; minus_i=(ng>>i)&1;dp=(f&pm).bit_count();dn=(f&ng).bit_count()
    need=dp+4*(pos-minus_i)+2-dn
    if (pos and dp>1)or not 0<=need<=14-f.bit_count():good=False;break
   if not good:continue
   E=[];no=[];one=[]
   for i,j in combinations(range(10),2):
    a,b=sites[i],sites[j];e=(1<<i)|(1<<j);common=ff[a]&ff[b];adj=(ff[a]>>b)&1
    if adj:
     if common and not(common&ng):good=False;break
     E.append(e)
    u=2-adj-(common&~ng).bit_count()
    if u==0:no.append(e)
    elif u==1:one.append(e)
   if not good:continue
   B=[bm(j for j,k in enumerate(sites)if ff[i]>>k&1)for i in minus]
   assert min(x.bit_count()for x in B)>=2
   if any(sum((m>>i)&1 for m in B)>6+any(e>>i&1 for e in E) for i in range(10)):continue
   tried+=1;tabs.add(tuple(tuple(sorted(s))for s in (E,B,no,one)))
 return tabs,tried
def deck(p,L,H,S):return tuple(sorted([bm((p,a,b))for a,b in combinations(L,2)]+[bm((p,a,b,z))for(a,b),z in zip(combinations(H,2),S)]))
root=deck(0,[1,2,3],[4,5,6],[7,8,9]);ten=range(10)
@lru_cache(None)
def maps(a):return tuple(bm(a[i]for i in inds(m))for m in range(1024))
def tr(c,f):return tuple(tuple(sorted(f[z]for z in row))for row in c)
def frame(p,d):
 L=sorted(set(q for m in d if m.bit_count()==3 for q in inds(m))-{p})
 B=[m for m in d if m.bit_count()==4]
 H=[q for q in ten if q!=p and sum(m>>q&1 for m in B)==2]
 W=[next(q for q in inds(next(m for m in B if (m>>a)&(m>>b)&1))if q not in(p,a,b))for a,b in combinations(H,2)]
 return tuple((p,)+tuple(L+H+W))
def autos():
 out=[]
 for L in permutations([1,2,3]):
  for H in permutations([4,5,6]):
   S=[next(q for q in inds(next(m for m in root if m.bit_count()==4 and (m>>a)&(m>>b)&1))if q not in (0,a,b))for a,b in combinations(H,2)]
   out.append(maps((0,)+L+H+tuple(S)))
 return out
def merge(B,D):
 # Identical blocks with two members are allowed to repeat. Use maximum multiplicities:
 # this is a necessary lower bound on the true union, not an assertion of equality.
 s=list(B);ct=Counter(B)
 for x in D:
  if ct[x]>0:ct[x]-=1
  else:s.append(x)
 return tuple(s)
@lru_cache(None)
def pairs(m):return tuple(bm(e)for e in combinations(inds(m),2))
def ok(E,B,no=(),one=(),strict=True):
 if len(B)>21:return False
 if any(a!=b and (a&b).bit_count()>2 for a,b in combinations(B,2)):return False
 if any(a==b and a.bit_count()>2 for a,b in combinations(B,2)):return False
 freq=Counter(i for m in B for i in inds(m));p=Counter(e for m in B for e in pairs(m))
 if any(c>2 for c in p.values()):return False
 if not strict:return max(freq.values(),default=0)<=7
 return not(any(p[e] for e in no) or any(p[e]>1 for e in tuple(one)+tuple(E)) or any(freq[i]>6+any(e>>i&1 for e in E)for i in ten))
def meet(D,p):return tuple(m for m in D if m>>p&1)
def cores(Au):
 out=set();n=0
 for k in range(1,10):
  others=set(ten)-{k}
  for L in combinations(sorted(others),3):
   others2=others-set(L)
   for H in combinations(sorted(others2),3):
    for S in permutations(sorted(others2-set(H))):
     D=deck(k,L,H,S)
     if meet(D,0)!=meet(root,k) or not ok((),merge(root,D),strict=False):continue
     n+=1;out.add(min((f[1<<k].bit_length()-1,tuple(sorted(f[m]for m in D)))for f in Au))
 assert (n,len(out))==(591,38)
 return sorted(out)
def candidates(p,d,k,h,lib):
 f=frame(p,d);to=maps(f);inv=maps(tuple(f.index(i)for i in ten));j=f.index(k);other=tuple(sorted(inv[m]for m in h));rhs=set(other)
 l1=bm(set(i for a in other if a.bit_count()==3 for i in inds(a))-{j});base=merge(root,other);out=[]
 for E,B,z,o in lib:
  if any(e&(1<<j) or not e&l1 or not e&14 for e in E):continue
  if any(m>>j&1 and m not in rhs for m in B):continue
  if ok(E,merge(B,base),z,o):out.append(tr((E,B,z,o),to))
 return out
def main():
 tab=set();counts=[]
 for sig,A,t in Cases:
  a,c=fine(A,t);tab.update(a);counts.append((c,len(a)))
 print('passed 31-station diagrams and records per labeled template:',counts,flush=True)
 assert sorted(counts)==sorted([(54,54),(35,35),(56,47),(402,361),(112,111),(78,78)])
 Au=autos();lib={tr(d,f)for d in tab for f in Au};assert len(lib)==12600
 print('root-labelled records:',len(lib),flush=True)
 # Same root itself is retained: independent check of the block and cap predicates.
 assert sum(ok(e,b,z,o)for e,b,z,o in lib)==len(lib)
 stats=[];surv=0;cores2=cores(Au)
 for k,d in cores2:
  a=candidates(0,root,k,d,lib);b=candidates(k,d,0,root,lib)
  match=set(x[0]for x in a)&set(x[0]for x in b)
  if not match:continue
  a=[x for x in a if x[0] in match];b=[x for x in b if x[0] in match]
  stats.append((len(a),len(b),len(match)))
  lut={}
  for x in b:lut.setdefault(x[0],[]).append(x)
  for e,bl,z,o in a:
   for _,br,zz,oo in lut[e]:
    if ok(e,merge(bl,br),z+zz,o+oo):surv+=1
 print('two-root cores / orbits, common-positive-graph sizes, survivors:',591,len(cores2),sorted(stats),surv)
 assert sorted(stats)==[(26,26,9),(144,144,26),(696,696,76)] and surv==0
 print('PASS: whole 131 inverse multiplicity one')
if __name__=='__main__':main()
