#!/usr/bin/env python3
"""Integer certificate for the PG(6,3) bound 134. Python 3.10+, stdlib.
External geometric theorems are enumerated in the accompanying proof.
Do not run with -O: successful replay checks exact assertions.
"""
from itertools import product, combinations, combinations_with_replacement
from math import comb
from collections import Counter
from functools import lru_cache

n = 135
V = list(product(range(3), repeat=5))
S6 = list(product(range(3), repeat=6))
def scale(a, u): return tuple(a*x % 3 for x in u)
def add(u, v, a=1): return tuple((x+a*y) % 3 for x,y in zip(u,v))
def dot(u, v): return sum(x*y for x,y in zip(u,v)) % 3
def norm(u): return scale(next(x for x in u if x), u)
def projective(s): return [a for a in s if any(a) and next(x for x in a if x)==1]
def cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(
        norm(add(a,b,s)) in Z for a,b in combinations(X,2) for s in (1,2))
def affine_cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(scale(2,add(a,b)) in Z for a,b in combinations(X,2))
def rank3(rows):
    A=[list(v) for v in rows]; k=0
    for j in range(len(A[0])):
        r=next((l for l in range(k,len(A)) if A[l][j]),None)
        if r is None: continue
        A[r],A[k]=A[k],A[r]
        A[k]=scale(A[k][j],A[k])
        for l in range(k+1,len(A)):
            if A[l][j]: A[l]=add(A[l],A[k],-A[l][j])
        k+=1
    return k
def quadratic_rows(X):
    return [tuple(a[i]*a[j]%3 for i in range(5) for j in range(i,5)) for a in X]
T=set("123 124 245 345 135 146 156 236 256 346".split())
def supp(a):return ''.join(str(i+1) for i,x in enumerate(a) if x)
P6=projective(S6)
Hill=[a for a in P6 if supp(a) in T or all(a) and a.count(1)%2==0]
assert len(Hill)==56 and cap(Hill) and all(dot(a,a)==0 for a in Hill)

# Confirm the hemisphere line intersection statement for the literal Hill.
Z={p for p in P6 if dot(p,p)==0}; HS=set(Hill)
for a,b in combinations(sorted(Z),2):
    if dot(a,b)==0:
        pts={a,b,norm(add(a,b)),norm(add(a,b,2))}
        assert len(pts)==4 and pts<=Z and len(pts&HS)==2

def cut(p):
    j=next(i for i,a in enumerate(p) if a)
    f=lambda a:a[:j]+a[j+1:]
    X=[norm(f(a)) for a in Hill if dot(p,a)==0]
    A=[f(scale(dot(p,a),a)) for a in Hill if dot(p,a)]
    return X,A
D0=(0,0,0,0,0,1); G0=(0,0,0,1,1,1)
Delta, AD=cut(D0); Gamma, AG=cut(G0)
assert (len(Delta),len(Gamma),len(AD),len(AG))==(20,20,36,36)
assert affine_cap(AD) and affine_cap(AG)
cuts=[]
spectrum=Counter()
for p in P6:
    mask=sum(1<<i for i,a in enumerate(Hill) if dot(p,a)==0)
    is_delta=bool(dot(p,p))
    x=mask.bit_count()
    typ="D" if is_delta else "L" if p in HS else "G"
    X,A=cut(p)
    spectrum[typ,x,rank3(quadratic_rows(X))]+=1
    if x==20: cuts.append((mask,is_delta))
assert spectrum=={("D",20,14):252,("G",20,14):56,("L",11,10):56}

for X in [Delta,Gamma]:
    Q=quadratic_rows(X)
    for I in combinations(range(20),2):
        assert rank3([a for i,a in enumerate(Q) if i not in I])==14
# Any size-18 deletion from intact Delta has exactly one 20-cap extension.
px=projective(V); ext=Counter()
for I in combinations(range(20),2):
    X=[a for i,a in enumerate(Delta) if i not in I]
    dead=set(X)|{norm(add(a,b,s)) for a,b in combinations(X,2) for s in (1,2)}
    avail=[u for u in px if u not in dead]
    hit=[(a,b) for a,b in combinations(avail,2) if cap(X+[a,b])]
    assert len(hit)==1 and set(hit[0])=={Delta[i] for i in I}
    ext[len(avail)]+=1
assert ext=={2:150,3:40}
print('Hill types',dict(spectrum),'; 380 rank-14 checks; 190 unique Delta completions.')

# Matchings of size 22: a finite disjointness certificate generated from scratch.
# Only successful explicit matchings count; the fixed shuffle aids their discovery.
idx={a:i for i,a in enumerate(AD)}
hist=Counter(); worst=0
for uidx,u in enumerate(V):
    for sg in (1,2):
        E=[]
        for i,a in enumerate(AD):
            for j,b in enumerate(AD):
                w=scale(sg,add(add(a,b),u,-1))
                if w in idx:E.append((i,j,idx[w]))
        rng=2*uidx+sg
        for trial in range(1,11):
            for i in range(len(E)-1,0,-1):
                rng=(1664525*rng+1013904223)&0xffffffff
                j=rng%(i+1);E[i],E[j]=E[j],E[i]
            used=[0,0,0]; M=[]
            for e in E:
                if all(not(used[k]>>e[k]&1) for k in range(3)):
                    M.append(e)
                    for k in range(3):used[k]|=1<<e[k]
            if len(M)>=22:break
        assert len(M)>=22
        assert all(len({e[k] for e in M})==len(M) for k in range(3))
        assert all(add(AD[i],AD[j])==add(u,AD[k],sg) for i,j,k in M)
        hist[len(M)]+=1;worst=max(worst,trial)
assert worst==10 and sum(hist.values())==486
prof=[]
for hs in combinations_with_replacement(range(20,57),4):
    if sum(hs)!=195:continue
    a,b,c,d=hs
    if c>=48 and (d>=52 or d==51 and c>=49 or d==50 and c==50):continue
    if b>=48 and 168-b-c-d<22:continue
    prof.append(hs)
assert prof==[(45,47,47,56),(46,46,47,56),(46,47,47,55),(47,47,47,54)]
print('486 matchings, minimum',min(hist),'; worst trials',worst,'; Delta profiles',prof)

deletions=[[sum(1<<j for j in I) for I in combinations(range(36),k)] for k in range(3)]
@lru_cache(None)
def ext_indices(k,need):
    return tuple(j for j,b in enumerate(deletions[k]) if b&need==need)

def pair_certificate(A,ty):
    Z=[{w:[] for w in V} for _ in range(2)]
    for i,a in enumerate(A):
        for j,b in enumerate(A):
            for s in range(2):
                Z[s][add(a,b,s+1)].append((i,j))
    H=[[w for w,p in d.items() if not p] for d in Z]
    def counts(s):return dict(sorted(Counter(len(v) for v in Z[s].values()).items()))
    assert (counts(0),counts(1))==(
        ({1:36,2:40,4:20,6:80,8:40,10:16,12:10,20:1},
         {0:40,4:10,5:52,6:40,7:80,8:20,36:1}) if ty=="D"
        else ({1:36,4:135,10:72},{0:42,6:180,9:20,36:1}))
    base=sum(len(q) for q in H)
    out={}
    options=[(0,0),(0,1),(1,1)] if ty=="D" else list(combinations_with_replacement(range(3),2))
    for r,s in options:
        P,Q=deletions[r],deletions[s]
        C=[bytearray(len(Q)) for _ in P]
        for zdict in Z:
            for E in zdict.values():
                if not 0<len(E)<=r+s:continue
                for i,p in enumerate(P):
                    need=sum(1<<b for a,b in E if not(p>>a&1))
                    if need.bit_count()<=s:
                        for j in ext_indices(s,need):C[i][j]+=1
        mx=max(map(max,C)); high=sum(v==mx for row in C for v in row)
        out[r,s]=base+mx,high
        if ty=="G" and (r,s)==(2,2):
            assert not affine_cap(H[1]) # subset of every negative-fiber hole set
        if ty=="D" and (r,s)==(1,1):
            # At saturation all complement points are forced. Check collinearity
            # in the four outside fibers, without adding any common 4-flat points.
            for i,p in enumerate(P):
                for j,q in enumerate(Q):
                    if C[i][j]!=mx:continue
                    holes=[[w for w,E in d.items()
                             if all((p>>a&1) or (q>>b&1) for a,b in E)] for d in Z]
                    base0=[a+(1,0) for k,a in enumerate(A) if not(p>>k&1)]
                    base1=[a+(0,1) for k,a in enumerate(A) if not(q>>k&1)]
                    O=base0+base1+[w+(1,1) for w in holes[0]]+[w+(1,2) for w in holes[1]]
                    assert len(O)==116 and not cap(list(map(norm,O)))
    if ty=="D":
        assert {k:v[0] for k,v in out.items()}=={(0,0):40,(0,1):41,(1,1):46}
        assert out[1,1]==(46,16)
    else:
        assert {k:v[0] for k,v in out.items()}=={(0,0):42,(0,1):43,(0,2):44,
                                                (1,1):44,(1,2):45,(2,2):47}
        assert out[2,2]==(47,270)
    return out
pairsD=pair_certificate(AD,"D");pairsG=pair_certificate(AG,"G")
# All high pairs intersecting a high Hill cut: d missing shared points removes
# d from each deletion budget; the exterior need is 43+r+s+d.
for k1,k2 in combinations_with_replacement(range(3),2):
    for d in range(k1+1):
        r,s=k1-d,k2-d
        need=43+r+s+d
        assert pairsG[r,s][0]<need or (r,s,d)==(2,2,0)
        if d:
            assert pairsD[r,s][0]<need or (r,s,d)==(1,1,1)
        # Else intact Delta is excluded by Table 3 at N=135.
print('All high-pair holes:',pairsD,pairsG,'; both saturation rows contain a collinear triple.')

Fhist=[]
for k in range(3):
    D=Counter(); R=Counter()
    for I in combinations(range(56),k):
        mask=sum(1<<i for i in I)
        t=q=upper=0
        for h,is_delta in cuts:
            d=(h&mask).bit_count()
            t+=d==2;q+=d==0 and is_delta
            cap=135-(56-k)
            if d or not is_delta: upper+=(3*(28+d)-cap)**2
        # For each intact Delta use the forced exact profile instead.
        if k==0: upper+=q*4
        if k==1: upper+=q*1
        if k==2: upper+=q*0
        D[t,q,upper]+=1
    Fhist.append(D)
assert Fhist==[{(0,252,2408):1},{(0,162,6128):56},
              {(38,102,8478):1260,(38,108,8424):280}]
for k in range(3):
    m=79+k; T=(729*m-m*m)//2
    E,num=divmod(46*T-112*m*m,54)
    assert num==0 and E==[8927,8840,8748][k]
    assert max(u for t,q,u in Fhist[k]) < E
print('Fourier histogram',Fhist,'; exact lower energies', [8927,8840,8748])

# Strict integer certificate for h in 23..48 (six local flag equations).
coeff=[
    [0,0,0,-5219183740632,275818848400,-3865724743],
    [1188402319850,0,170257746770,1378708384154,-49364526524,0],
    [-756533249481,0,-22667342308,-122150114298,3041664226,0],
    [92454414118,-14178952199,4772059337,15298443587,-340673276,0],
    [79299844930,-5199355716,-431875660,-1692578492,36029340,-16609799],
    [-23056427719,1932326452,-30446508,75763108,-718654,5327841],
    [2493689788,-224615616,8958194,6286401,-320233,-563311],
]
C={h:[sum(coeff[k][j]*comb(h-23,k) for k in range(7)) for j in range(6)]
   for h in range(23,49)}
ns=0; lo=None; hi=None
for H in combinations_with_replacement(range(23,49),4):
    x,r=divmod(sum(H)-n,3)
    if r or not 0<=x<=20 or any(not 0<=h-x<=45 for h in H):continue
    val=0
    for i,h in enumerate(H):
        b=n-h;p=sum(comb(v-x,2) for j,v in enumerate(H) if j!=i)
        q=sum(comb(v-x,3) for j,v in enumerate(H) if j!=i)
        W=(364*x-121*h, 364*comb(x,2)-40*comb(h,2), 364*comb(x,3)-13*comb(h,3),
           364*p-121*comb(b,2), 364*q-40*comb(b,3), 364*x*p-40*h*comb(b,2))
        val+=sum(s*t for s,t in zip(C[h],W))
    ns+=1
    if lo is None or val<lo:lo=val;arg=(x,H)
    if hi is None or val>hi:hi=val
assert (ns,lo,hi,arg)==(5247,778250924944,17142392873435353,(11,(24,48,48,48)))
print('Global flags:',ns,lo,hi,arg,'=> PG(6,3) cap bound 134.')
