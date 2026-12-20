"""Verify the local cap prices for six-square belts. Stdlib only."""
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
def signed_axis(b,z,h,p):
    w=2*z+h
    if w+b==1 and p==0:return ()
    result={}
    for i in range(b+1):
        tag=tuple(sorted(x for x in (i,b-i) if x))
        c=max(phi(w+i+2*j)+phi(w+b-i+2*(p-j)) for j in range(p+1))
        result[tag]=max(result.get(tag,-100),c)
    return tuple(result.items())

@lru_cache(None)
def axis(b,z,h,p):
    w=2*z+h
    if w+b==1 and p==0:return None
    best=10**8
    for j in range(p+1):
        up=w+2*j;um=w+b+2*(p-j)
        L=(2*(h//2) if up>=3 else 0)+(2*((h+b)//2)-2*(b==2) if um>=3 else 0)
        Bbad=(b==0 and z==0 and up==um==3)
        exc=(b==1 and not ((um==2 and h==1)or(um==3 and h==0)))
        best=min(best,-57*(phi(up)+phi(um))+114*L-20*(Bbad+exc))
    return best
def scan(v,r):
    best=10**9
    for nz in range(r//4+1):
        no=(r-4*nz)//2
        for es in supports(v+nz+no):
            limbs=[set(E[j]) for j in es]
            marked={j for j,a in zip(es,limbs) if all(a&b for b in limbs)}
            for B in combinations(es,v):
                rem=[j for j in es if j not in B]
                bs=[sum(i in E[j] for j in B) for i in range(7)]
                if v and sorted(bs)!=[0,0,0,0,1,1,2]:continue
                for Z in combinations(rem,nz):
                    O=[j for j in rem if j not in Z]
                    zs=[sum(i in E[j] for j in Z) for i in range(7)]
                    em=len(set(B)&marked)+4*len(set(Z)&marked)+2*len(set(O)&marked)
                    for signs in product(range(2),repeat=no):
                        h=[0]*7;p=[0]*7
                        for j,d in zip(O,signs):
                            h[E[j][d]]+=1;p[E[j][1-d]]+=1
                        a=[axis(*q) for q in zip(bs,zs,h,p)]
                        if None in a:continue
                        cost=292*v+198*r+84*em-1128+sum(a)
                        best=min(best,cost)
    return best
if __name__=='__main__':
 for v,rmax,lb in ((0,14,0),(2,12,134)):
    for r in range(0,rmax+1,2):
        if not v and not r:continue
        a=scan(v,r);print(v,r,a,flush=True);assert a>=lb
