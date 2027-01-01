"""Exact fixed-root exclusion; no solver, no optional dependencies. Zhang, Yongxian."""
from itertools import combinations,permutations,product
from pathlib import Path
import json
def mask(it):return sum(1<<i for i in it)
def bits(w):return (i for i in range(w.bit_length()) if w>>i&1)
def add(G,i,j):
    assert i!=j
    G[i]|=1<<j;G[j]|=1<<i
def deficits(G):
    n=len(G)
    return [[12*(i==j)+2-(G[i]>>j&1)-(G[i]&G[j]).bit_count() for j in range(n)] for i in range(n)]
def local():
    H=[[1,2],[3,4],[1,5],[3,5],[2,6],[4,6],[5,6]]
    g=[0]*6
    for i,j in H:add(g,i-1,j-1)
    def words(g):
        m=deficits(g);n=len(g)
        return [v for v in range(1<<n) if all((g[i]&v).bit_count()+(v>>i&1)<=2 for i in range(n)) and all(m[i][j]>0 for i,j in combinations(bits(v),2))]
    assert {v for v in words(g) if v.bit_count()>=3}=={15,7,11,13,14}
    h=[0]*7
    for i,j in H+[[0,i] for i in range(1,5)]:add(h,i,j)
    D=[(1,4),(1,5),(2,3),(2,6),(3,5),(4,6),(5,6)]
    assert {w for w in words(h) if w.bit_count()>=2}=={mask(t) for t in D}
    m=deficits(h)
    assert all(m[i][j]==int((i,j) in D) for i,j in combinations(range(7),2))
    match=[k for k in combinations(D,3) if len(set(sum((list(p) for p in k),[])))==6]
    assert len(match)==3 and sum((5,6) in m for m in match)==1
    for n,e,target in [(6,7,100),(7,11,91)]:
        assert 21*n+2*n*n-14*e==target
    assert 91+100-2*84==23 and 23+23-2*(2*7+2)==14 and 23+23-2*(3*7+2)==0
    print('theta triples/four 5; deficit pairs 7; perfect matchings 3')
def boards():
    P=range(7);N=range(7,14);x=7;Q=(2,4,6)
    J=list(permutations(range(3),2));pairs=[(a,r) for a,r in J if r<2]
    g=[0]*28
    for p in P:
        for t in N:
            if ((p+1)&(t-6)).bit_count()%2:add(g,p,t)
    for i,q in enumerate([1,3,5,7],14):add(g,i,x);add(g,i,q-1)
    for i,(a,b) in enumerate(J,18):
        add(g,i,x);add(g,i,Q[a]-1);add(g,i,18+J.index((b,a)))
    assert g[x].bit_count()==14
    for i,(a,r) in enumerate(pairs,24):
        b=3-a-r
        for j in [Q[a]-1,18+J.index((a,r)),18+J.index((r,b)),24+pairs.index((b,r))]:add(g,i,j)
    for f in product(range(2),repeat=3):
        h=g.copy()
        for i,(a,r) in enumerate(pairs,24):
            opts=[k for k in N if k!=x and not(h[Q[a]-1]>>k&1)]
            assert len(opts)==2
            add(h,i,opts[(r>min(set(range(3))-{a}))^f[a]])
        free=[(i,j) for i,j in combinations(range(24,28),2) if not(h[i]>>j&1) and pairs[i-24][0]!=pairs[j-24][0]]
        for ch in range(1<<len(free)):
            k=h.copy()
            for a in bits(ch):add(k,*free[a])
            yield '2-'+''.join(map(str,f))+'-'+str(ch),k
def verify():
    prices=json.loads(Path(__file__).with_name('prices.json').read_text());seen=set();t=0;total=0
    for key,g in boards():
        t+=1;n=len(g);I=range(n);M=deficits(g);d=[M[i][i] for i in I];ij=list(combinations(I,2))
        if min(map(min,M))<0 or any(2*d[j]-M[i][j]-sum(M[k][j] for k in bits(g[i]))<0 for i in I for j in I):continue
        assert key not in seen;seen.add(key);x=7;nx=g[x]
        known={g[i]&nx for i in I if i!=x and not(nx>>i&1)}
        assert len(known)==13 and all(w.bit_count()==2 for w in known)
        slots=[mask((i,j)) for i,j in combinations(bits(nx),2) if not (g[i]>>j&1) and mask((i,j)) not in known]
        assert len(slots)==71
        z={int(i):c for i,c in prices[key]};b=[1]*71+d+[M[i][j] for i,j in ij]
        assert len(z)==68 and sum(z.get(i,0)*v for i,v in enumerate(b))==-2
        weights=[(1<<i|1<<j,z.get(99+k,0)) for k,(i,j) in enumerate(ij) if z.get(99+k,0)]
        forbidden=[1<<i|1<<j for i,j in ij if M[i][j]==0]
        seenrows=0;least=100;hit=set()
        for s,slot in enumerate(slots):
            F=[0]+[(1<<p)|(1<<t) for p in range(7) for t in range(8,14)]
            for f in F:
                if (slot&16383)!=(f&nx):continue
                for L in range(16):
                    w=slot|f|(L<<24)
                    if any((row&w).bit_count()+(w>>i&1)>2 for i,row in enumerate(g)):continue
                    if any((w&v)==v for v in forbidden):continue
                    val=z.get(s,0)+sum(z.get(71+i,0) for i in bits(w))+sum(c for v,c in weights if (w&v)==v)
                    assert val>=0;least=min(least,val);seenrows+=1;hit.add(s)
        assert len(hit)==71 and seenrows==1542 and least==0
        print(key,seenrows,len(z),least,-2);total+=seenrows
    assert t==64 and len(seen)==8 and seen==set(prices) and total==12336
    print('PASS',t,len(seen),total,'two sources impossible; one per oriented root')
if __name__=='__main__':local();verify()
