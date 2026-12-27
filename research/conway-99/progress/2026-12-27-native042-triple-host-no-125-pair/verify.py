#!/usr/bin/env python3
"""All three native 042 triangle hosts; intended command: python3 verify.py.
Graph is fixed SRG(99,14,1,2). No external packages or data."""
from itertools import permutations,combinations,product
from collections import Counter
from functools import lru_cache
G=range(6); V=range(3); E=(0,2,4); O=(1,3,5); perms=tuple(permutations(V))
def mat(perm):
    B=[0]*18
    def edge(i,j): B[i]|=1<<j;B[j]|=1<<i
    for g in G:
        for i in V:
            for j in range(i):edge(3*g+i,3*g+j)
            edge(3*g+i,3*((g+1)%6)+(i if g<5 else perm[i]))
    return B
def rootings(mu):
    valid=[p for p in product(V,repeat=6)if all(p[i]!=p[i+1]for i in range(5))and mu[p[-1]]!=p[0]]
    inv=tuple(mu.index(z)for z in V);canon={}
    for p in valid:
        keys=[]
        for o,step,lab0 in product(E,[-1,1],perms):
            lab=lab0;v=[]
            for k in G:
                i=(o+step*k)%6;v.append(lab[p[i]])
                if step==1 and i==5:lab=tuple(lab[inv[z]]for z in V)
                if step==-1 and i==0:lab=tuple(lab[mu[z]]for z in V)
            keys.append((tuple(v),tuple(lab[lab0.index(z)]for z in V)))
        canon.setdefault(min(keys),p)
    return valid,set(canon.values())
def capboard(A,planes):
    B=A[:]+[0]*9
    def mate(i,g):
        v=[3*g+j for j in V if A[i]>> (3*g+j)&1];assert len(v)==1
        return v[0]
    for t,((g,h),per) in enumerate(zip(combinations(E,2),planes)):
        for j in V:
            u=3*g+j;v=3*h+per[j];co=(u,v,mate(v,(g+3)%6),mate(u,(h+3)%6))
            assert len(set(co))==4
            for i in co:
                k=18+3*t+j;B[i]|=1<<k;B[k]|=1<<i
    return B
@lru_cache(None)
def slice4(aa,bb):
    return tuple(frozenset(s)for s in combinations(range(9),4)if tuple(sum(k//3==i for k in s)for i in V)==aa and tuple(sum(k%3==i for k in s)for i in V)==bb)
@lru_cache(None)
def words(c1,c2,c3):
    out=[]
    for p in slice4(c1[:3],c2[:3]):
        for q in slice4(c1[3:6],c2[3:6]):
            v=tuple(c3[j]-(j in p)-(j in q)for j in range(9))
            if not all(k in (0,1)for k in v):continue
            r=frozenset(j for j in range(9)if v[j])
            if r not in slice4(c1[6:],c2[6:]):continue
            out.append(tuple(9*i+j for i,row in enumerate((p,q,r))for j in sorted(row)))
    return tuple(out)
def shore(B,groups):
    margins=[tuple(2-(B[3*i+k]&B[3*j+t]).bit_count()for k,t in product(V,repeat=2))for i,j in combinations(groups,2)]
    return ()if any(min(m)<0 for m in margins)else words(*margins)
def available(W,B,p,groups,opposite):
    roots=sum(1<<(3*g+p[g])for g in opposite)
    dem=tuple(tuple(3*(j!=p[g])-(B[3*g+j]&roots).bit_count()for j in V)for g in groups)
    if min(min(d)for d in dem)<0:return ()
    return pick(W,tuple(p[g]for g in groups),dem)
@lru_cache(None)
def pick(W,piv,dem):
    out=[]
    for w in W:
        cand=tuple(k for k in w if all(k//b%3!=piv[t]for t,b in enumerate((9,3,1))))
        marks=[]
        for s in combinations(cand,4):
            if all(tuple(sum(k//b%3==v for k in s)for v in V)==dem[t]for t,b in enumerate((9,3,1))):marks.append(s)
        if marks:out.append((w,tuple(marks)))
    return tuple(out)
def cut(B,p):
    # A nonmatched pair across neighboring groups already has its two common prism
    # corners; same-shore distinct groups share only a possible listed cap.
    roots=tuple(3*g+p[g]for g in G)
    return [z for z in combinations(G,3)
            if all(j-i!=3 and not ((B[roots[i]]&B[roots[j]])>>18)
                   for i,j in combinations(z,2))]
def main():
    for m in range(4):
        assert 18-5*m+2*(18+4*m)+(39-3*m)==93
        assert 47-2*(6-m)==35+2*m
    cc=Counter();miss0=Counter();root_counts=Counter();ext_counts=Counter();pinned=Counter();hst=Counter();graphs=0;nphys=0
    for mu in [(0,1,2),(1,0,2),(1,2,0)]:
        A=mat(mu);allp,can=rootings(mu);root_counts[mu]=len(can)
        for planes in product(perms,repeat=3):
            B=capboard(A,planes);WL=shore(B,O);WR=shore(B,E);tab=Counter()
            for p in allp:
                L=available(WL,B,p,O,E);R=available(WR,B,p,E,O)
                if L and R:assert cut(B,p) # unquotiented: every surviving actual set of pivots
                if p in can:
                    cs=cut(B,p)
                    if not cs:miss0[bool(WL and WR),bool(L and R)]+=1
                    if L and R:cc[len(cs)]+=len(L)*len(R);assert cs
                    ext_counts[bool(WL and WR),bool(L and R)]+=1
                    for (_,ls),(_,rs) in product(L,R):pinned[len(ls),len(rs)]+=1
                for (l,ls),(r,rs) in product(L,R):
                    assert len(ls)==len(rs)==1
                    tab[l,r]+=1
            if tab:graphs+=1;nphys+=len(tab);hst.update(tab.values())
    assert tuple(root_counts.values())==(5,10,5)
    assert sum(ext_counts.values())==4320 and sum(n for (both,_),n in ext_counts.items()if both)==2080 and ext_counts[True,True]==135
    assert pinned=={(1,1):447} and sum(cc.values())==447
    assert miss0=={(False,False):15,(True,False):5} and cc=={2:6,3:132,4:49,5:100,6:118,8:42}
    assert 3*4*2+4*(2+2)==40>26+6*2==38
    print('PASS 40>38, hence n_h=0 for k=3')
    print('0-cut preliminary full frames:',dict(miss0),'certified disjoint cuts by surviving paired shores:',dict(sorted(cc.items())))
    assert graphs==206 and nphys==1509 and hst=={1:522,2:546,3:288,4:129,5:6,6:18}
    print('PASS 3 gluings; rooted 4320 -> 2080 -> 135; paired decorated shores 447, all four-sets pinned')
    print('PASS 206 hosts, 1509 paired words, root count 1..6:',dict(sorted(hst.items())))
if __name__=='__main__':main()
