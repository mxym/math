"""Exhaust all small joint blue/single/zero root diagrams. Stdlib only."""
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
@lru_cache(None)
def blue_axis(b,z,h,p):
    w=2*z+h
    if w+b==1 and p==0: return None
    return max(phi(w+i+2*j)+phi(w+b-i+2*(p-j)) for i in range(b+1) for j in range(p+1))
def prices(v,r):
    out={}
    for nz in range(r//4+1):
        no=(r-4*nz)//2
        for es in supports(v+nz+no):
            limbs=[set(E[j]) for j in es]
            marked={j for j,a in zip(es,limbs) if all(a&b for b in limbs)}
            for B in combinations(es,v):
                rem=[j for j in es if j not in B]
                bs=[sum(i in E[j] for j in B) for i in range(7)]
                for Z in combinations(rem,nz):
                    O=[j for j in rem if j not in Z]
                    zs=[sum(i in E[j] for j in Z) for i in range(7)]
                    em=len(set(B)&marked)+4*len(set(Z)&marked)+2*len(set(O)&marked)
                    for signs in product(range(2),repeat=no):
                        h=[0]*7;p=[0]*7
                        for j,d in zip(O,signs):
                            h[E[j][d]]+=1;p[E[j][1-d]]+=1
                        a=[blue_axis(*q) for q in zip(bs,zs,h,p)]
                        if None in a:continue
                        F=sum(a);out[em]=max(out.get(em,-1000),F)
    return out

if __name__=="__main__":
    for v in range(7):
        for r in range(0,14,2):
            if v+r==0 or 178*v+84*r>=1128:continue
            d=prices(v,r)
            if not d:continue
            score=max(19*F-28*(r+3*v+e-8) for e,F in d.items())
            margin=(152*v+114*r-456)-112*v-3*score
            assert margin>=0,(v,r,d,score,margin)
            print(v,r,score,margin)
