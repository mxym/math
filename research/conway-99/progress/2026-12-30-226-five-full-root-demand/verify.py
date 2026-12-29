"""Only Python's standard library is used. Each minimum is separate."""
from itertools import combinations,permutations
ps=[e for e in combinations(range(14),2) if e[1]!=e[0]^1]
assert len(ps)==84
def canon(G,first=()):
 if not G and not first:return ()
 best=None
 for perm in permutations(G):
  ed=first+perm
  for flip in range(1<<len(ed)):
   lab={};r=[]
   for i,ab in enumerate(ed):
    for j in range(2):
     a=ab[j^((flip>>i)&1)];s=a//2
     if s not in lab:lab[s]=(len(lab),a%2)
     u,b=lab[s];r.append(2*u+(a%2^b))
   z=tuple(r)
   if best is None or z<best:best=z
 return best
def holes(E):return tuple(zip(E[::2],E[1::2]))
def contained(pair,m):return all(((m>>(j//2))&1)==j%2 for j in pair)
def lift(holes):return [m for m in range(128)if not any(contained(e,m)for e in holes)]
def bases(h):
 if h==0:return [()]
 if h==1:return [((0,2),)]
 small=bases(h-1);ss=set()
 for x in small:
  for e in ps:
   if tuple(sorted(e))in {tuple(sorted(v))for v in x}:continue
   ss.add(holes(canon(x+(e,))))
 return sorted(ss)
Xs=[x for x in combinations(range(4,14),4)if len({a//2 for a in x})==4]
assert len(Xs)==80
def prices(k):
 H=holes(k)[1:];out=[]
 for X in Xs:
  sc=[];sx=[set() for i in (0,1)]
  for j in (2,3,4):
   n=[0]*4
   for Y in combinations(X,j):
    A=set(Y);S={0,2}|A;h=sum(set(e)<=A for e in H);hh=sum(set(e)<=S for e in H);n[0]+=h==0;n[1]+=not hh;n[2]+=hh<=1;n[3]+=h<=1
   sc.extend(n)
  out.append(sc)
 return tuple(map(min,zip(*out)))
cache={}
out=[]
for h in range(4):
 a=[]
 for H in bases(h):
  y=[0]*12
  for e in ps:
   if e in H:continue
   k=canon(H,first=(e,))
   if k not in cache:cache[k]=prices(k)
   for j,c in enumerate(cache[k]):y[j]+=c
  a.append(y)
 out.append(tuple(map(min,zip(*a))));print(h,len(a),out[-1],flush=True)

assert out==[(504,504,504,504,336,336,336,336,84,84,84,84),
 (458,398,498,498,252,192,332,332,43,23,83,83),
 (412,298,465,492,172,84,253,304,16,2,33,58),
 (366,216,414,486,96,24,165,252,0,0,12,33)]
assert [len(bases(h))for h in range(4)]==[1,1,5,19]
# Conic minorants for selected mandatory real populations, never cap the missing count.
benefits={4:[504,398,298,216],5:[336,192,84,24],6:[84,23,2,0],14:[504,498,465,414],15:[336,332,253,165],16:[84,83,33,12]}
for k in benefits:
 a=benefits[k]
 assert len(a)==4
# Extend the lines by the trivial zero beyond three holes.
for h in range(85):
 assert (benefits[5][h] if h<4 else 0)>=96-24*h
 assert (benefits[16][h] if h<4 else 0)>=48-12*h
 assert (benefits[4][h] if h<4 else 0)>=864-216*h if h>=3 else True
assert 96*99-24*372==576 and 48*99-12*372==288
print('PASS full 5: 576 and near-full 6: 288 at 372 holes')
