"""Possible local counts. The binary arithmetic in the proof uses only actual vertices."""
from itertools import product,combinations_with_replacement
from math import comb

def cases():
    for h in range(15):
        yield (0,h,0,0)
    for p,q in ((0,0),(0,1),(0,3),(1,1),(1,2),(1,3),(3,3)):
        for h in range(14):
            if p==q==3 and h<2 or q==3 and h<1: continue
            if max((p==i)+(q==i) for i in (1,2))<=13-h:
                yield (2,h,p,q)

def specification(case):
    mode,h,p,q=case
    assert mode in (0,2)
    size=14-int(mode==2)
    H=[(1,0,size-h),(2,0,size-h),(3,0,h)]
    if mode==2:
        for f in [p,q]:
            if f:
                m,t,n=H[f-1]
                H[f-1]=m,t,n-1
            H.append((f,1,1))
    assert min(n for f,t,n in H)>=0
    H=[z for z in H if z[2]]
    n=[1,1]+[a for f,t,a in H]
    lab=list(combinations_with_replacement(range(len(n)),2))
    rhs=[99]+n+[14*v for v in n]
    rhs += [2*n[i]*(n[j]-(i==j)) for i,j in lab]
    rhs += [0 for i,j in lab if i<j]
    rhs.append(2*sum(a*comb(f.bit_count()+2*t,2) for f,t,a in H))
    return H,n,lab,rhs

def rows(case):
    mode,h,p,q=case
    H,n,ts,rhs=specification(case)
    L=len(n)
    for v in product(*(range(w+1) for w in n)):
        a,b,*m=v
        if sum(v)>14:continue
        both=sum(c for c,(_,s,_) in zip(m,H) if s)==2
        ax=sum(c for c,(f,_,_) in zip(m,H) if f&1)
        ay=sum(c for c,(f,_,_) in zip(m,H) if f&2)
        raw=sum(c*(f.bit_count()+2*s) for c,(f,s,_) in zip(m,H))
        weight=raw+ax%2+ay%2
        missing=int(both)+int(mode==2 and a and b)+a*ax+b*ay
        budget=0
        if not (a or b) and weight<8:
            if ax%2 or ay%2 or raw%2 or sum(m)==1:continue
            budget=raw//2
        for k in range(-1,L):
            if k>=0 and v[k]==n[k]:continue
            rep=0
            if k>=2:
                f,s,_=H[k-2]
                if (f&1 and a) or (f&2 and b) or (s and any(x*u for x,(_,u,_) in zip(m,H))):continue
                rep=f.bit_count()+s
                if sum(v)<min(3,rep+1):continue
                if not (a or b):
                    if rep==1 and weight<8:continue
                    if rep==2 and not both and weight<10:continue
            elif k in (0,1):
                if mode==2 and (a or b):continue
                if (ax,ay)[k]:continue
            if (rep-missing)%2:continue
            yield ([1]+[int(k==j) for j in range(L)]+list(v)
              +[v[i]*(v[j]-(i==j))+int(i==k)*v[j] for i,j in ts]
              +[int(k==i)*v[j]-int(k==j)*v[i] for i,j in ts if i<j]+[budget])
