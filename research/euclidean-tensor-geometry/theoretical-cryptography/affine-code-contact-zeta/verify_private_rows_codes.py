#!/usr/bin/env python3
"""Syndrome-tree checks and exact combinatorial hardness controls."""
from collections import Counter
from itertools import combinations, product
from random import Random


class Field:
    def __init__(self, p, d=1):
        self.p, self.d, self.q = p,d,p**d
        self.powers = [p**i for i in range(d)]
        self.digs = [tuple((x//p**i)%p for i in range(d)) for x in range(self.q)]
        self.inv_lookup = {}
    def add(self, a, b):
        if self.d == 1:
            return (a+b)%self.p
        return sum(w*((u+v)%self.p) for w,u,v in zip(self.powers,self.digs[a],self.digs[b]))
    def neg(self, a):
        if self.d == 1:
            return -a%self.p
        return sum(w*((-u)%self.p) for w,u in zip(self.powers,self.digs[a]))
    def sub(self,a,b):
        return self.add(a,self.neg(b))
    def mul(self, a,b):
        if self.d == 1 or a < self.p and b < self.p:
            return a*b%self.p
        out = [0]*self.d
        for i,u in enumerate(self.digs[a]):
            for j,v in enumerate(self.digs[b]):
                k=i+j
                if k >= self.d:
                    out[k-self.d] += 2*u*v
                else:
                    out[k] += u*v
        return sum(w*(u%self.p) for w,u in zip(self.powers,out))
    def inv(self,a):
        assert a
        if a not in self.inv_lookup:
            power,b,out = self.q-2,a,1
            while power:
                if power&1:
                    out = self.mul(out,b)
                b = self.mul(b,b)
                power //= 2
            assert self.mul(a,out)==1
            self.inv_lookup[a]=out
        return self.inv_lookup[a]
    def vsum(self,a,b):
        return tuple(self.add(x,y) for x,y in zip(a,b))
    def scale(self,a,v):
        return tuple(self.mul(a,x) for x in v)
    def lin(self,a,vs,n):
        cur=(0,)*n
        for x,v in zip(a,vs):
            cur=self.vsum(cur,self.scale(x,v))
        return cur


def solve(F, cols, rhs):
    n,len_col = len(cols),len(rhs)
    rows=[list(c)+[z] for c,z in zip(zip(*cols),rhs)] if n else [[z] for z in rhs]
    ps=[];k=0
    for j in range(n):
        a=next((i for i in range(k,len_col) if rows[i][j]),None)
        if a is None:
            continue
        rows[k],rows[a]=rows[a],rows[k]
        rows[k]=list(F.scale(F.inv(rows[k][j]),rows[k]))
        for i in range(len_col):
            if i!=k and rows[i][j]:
                rows[i]=[F.sub(u,v) for u,v in zip(rows[i],F.scale(rows[i][j],rows[k]))]
        ps.append(j);k+=1
    if any(row[-1] for row in rows[k:]):
        return None
    particular=[0]*n
    for i,j in enumerate(ps):
        particular[j]=rows[i][-1]
    ker=[]
    for z in set(range(n))-set(ps):
        v=[0]*n
        v[z]=1
        for i,j in enumerate(ps):
            v[j]=F.neg(rows[i][z])
        ker.append(tuple(v))
    return tuple(particular),ker


def basis(F,vs,n):
    out=[]
    for v in vs:
        if solve(F,out,v) is None:
            out.append(v)
    return out


def tree_dp(F,cols,s,tree):
    m,ns=len(cols),len(s)
    state_count=pair_count=width=0
    def rec(node):
        nonlocal state_count,pair_count,width
        if isinstance(node,int):
            S=[node]
        else:
            a,da=rec(node[0])
            b,db=rec(node[1])
            S=a+b
        U=basis(F,[cols[i] for i in S],ns)
        V=basis(F,[cols[i] for i in range(m) if i not in S],ns)
        part,kernel=solve(F,U+V,s)
        W=basis(F,[F.lin(k[:len(U)],U,ns) for k in kernel],ns)
        u=F.lin(part[:len(U)],U,ns)
        states={F.vsum(u,F.lin(c,W,ns)):Counter() for c in product(range(F.q),repeat=len(W))}
        assert len(states)==F.q**len(W)
        width=max(width,len(W));state_count+=len(states)
        if isinstance(node,int):
            if any(cols[node]):
                for key,ct in states.items():
                    ct[1 if not any(key) else 0]=1
            else:
                states[(0,)*ns].update({1:1,0:F.q-1})
        else:
            for a,ha in da.items():
                for b,hb in db.items():
                    z=F.vsum(a,b)
                    pair_count+=1
                    if z in states:
                        for j,ca in ha.items():
                            for l,cb in hb.items():
                                states[z][j+l]+=ca*cb
        assert all(states.values())
        return S,states
    _,ans=rec(tree)
    assert list(ans.keys())==[s]
    return ans[s],width,state_count,pair_count


def balanced(xs):
    if len(xs)==1:
        return xs[0]
    h=len(xs)//2
    return balanced(xs[:h]),balanced(xs[h:])


def fixed_graphs():
    cases=assignments=0
    for q in (2,3,5):
        for n in range(1,5):
            el=list(combinations(range(n),2))
            r=len(el)
            for asc in range(1<<r):
                ed=[uv for j,uv in enumerate(el) if (asc>>j)&1]
                ca=Counter(); cb=Counter(); cc=Counter()
                for x in product(range(q),repeat=n):
                    dual=sum(u in (0,1) for u in x)
                    sa=dual+sum(int(x[u]==0)+int(x[v]==0)+int((x[u]+x[v])%q==1) for u,v in ed)
                    sb=(len(ed)+1)*dual+sum((x[u]+x[v])%q==1 for u,v in ed)
                    sc=sum(2*int(u==0) for u in x)+sum(int(x[u]==0)+int(x[v]==0)+int((x[u]+x[v])%q==0) for u,v in ed)
                    ca[sa]+=1;cb[sb]+=1;cc[sc]+=1
                K=n+2*len(ed); m=2*n+3*len(ed)
                independent=sum(all(not(x[u]and x[v]) for u,v in ed) for x in product(range(2),repeat=n))
                cut=max(sum(x[u]!=x[v] for u,v in ed) for x in product(range(2),repeat=n))
                assert max(ca)==K and ca[K]==independent
                assert max(cb)==(len(ed)+1)*n+cut
                B=q**(n+1)
                P_b=sum(v*B**(m-k) for k,v in ca.items())
                P_0=sum(v*B**(m-k) for k,v in cc.items())
                J=n+(n+1)*m+1
                # A direct scan with the extra residue checks the homogeneous formula.
                PH=0
                for z in range(q):
                    for x in product(range(q),repeat=n):
                        s=sum(int(u==0)+int(u==z) for u in x)
                        s+=sum(int(x[u]==0)+int(x[v]==0)+int((x[u]+x[v])%q==z) for u,v in ed)
                        PH+=q**((n+1)*(m-s)+(J if z else 0))
                assert PH==P_0+(q-1)*q**J*P_b
                read=(PH//q**J)//(q-1)
                assert read==P_b and (read//B**(m-K))%B==independent
                cases+=1;assignments+=q**n
    return cases,assignments


def packed_case(clauses,n):
    d=1
    while d<len(clauses):
        d*=2
    F=Field(5,d)
    N=n+2*len(clauses)
    vals=[[0]*d for _ in range(N)]; target=[0]*d
    for j,cl in enumerate(clauses):
        neg=0
        for i,sgn in cl:
            vals[i][j]+=sgn
            neg+=sgn<0
        vals[n+2*j][j]-=1
        vals[n+2*j+1][j]-=2
        target[j]=1-neg
    def enc(ds):
        return sum(w*(z%5) for w,z in zip(F.powers,ds))
    ws=list(map(enc,vals));T=enc(target)
    def ev(x):
        ans=0
        for w,u in zip(ws,x):
            ans=F.add(ans,F.mul(w,u))
        return ans
    solutions=sum(ev(x)==T for x in product(range(2),repeat=N))
    desired=sum(all(any((x[i]==1)==(sgn==1) for i,sgn in cl) for cl in clauses)
                for x in product(range(2),repeat=n))
    assert solutions==desired
    def e(i):
        return tuple(int(j==i) for j in range(N+1))
    cols=[]
    for i,w in enumerate(ws):
        cols.extend([F.vsum(e(i),F.scale(w,e(N))),F.scale(F.neg(1),e(i))])
    cols.append(F.scale(F.neg(1),e(N)))
    r=(1,)*N+(T,)
    tree=balanced([(2*i,2*i+1) for i in range(N)]+[2*N])
    if d<=2:
        ps,width,states,pairs=tree_dp(F,cols,r,tree)
        assert width==1 and max(ps)<=N+1 and ps[N+1]==desired
        assert sum(ps.values())==F.q**N
        if N <= 3:
            ref=Counter(sum(int(u==0)+int(u==1) for u in x)+int(ev(x)==T)
                        for x in product(range(F.q),repeat=N))
            assert ps==ref
    else:
        width,states,pairs=1,0,0
        assert F.inv(5) and F.mul(F.mul(5,5),F.mul(5,5))==2
    return (2**N,states,pairs,desired)


def random_trees():
    rng=Random(12091); panels=assignments=checks=0
    for p in (2,3,5):
        F=Field(p)
        for a in range(18):
            m=1+a%5; n=1+a%3
            hs=[tuple(rng.randrange(p) for _ in range(n)) for _ in range(m)]
            f=lambda c:F.lin(c,hs,n)
            s=f([rng.randrange(p) for _ in range(m)])
            target=Counter(sum(x==0 for x in c) for c in product(range(p),repeat=m) if f(c)==s)
            perm=list(range(m));rng.shuffle(perm)
            out,w,sc,pc=tree_dp(F,hs,s,balanced(perm))
            assert out==target
            panels+=1;assignments+=p**m;checks+=sc
    return panels,assignments,checks


def main():
    clauses=[((0,1),(1,1),(2,-1)),((0,-1),(1,1),(2,1)),
             ((0,-1),(0,-1),(0,-1)),((0,1),(0,1),(0,1))]
    cases=[((cl,),max(i for i,sgn in cl)+1) for cl in clauses]
    cases += [((clauses[i],clauses[j]),3 if min(i,j)<2 else 1)
              for i in range(4) for j in range(4)]
    cases += [((clauses[0],clauses[1],clauses[2]),3)]
    totals=[packed_case(c,n) for c,n in cases]
    print("Sparse graph gadgets / residue assignments:",*fixed_graphs())
    print("Arbitrary syndrome trees / candidate words / interface states:",*random_trees())
    print("Packed formulas / binary candidates / exact states / child pairs / top counts:",
          len(cases),*map(sum,zip(*totals)))


if __name__ == "__main__":
    main()
