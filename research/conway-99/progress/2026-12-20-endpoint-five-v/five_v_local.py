"""Check small root prices for the complete five-face search. Stdlib only."""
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
                        a=[signed_axis(*q) for q in zip(bs,zs,h,p)]
                        if any(not col for col in a): continue
                        for choice in product(*a):
                            tag=tuple(sorted(t for b,F in choice for t in b))
                            W=sum(F for b,F in choice)
                            m=40*v+114*r-456-3*(19*W-28*(r+3*v+em-8))
                            out[tag]=min(out.get(tag,100000),m)
    return out


def summary_defect():
    # f(r,v)=178v+84r-1128 is an analytic lower bound on the margin.
    # Stop once it exceeds every threshold for that v used in the argument.
    thresholds={0:114,1:124,2:248,3:282,4:40,5:210}
    for v,goal in thresholds.items():
        rr=0
        while 178*v+84*rr-1128<goal:
            if v+rr==0: rr+=2;continue
            vals=prices(v,rr)
            for tag,m in vals.items():
                if v==0: need=0 if rr in (4,8) else 114
                if v==1: need=124
                if v==2: need=248 if len(tag)==4 else 134
                if v==3:
                    if max(tag)>=3: need=282
                    elif len(tag)==3: need=0 if rr==0 else 138
                    elif len(tag)==4: need=114
                    else: need=138
                if v==4: need=40
                if v==5: need=210
                assert m>=need,(v,rr,tag,m,need)
                # If two mandatory V neighbours of a v=3 root are mates
                # and their V multiplicities sum to >=3, then J must have
                # degree >=3, hence be a 3-star. At r=0 or2 its three
                # leaves cannot be supplemented; at r>=4 the half-edge
                # list of a 3-star is 1113 or 11112, each costs >=282.
                if v==3 and rr>=4 and (len(tag)==5 or max(tag)>=3):assert m>=282
            print(v,rr,min(vals.values()) if vals else None,flush=True)
            rr+=2
def zero_root_gap():
    # Prices() finds the minimum only. Check all near-optimal (0,8)
    # orientations and their actual feasible sign splits, not merely the max.
    for nz in range(3):
        no=4-2*nz
        for es in supports(nz+no):
            limbs=[set(E[j]) for j in es]
            marks={j for j,a in zip(es,limbs) if all(a&b for b in limbs)}
            for Z in combinations(es,nz):
                O=[j for j in es if j not in Z]
                z=[sum(i in E[j] for j in Z) for i in range(7)]
                em=4*len(set(Z)&marks)+2*len(set(O)&marks)
                for sg in product((0,1),repeat=no):
                    h=[0]*7;p=[0]*7
                    for j,k in zip(O,sg):h[E[j][k]]+=1;p[E[j][1-k]]+=1
                    if any(2*zz+hh==1 and pp==0 for zz,hh,pp in zip(z,h,p)):continue
                    for J in product(*(range(t+1) for t in p)):
                        sides=[tuple(sorted((2*zz+hh+2*i,2*zz+hh+2*(pp-i)))) for zz,hh,pp,i in zip(z,h,p,J)]
                        F=sum(phi(a)+phi(b) for a,b in sides)
                        m=456-3*(19*F-28*em)
                        if m>=114:continue
                        assert m==0 and not nz and sum(s==(0,4) for s in sides)==2 and sum(s==(2,2) and hh==2 for s,hh in zip(sides,h))==2
if __name__=='__main__':
    summary_defect();zero_root_gap();print('all local point charges passed')
