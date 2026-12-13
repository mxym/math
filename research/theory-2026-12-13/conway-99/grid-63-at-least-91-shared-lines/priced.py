"""Physical high-line reverse loads at 63 grids with marked corners allowed."""
from pathlib import Path
from hashlib import sha256
import json
if not __debug__:raise RuntimeError('enable assertions')
assert sha256(Path('target.py').read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='bc946d25b1907c82ae1ff69839a9e2402ef55ae8b3eedc461cf16c2384c8c3be'
from target import ag,tags
from collections import Counter,defaultdict
from itertools import product,permutations,combinations_with_replacement as comb,combinations
keep=[(n,c)for (n,c),t in zip(ag.universe,tags)if n[0]in ('p','g')and not c.get('KF') and not t&{'A','C','D','M'}]
def pts():
 for n,c in keep:
    if n[0]!='p':continue
    _,d,F=n
    if 6 in d:continue
    N=[set()for _ in d]
    for i,j in F:N[i].add(j);N[j].add(i)
    L=tuple(sorted((d[i],tuple(sorted(-d[j]if N[i]&N[j]else d[j]for j in N[i]))) for i in range(7)if d[i]>=2))
    E=tuple(sorted(tuple(sorted((d[i],d[j])))+(int(bool(N[i]&N[j])),)for i,j in F))
    yield L,E,d.count(0),len(F),sum(len(N[i]&N[j])for i,j in F)//3
points=sorted(set(pts()))
def grids():
 for n,c in keep:
    if n[0]!='g':continue
    _,U,V,m=n
    if 6 in U+V:continue
    E=tuple(sorted(tuple(sorted((u,v)))+(int((i,j)in m),)for i,u in enumerate(U)for j,v in enumerate(V)))
    S=[]
    for f,(X,Y)in enumerate(((U,V),(V,U))):
        for i,d in enumerate(X):
            if d<2:continue
            W=tuple(sorted(-z if ((j,i)if f else(i,j))in m else z for j,z in enumerate(Y)))
            H=tuple(t for j,t in enumerate(X)if j!=i and t>1)
            S.append((d,W,H))
    yield tuple(sorted(S)),E,len(m),U.count(1)+V.count(1)-2
grids0=sorted(set(grids()))
avail={d:sorted({X for S,E,z,g,t in points for f,X in S if d==f})for d in(2,3,4)}
allowed={q for S,E,z,g,t in points for q in E}
grids=[(S,E,m,e)for S,E,m,e in grids0 if set(E)<=allowed and all(all(any(j in Q for Q in avail[d])for j in W)for d,W,H in S)]
partners=defaultdict(set)
for S,E,m,e in grids:
 for d,W,H in S: partners[d,W].add(H)
def shapes(d):
 rows={q for h,q in partners if h==d}
 def perms(x):return sorted(set(permutations(x)))
 P={s:perms(s) for s in avail[d]}
 for V in comb(avail[d],3):
    ms=set()
    for Y,Z in product(P[V[1]],P[V[2]]):
        W=tuple(sorted(tuple(sorted(q))for q in zip(V[0],Y,Z)))
        if set(W)<=rows:ms.add(W)
    for W in sorted(ms):yield W,V
def model():
    rows={};cols=[];names=[];ub=[]
    def put(c,k,v):
        if v:c[rows.setdefault(k,len(rows))]+=v
    def ins(c,n):
        cols.append(c);names.append(n)
    high=(3,4)
    for S,E,z,g,t in points:
        c=Counter();put(c,'points',1);put(c,'Z3',z);put(c,'tri',t)
        if t==1:
            T=tuple(d for d,Q in S if min(Q)<0)
            assert len(T)==3
            put(c,('active',T),1)
        else:put(c,'paid',-3*t)
        for d,Q in S:
            put(c,('point',d,Q),1)
            if d>=3:put(c,('load',d),3*g-2*d-63)
        for a in E:put(c,('corner',a),1)
        ins(c,('p',S,E,z,g,t))
    for S,E,m,e in grids:
        c=Counter();put(c,'grids',1);put(c,'g',int(bool(m)));put(c,'m',m);put(c,'e',e)
        for a in E:put(c,('corner',a),-1)
        for d,X,H in S:
            put(c,('grid',d,X,H),1)
            if d>=3:put(c,('load',d),3*(sum(H)-len(H)))
        htot=Counter(d for d,X,H in S)
        for d,X,H in S:
            dual=sum(t<0 for t in X)==2
            if dual:
                for t in X:
                    if t<0:put(c,('seat',d,-t,True,htot[3],htot[4]),1)
        if m==1:
            marks=[q for q in E if q[-1]]
            assert len(marks)==1
            aa,bb,_=marks[0]
            put(c,('seat',aa,bb,False,htot[3],htot[4]),1)
        assert sum(1 for _,X,_ in S if sum(t<0 for t in X)==2)==int(m==2)
        ins(c,('g',S,E,m,e))
    for k in list(rows):
        if k[0]=='active':
            _,S=k
            c=Counter();put(c,k,-1);ins(c,('free',k))
            for i,d in enumerate(S):
                if i and d==S[i-1]:continue
                a,b=S[:i]+S[i+1:]
                c=Counter();put(c,k,-1)
                put(c,('middle',d,a),-1);put(c,('middle',d,b),-1)
                put(c,('end',a,b),-1)
                ins(c,('choose',k,d))
        if k[0]=='seat':
            _,a,b,dual,n3,n4=k
            c=Counter();put(c,k,-1);ins(c,('unused',k))
            c=Counter();put(c,k,-1)
            put(c,('end',min(a,b),max(a,b)),1)
            put(c,('load',3),-3*n3);put(c,('load',4),-3*n4)
            ins(c,('terminal',k))
            if dual:
                c=Counter();put(c,k,-1);put(c,('middle',a,b),1)
                ins(c,('center',k))
    for h in high:
        c=Counter();put(c,('load',h),-3);put(c,'paid',1)
        ins(c,('paid',h))
        ub.append(rows['load',h])
    ub.append(rows['paid'])
    for d in (2,3,4):
        patterns=set()
        for W,V in shapes(d):
            c=Counter()
            for Q in V:put(c,('point',d,Q),-1)
            put(c,('n',d),1);put(c,('shape',d,W),1)
            patterns.add(W);ins(c,('line',d,W,V))
        for W in sorted(patterns):
            B=sum(max(0,t-1)for X in W for t in X)
            for S in product(*(sorted(partners[d,X])for X in W)):
                if any(W[i]==W[i-1]and S[i]<S[i-1]for i in range(1,d)): continue
                c=Counter();put(c,('shape',d,W),-1)
                T=sum(sum(H)-len(H)for H in S)
                for X,H in zip(W,S):
                    put(c,('grid',d,X,H),-1)
                    R=sum(H)-len(H);x=sum(max(0,t-1)for t in X)
                    for h in high:put(c,('load',h),3*((T-R)*(X.count(h)+X.count(-h)+H.count(h))+(B-x)*H.count(h)))
                ins(c,('assign',d,W,S))
        print(d,len(patterns),len(cols),len(rows),flush=True)
    eq=[v for k,v in rows.items()if v not in ub and k not in ('g','e','m','Z3','tri')and k[0]!='n']
    return rows,names,cols,Counter({rows['points']:99,rows['grids']:63}),ub,eq

