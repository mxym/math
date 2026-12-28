"""Finite bookkeeping replay; geometric lemmas and #312 are inputs."""
from itertools import product
def ceildiv(n,d): return -((-n)//d)
# Per physical, unordered pair; sign symmetry does not double the root count.
red=set()
for pos,neg in product(range(3),repeat=2):
    for opp in range(3):
        if pos+neg!=2+opp or max(pos,neg)<2: continue
        roots=int(pos==2)+int(neg==2)
        total=pos+neg+opp
        assert total<=4*roots-2*(opp==2)
        red.add((opp,roots,total))
assert red=={(0,1,2),(1,1,4),(2,2,6)}
blue=set()
for pos,neg in product(range(3),repeat=2):
    for os,ot in product(range(2),repeat=2):
        if pos+neg!=1+os+ot or max(pos,neg)<2: continue
        n=int(pos==2)+int(neg==2)
        assert n==1
        blue.add((os+ot,n,pos+neg+os+ot))
assert blue=={(1,1,3),(2,1,5)}
for j,rowsum,expected in [(1,3,2),(2,4,4)]:
    tabs=[a for a in product(range(-4,3),repeat=4)
          if a[0]+a[1]==a[2]+a[3]==a[0]+a[2]==a[1]+a[3]==rowsum]
    assert tabs and all(a.count(2)==expected and min(a)>0 for a in tabs)
    for a in tabs:
        assert all((j>0)!=(-cross>0) for cross in a)
# All ordered sign choices of two signed axes on the fixed labeled leaves.
sources=((1,-1),(-1,1))
choices=[(i,j,s,t) for i,j in ((0,1),(1,0)) for s,t in product((-1,1),repeat=2)
         if s==t and s*sources[i][0]==t*sources[j][1]==1]
assert len(choices)==2
# 4R-2B <= 4(V+T)-2H from R<=V+S+T and B>=2S+H.
# Weighted total 237*16D <= 99*5787 + 176(U+H)+237*(4(V+T)-2H).
assert 237*16==3792 and 99*5787==572913 and 2*(80+8)==176
assert 237*4==948 and 176-237*2==-298
assert 23*99==2277 and 5-2==3
assert 237*2689-572913==64380 and 237*4-176==772
assert 2689-2277==412
def feasible(u,v,h,t):
    # Two independent upper bounds on the same integer D. Never add them.
    lo=ceildiv(2689+4*u-v,16)
    cap=min((572913+176*u+948*(v+t)-298*h)//3792,
            (2277+5*u+4*(v+t)+3*h)//16)
    return lo if lo<=cap else None
for has_u,allows_t,target in ((False,True,48),(True,True,39),
                               (False,False,83),(True,False,70)):
    found=[]
    for v in range(target+1):
        # Both caps are monotone in T. Relax the constraint S+T<=V by T<=V.
        t=v if allows_t else 0
        # The combined weighted inequality is necessary, and H>=0.
        umax=(1185*v+948*t-64380)//772
        if umax<0:continue
        for u in (range(1,umax+1) if has_u else (0,)):
            for h in range(u+1):
                d=feasible(u,v,h,t)
                if d is not None:found.append((v,u,h,t,d))
    assert found and min(f[0] for f in found)==target
    print("PASS", "with-" if has_u else "no-", "228",
          "disjoint allowed" if allows_t else "T=0",
          "minimum V",target,"first relaxed (V,U,H,T,D)",min(found))

