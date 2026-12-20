"""Exhaust the finite clean-axis threshold table. Stdlib only."""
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
@lru_cache(None)
def peraxis(b,z,h,p,alpha):
    w=2*z+h
    if w+b==1 and p==0:return None
    return min(-57*(phi(w+i+2*j)+phi(w+b-i+2*(p-j)))
             +2*alpha*((b==2 and i in (0,2))
              -(i==2 and b-i>0)-(b-i==2 and i>0))
       for i in range(b+1) for j in range(p+1))
def prices(v,r,alpha):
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
                        a=[peraxis(*q,alpha) for q in zip(bs,zs,h,p)]
                        if None in a:continue
                        cost=40*v+114*r-456+84*(r+3*v+em-8)+sum(a)-2*alpha*v
                        out[em]=min(out.get(em,10**9),cost)
    return out

for alpha in (26,):
 for v in range(1,22):
  for r in range(0,40,2):
   if (178-4*alpha)*v+84*r>=1128:continue
   d=prices(v,r,alpha)
   if d:
    m=min(d.values());assert m>=0,(v,r,m);print(v,r,m,flush=True)
