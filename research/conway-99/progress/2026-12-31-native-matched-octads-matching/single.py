"""No two nonconcurrent matched octads meet in one label."""
from itertools import permutations,product,combinations
from pathlib import Path
from ast import literal_eval
import json
assert __debug__
bits=range(8)
q={0:17}
q.update({(1<<i)|(16<<j):1 if i==j else 6 for i in range(4) for j in range(4)})
q.update({m|((15^m)<<4):1 for m in range(16) if m.bit_count()==2})
allowed=[m for m,n in q.items() if n==6 or m.bit_count()==4]

def edge(i,j):return i!=j and (i//4==j//4 or i%4==j%4)
def all_arrays():
    # The two L0 labels are identical. Rows and columns are 7-bit masks.
    opts=[[m>>1 for m in allowed if m&1==edge(i,0)] for i in range(1,8)]
    def rec(rows,cols):
        k=len(rows)
        if k==7:
            yield tuple(rows)
            return
        for a in opts[k]:
            nex=[[v for v in group if ((v>>k)^(a>>j))&1==0] for j,group in enumerate(cols)]
            if all(nex):yield from rec(rows+[a],nex)
    return set(rec([],opts))

def orbit(X):
    perms=[p+(3,)+tuple(j+4 for j in p) for p in permutations(range(3))]
    for p,r in product(perms,repeat=2):
        Y=tuple(sum(((X[i]>>j)&1)<<s for s,j in enumerate(r)) for i in p)
        yield Y
        yield tuple(sum(((Y[i]>>j)&1)<<i for i in range(7)) for j in range(7))

def validate(u,weights):
    P=[(a,b) for a,b in product(q,repeat=2) if ((a^b)&1)==0]
    K=[a|((b>>1)<<8) for a,b in P]
    assert len(K)==305
    def adj(i,j):
        if i>j:return adj(j,i)
        if j<8:return edge(i,j)
        if i==0 or i>=8:return edge(0 if i==0 else i-7,j-7)
        return u[i-1]>>(j-8)&1
    def row(*pos):
        goal=sum(1<<i for i in pos)
        return [int((m&goal)==goal) for m in K]
    eq=[]
    for h in (0,1):
        for m,n in q.items():eq.append(([int(w[h]==m) for w in P],n))
    for i,j in product(range(1,8),range(8,15)):
        eq.append((row(i,j),1 if adj(i,j) else 8))
    rows=eq+[([-x for x in v],-n) for v,n in eq]
    for i,j,k in combinations(range(15),3):
        if k<8 or j>=8:continue
        if not (adj(i,j) or adj(i,k) or adj(j,k)):
            r=row(i,j,k)
            rows.extend([(r,4),([-v for v in r],-3)])
    total=[0]*len(P);rhs=0
    for i,f in weights:
        assert type(f)==int and f>0 and 0<=i<len(rows)
        v,n=rows[i]
        total=[a+f*b for a,b in zip(total,v)];rhs+=f*n
    assert min(total)>=0 and rhs<0
    return -rhs

if __name__=='__main__':
    domain=all_arrays(); assert len(domain)==324
    count=0;gaps=[];terms=0
    for key,(empty,weights) in json.loads(Path(__file__).with_name('single.json').read_text()).items():
        u=literal_eval(key);assert not empty and u in domain
        group=set(orbit(u));assert group<=domain
        domain-=group
        gaps.append(validate(u,weights));terms+=len(weights);count+=1
    assert count==8 and not domain
    print('PASS: single intersection 324 arrays, 8 orbits, 2440 columns,',terms,'terms, minimum gap',min(gaps))
