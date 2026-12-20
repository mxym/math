"""Finish the full clean-axis point-price check. Stdlib only."""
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
    scores=[]
    for i in range(b+1):
        for j in range(p+1):
            U=(w+i+2*j,w+b-i+2*(p-j));V=(b-i,i);H=(h+i,h+b-i)
            c=b==2 and i in (0,2)
            free=sum(2*(hh//2)-2*int(c and vv==0) for u,vv,hh in zip(U,V,H) if u>=3)
            n=(i==2 and b-i>0)+(b-i==2 and i>0)
            scores.append(-57*sum(map(phi,U))+2*alpha*(c-n)+114*free)
    return min(scores)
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


@lru_cache(None)
def fullaxis(b,z,h,p,alpha):
    w=2*z+h
    if w+b==1 and p==0:return None
    scores={}
    for i in range(b+1):
        for j in range(p+1):
            U=(w+i+2*j,w+b-i+2*(p-j));V=(b-i,i);H=(h+i,h+b-i)
            c=b==2 and i in (0,2)
            free=sum(2*(hh//2)-2*int(c and vv==0) for u,vv,hh in zip(U,V,H) if u>=3)
            n=(i==2 and b-i>0)+(b-i==2 and i>0)
            val=-57*sum(map(phi,U))-2*alpha*n+114*free
            scores[int(c)]=min(scores.get(int(c),10**9),val)
    return tuple(scores.items())
def fullprices(v,r,alpha):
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
                        a=[fullaxis(*q,alpha) for q in zip(bs,zs,h,p)]
                        if None in a:continue
                        static=40*v+114*r-456+84*(r+3*v+em-8)-alpha*v
                        for ch in product(*a):
                            K=sum(ch[u][0]*ch[w][0] for eb in B for u,w in (E[eb],))
                            cost=static+sum(t[1] for t in ch)+alpha*K
                            out[em]=min(out.get(em,10**9),cost)
    return out



# The coarse 7-axis dynamic program emits this complete list, not a heuristic subset.
neg=[(1,0),(1,2),(1,4),(1,6),(1,8),(2,0),(2,2),(2,4),(2,6),(2,8),
 (3,0),(3,2),(3,4),(3,6),(3,8),(4,0),(4,2),(4,4),(4,6),(4,8),
 (5,0),(5,2),(5,4),(5,6),(5,8),(6,0),(6,2),(6,4),(6,6),(6,8),
 (7,0),(7,2),(7,4),(8,0),(8,2),(8,4),(9,0),(9,2),(9,4),(10,0),(10,2),(10,4),
 (11,0),(12,0),(12,4),(13,0),(14,0)]
if __name__=='__main__':
 import sys,subprocess
 if len(sys.argv)>1:
    line=subprocess.check_output([sys.argv[1],'57','1'],text=True).splitlines()[0]
    assert neg==[tuple(map(int,t.split(':')[0].split(','))) for t in line.split()]
 hard=[]
 for v,r in neg:
    d=prices(v,r,57)
    if d and min(d.values())<0: hard.append((v,r))
 assert hard==[(5,0),(5,2),(6,0),(8,0),(9,0),(10,0),(11,0),(12,0),(13,0),(14,0)]
 exp=[17,101,54,182,189,82,317,324,559,566]
 for (v,r),ans in zip(hard,exp):
    T=fullprices(v,r,57)
    assert min(T.values())==ans and ans>=0
    print(v,r,ans,flush=True)
