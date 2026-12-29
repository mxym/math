from itertools import combinations, product
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def mask_edges(mask,options): return {tuple(sorted(e)) for i,e in enumerate(options) if mask>>i&1}
def hit(E,i,j):return int(tuple(sorted((i,j))) in E)
def nbrs(E,i,side):return sum(hit(E,i,j) for j in side)
def col(E,i):return [3 if j==i else -hit(E,i,j) for j in range(4)]
def summ(*xs):return [sum(g) for g in zip(*xs)]
def neg(x):return [-v for v in x]
def pairfee(r,adj):return 2*r+(50-14*adj)-2*28
assert all(pairfee(r,1)<22 for r in range(1,19))
assert all(pairfee(r,0)<26 for r in range(1,16))
assert [pairfee(i,0) for i in (16,17,18)]==[26,28,30]
assert 30+23-2*(7*2+4)==17
assert 30+23+2*(-7*2+4)==33
assert 36+23-2*3*7==17
assert 36+42-56==22 and 22+42-28==36
U=(0,1);A=(2,3);opts=list(product(U,A));cnt=[0]*5;rev=0
for m in range(16):
 E=mask_edges(m,opts);d=[2,2,-2,-2]
 B=summ(col(E,0),col(E,1),neg(d)); C=summ(col(E,2),col(E,3),d)
 good=all(-1<=x<=1 for x in B+C)
 assert good==(all(nbrs(E,i,A)>0 for i in U) and all(nbrs(E,j,U)>0 for j in A))
 if not good:continue
 cnt[len(E)]+=1
 if len(E)==2:assert B==[1]*4
 if len(E)==4:assert B==[1,1,0,0]
 if len(E)!=3:continue
 (u,a),=set(opts)-E
 v=1-u;b=5-a
 f=summ(d,neg(col(E,u)),col(E,a))
 assert (f[u],f[v],f[a],f[b])==(-1,1,1,-1)
 assert hit(E,v,a) and hit(E,u,b)
 assert {(i,j) for i in (v,a) for j in (u,b) if hit(E,i,j)}=={(v,b)}
 assert summ(f,col(E,u),neg(col(E,a)))==d
 rev+=1
assert (cnt,rev)==([0,0,2,4,1],4)
# Independently generate every labelled oriented 022 pair-of-edges with one cross.
rev2=0
for pe in combinations(range(4),2):
 ne=tuple(i for i in range(4) if i not in pe)
 for v,b in product(pe,ne):
  E={tuple(sorted(pe)),tuple(sorted(ne)),tuple(sorted((v,b)))}
  a,=set(pe)-{v};u,=set(ne)-{b}
  f=[1 if i in pe else -1 for i in range(4)]
  d=summ(f,col(E,u),neg(col(E,a)))
  assert d[u]==d[v]==2 and d[a]==d[b]==-2
  assert not hit(E,u,v) and not hit(E,a,b)
  assert sum(hit(E,i,j) for i in (u,v) for j in (a,b))==3
  assert not hit(E,u,a) and summ(d,neg(col(E,u)),col(E,a))==f
  rev2+=1
assert rev2==24
E={(0,1),(2,3)}
assert len([u for u in combinations(range(4),2) if u not in E])==4
# Internal negative edges form a matching: a F1 edge uses exactly one
# missed site. Project every possible matching to its two missed sites.
M={0,1}; cap=0
for k in range(3):
 for es in combinations(combinations(range(6),2),k):
  if len(set(x for e in es for x in e))!=2*k:continue
  n=sum(len(set(e)&M)==1 for e in es)
  assert n<=2 and ((0,1) not in es or n==0)
  cap=max(cap,n)
assert cap==2
print('PASS: 16 cross masks -> 2 matchings / 4 paths / 1 square; 24 oriented inverse patterns; debit 2; short switches 26/28/30.')
