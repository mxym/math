"""Exhaust all V-free root diagrams at four to twelve U corners. Stdlib only."""
from itertools import combinations,product
from functools import lru_cache
E=tuple(combinations(range(7),2))
# Orbit under swaps of consecutive axis labels; no automorphism of the SRG is assumed.
S=[]
for i in range(6):
    p=list(range(7));p[i],p[i+1]=p[i+1],p[i]
    S.append(tuple(E.index(tuple(sorted((p[a],p[b])))) for a,b in E))
@lru_cache(None)
def supports(k):
    done=set();out=[]
    for es in combinations(range(21),k):
        if es in done:continue
        out.append(es);done.add(es);todo=[es]
        while todo:
            h=todo.pop()
            for P in S:
                f=tuple(sorted(P[j] for j in h))
                if f not in done:done.add(f);todo.append(f)
    return out
def phi(d):return d-2*(d%2) if d>=3 else -int(d==1)
@lru_cache(None)
def axial(z,h,p):
    w=2*z+h
    if w==1 and p==0:return None # both physical signs unit, forbidden on odd line
    return max(phi(w+2*i)+phi(w+2*(p-i)) for i in range(p+1))
def prices(r):
    out={}
    for nz in range(r//4+1):
        no=(r-4*nz)//2
        for es in supports(nz+no):
            limbs=[set(E[j]) for j in es]
            marked={j for j,a in zip(es,limbs) if all(a&b for b in limbs)}
            for Z in combinations(es,nz):
                O=[j for j in es if j not in Z]
                zs=[0]*7
                for j in Z:
                    for u in E[j]:zs[u]+=1
                em=4*len(set(Z)&marked)+2*len(set(O)&marked)
                for signs in product(range(2),repeat=no):
                    h=[0]*7;p=[0]*7
                    for j,s in zip(O,signs):
                        h[E[j][s]]+=1;p[E[j][1-s]]+=1
                    a=[axial(*q) for q in zip(zs,h,p)]
                    if None in a:continue
                    F=sum(a);out[em]=max(out.get(em,-1000),F)
    return out
if __name__=='__main__':
    expect={4:0,6:0,8:152,10:154,12:232}
    for r,want in expect.items():
        d=prices(r)
        ans=max(19*F-28*(r+e-8) for e,F in d.items())
        print(r,sorted(d.items()),ans,flush=True)
        assert ans==want and ans<=38*(r-4)
