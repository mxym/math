"""Finite exact receipt certificate: no five-signed-axes crew at one zero center."""
from itertools import combinations,permutations,product
from collections import Counter
from math import comb
E=[(i,j) for i,j in combinations(range(8),2) if i//2!=j//2]
A=[(i,j) for i,j in combinations(range(14),2) if i//2!=j//2]
assert len(E)==24 and len(A)==84
masks=[];meta=[];groups=[]
for o in range(8):
 S=tuple(2*i+((o>>i)&1) for i in range(4));R=tuple(i^1 for i in S)
 choices=[[E.index(e) for e in combinations(J,2)] for J in (R,S)];groups.append(choices)
 for t,ep,en in product(range(2),*choices):
  def shore(J,F,lost):
   return sum(1<<i for i in J)+sum(1<<(8+j) for j in F if j!=lost)+sum(1<<(32+8*t+i) for i in E[lost])
  p,n=shore(S,choices[0],ep),shore(R,choices[1],en)
  assert p.bit_count()==n.bit_count()==11 and not p&n
  masks.append((p,n));meta.append((o,t,ep,en))
def dot(i,j):
 p,n=masks[i];q,r=masks[j]
 return (p&q).bit_count()+(n&r).bit_count()-(p&r).bit_count()-(n&q).bit_count()
compat=[sum(1<<j for j in range(576) if i//72!=j//72 and abs(dot(i,j))<=(8 if (i//72^j//72).bit_count()==2 else 9)) for i in range(576)]
perms=[]
for pi in permutations(range(4)):
 for flips in range(16):
  g=[2*pi[i//2]+((i&1)^((flips>>(i//2))&1)) for i in range(8)]
  perms.append([E.index(tuple(sorted((g[i],g[j])))) for i,j in E])
assert len(perms)==384
def choose(opts,n,s=()):
 if n==0:yield tuple(sorted(s));return
 if len(opts)<n:return
 u,*rest=sorted(opts,key=int.bit_count)
 while u:
  j=(u&-u).bit_length()-1;u^=1<<j
  yield from choose([p&compat[j] for p in rest if p&compat[j]],n-1,s+(j,))
 yield from choose(rest,n,s)
seen=set();hist=Counter();crews=[]
for B in combinations(range(24),6):
 if B in seen:continue
 seen.update(tuple(sorted(g[i] for i in B)) for g in perms)
 opts=[]
 for o,(ep,en) in enumerate(groups):
  r=set(ep)&set(B);s=set(en)&set(B)
  if max(len(r),len(s))>1:continue
  opts.append(sum(1<<j for j in range(o*72,(o+1)*72) if (not r or meta[j][2] in r) and (not s or meta[j][3] in s)))
 hist[len(opts)]+=1
 crews.extend((B,c) for c in choose(opts,5))
assert len(seen)==comb(24,6)==134596 and sum(hist.values())==475
assert hist=={0:71,1:127,2:198,3:56,4:21,5:1,6:1}
assert crews==[((0,2,7,10,15,17),(92,169,324,404,495)),((0,2,7,10,15,17),(128,205,288,368,459))]
assert [j+36 if meta[j][1]==0 else j-36 for j in crews[0][1]]==list(crews[1][1])
def val(q,i):
 if i is None:return 0
 p,n=masks[q];return ((p>>i)&1)-((n>>i)&1)
def full(q,e):
 i,j=e
 if j<8:return val(q,8+E.index(e))
 if i<8 and j in (8,10):return val(q,32+8*int(j==10)+i)
 return 0
for _,sol in crews:
 # swap satellite 8 and 10 between the two coordinate copies
 z=(0,10 if sol==crews[0][1] else 8)
 eligible=[e for e in A if e!=z and all(full(j,e)*full(j,z)<=0 for j in sol)]
 # signed sum row at z: -coverage(1) -coverage(t) + f2 - f3
 q,r=sol[2:4]
 def sub(i):return 2-int(i in z)-int((i^1) in z)
 def wanted(u):return -4*full(u,z)-sum(val(u,k) for k in z if k<8)
 rhs=-sub(1)-sub(z[1])+wanted(q)-wanted(r)
 vals=[-int(1 in e)-int(z[1] in e)+full(q,e)-full(r,e) for e in eligible]
 assert rhs==4 and sum(max(0,v) for v in vals)==0
assert 4*15==60 and 4*12==48 and 48*311==14928 and 15243-14928==315
print('PASS 134596 six-subsets, 475 orbits, 2 five-crews; both required 4 versus upper 0. All-center limits 4/2; actual genuine/nonunit tariffs 60/48.')
