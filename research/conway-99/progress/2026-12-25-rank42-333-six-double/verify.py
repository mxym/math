"""Exact cover-orbit generation & exact named-neighbour Farkas replay, standard library only."""
from itertools import permutations,combinations,combinations_with_replacement,product
from functools import cache
from pathlib import Path
import json
R=Path(__file__).parent
J=(3,4,5,6,9,10,11,12,13,16,17,18,19,20)
pairs=list(combinations(range(6),2)); pairidx={p:i for i,p in enumerate(pairs)}
P6=list(permutations(range(6)))
def act(p):return tuple(pairidx[tuple(sorted((p[i],p[j])))]for i,j in pairs)
P15=[act(p)for p in P6]
def orbit_tables():
    circle=[x for x in product(range(7),repeat=2)if sum(v*v for v in x)%7==5]
    dot=lambda a,b:sum(x*y for x,y in zip(circle[a],circle[b]))%7
    D=[[dot(i,j) for j in range(8)]for i in range(8)]
    O=[p for p in permutations(range(8))if all(D[i][j]==D[p[i]][p[j]]for i,j in combinations(range(8),2))]
    C=[s for s in combinations_with_replacement(range(8),6)if all(sum(circle[i][d]for i in s)%7==0 for d in (0,1)) and s==min(tuple(sorted(p[i]for i in s)) for p in O)]
    assert len(O)==16 and len(C)==6
    result=[]
    for s in C:
        lev=[tuple(v for v in J if (v-4-3*D[s[i]][s[j]])%7==0)for i,j in pairs]
        group=[p for p in P15 if all(lev[i]==lev[j]for i,j in enumerate(p))]
        def fill(i,rem,row):
            if i==5:
                if rem[-1]:return
                if row==min(tuple(row[j]for j in p)for p in group):result.append(row)
                return
            for a in product(*[lev[pairidx[i,j]]for j in range(i+1,6)]):
                if sum(a)!=rem[i]:continue
                r=list(rem)
                for j,w in enumerate(a,i+1):r[j]-=w
                valid=True
                for j in range(i+1,6):
                    ks=[lev[pairidx[tuple(sorted((j,k)))]]for k in range(i+1,6)if k!=j]
                    if not(sum(min(e)for e in ks)<=r[j]<=sum(max(e)for e in ks)):valid=False;break
                if valid:fill(i+1,r,row+a)
        fill(0,[33]*6,())
    assert len(result)==len(set(result))==39
    return set(result)
@cache
def bounded_parts(t,cap):
    if len(cap)==1:return [(t,)]if 0<=t<=cap[0]else []
    return [(x,*u)for x in range(1+min(t,cap[0]))for u in bounded_parts(t-x,cap[1:])]
def neigh(u,cap,i=0):
    if i==5:
        if u[5]==0:yield ()
        return
    cs=tuple(min(u[j],cap[pairidx[i,j]])for j in range(i+1,6))
    for a in bounded_parts(u[i],cs):
        v=list(u)
        for j,x in enumerate(a,i+1):v[j]-=x
        if v[-1]>sum(v[i+1:-1]):continue # no loops; every remaining last-label incidence needs another
        for b in neigh(v,cap,i+1):yield a+b

def validate(row,cert):
    G=[s for s in P15 if all(row[i]==row[j]for i,j in enumerate(s))]
    rep=sorted({min(s[i]for s in G)for i in range(15)})
    RR=[('p',[(i,i)for i in range(15) if min(s[i]for s in G)==r])for r in rep]
    os={tuple(sorted({(s[i],s[j])for s in G}))for i,j in permutations(range(15),2)}
    RR += [('s',o)for o in sorted(os)if o<tuple(sorted((b,a)for a,b in o))]
    os={tuple(sorted({tuple(sorted((s[i],s[j])))for s in G}))for i,j in combinations_with_replacement(range(15),2)}
    RR += [('q',o)for o in sorted(os)]
    z=cert['v'];assert len(RR)==len(z)
    rhs=sum(c*sum(row[i]if f=='p'else 0 if f=='s'else 12*(i==j)*row[i]+2*row[i]*row[j]for i,j in o)for (f,o),c in zip(RR,z))
    assert rhs==cert['rhs']<0
    ncols=0; mn=None
    for w in rep:
        z0=0;lin=[0]*15;q=[[0]*15 for _ in range(15)]
        for (f,o),c in zip(RR,z):
            for i,j in o:
                if f=='p':z0+=c*(i==w)
                elif f=='s':lin[j]+=c*(i==w);lin[i]-=c*(j==w)
                else:q[i][j]+=c;lin[j]+=c*(i==w)
        ll=[(i,c)for i,c in enumerate(lin)if c];qq=[(i,j,c)for i,v in enumerate(q)for j,c in enumerate(v)if c]
        for h in neigh([2 if i in pairs[w] else 6 for i in range(6)],[v-(j==w)for j,v in enumerate(row)]):
            f=z0+sum(c*h[i]for i,c in ll)+sum(c*h[i]*h[j]for i,j,c in qq)
            assert f>=0,(row,w,h,f)
            mn=f if mn is None else min(mn,f);ncols+=1
    assert ncols==cert['ncols']
    return ncols,rhs,mn
if __name__=='__main__':
    rows=orbit_tables();ds=json.loads((R/'duals.json').read_text())
    left={
        (5,4,11,3,10,11,11,3,3,3,11,4,4,4,12),
        (5,4,11,3,10,18,4,3,3,3,4,4,11,4,12)}
    assert len(ds)==37 and {tuple(d['m'])for d in ds}==rows-left
    assert len(rows-left)==37
    shells=set();covers=[]
    for arr in sorted(left):
        sizes=dict(zip(pairs,arr));qq=[]
        for g in combinations(range(6),3):
            if 0 not in g:continue
            h=sorted(set(range(6))-set(g))
            a=tuple(sorted(sizes[e]for e in combinations(g,2)));b=tuple(sorted(sizes[e]for e in combinations(h,2)))
            assert sum(a)==sum(b)
            shells.add(2*sum(a))
            if sum(a)==11:qq.append(tuple(sorted([a,b])))
        covers.append(sorted(qq))
    assert shells=={22,36,40,50,54}
    x=((3,3,5),(3,4,4));y=((3,4,4),(3,4,4))
    assert covers==[[x],[x,y]]
    assert [17+2*k for k in (4,5)]==[25,27]
    total=0
    for j,d in enumerate(ds):
        n,r,m=validate(tuple(d['m']),d);total+=n
        print(j+1,'named columns',n,'minimum',m,'negative RHS',r)
    print('PASS: generated all 39 tables, excluded 37;',total,'exact named columns; two specified open tables; only two-sided triple shells',sorted(shells))
