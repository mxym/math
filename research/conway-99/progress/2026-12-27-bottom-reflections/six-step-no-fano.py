from itertools import combinations,product
from collections import Counter


import sys,json
U=[0,14,15,16,17,18];V=[7,19,20,21,22,23]
piv=[(0,16),(21,23),(14,17),(19,22),(15,18),(7,20)]
# fixed canonical orientation: e0=(U0,U3), e2=(U1,U4), e4=(U2,U5);
#                 e1=(V2,V5), e3=(V1,V4), e5=(V0,V3).
piv=[(0,16),(20,23),(14,17),(19,22),(15,18),(7,21)]
def build(board):
 G=[set()for _ in range(24)]
 def ed(x,y):G[x].add(y);G[y].add(x)
 for x,y in product(range(7),repeat=2):
    if ((x+1)&(y+1)).bit_count()%2:ed(x,y+7)
 for a,T in zip(board,(U,V)):
    for i,j in [(0,1),(0,2),(1,2),(3,4),(3,5),(4,5),(0,3),(1,4),(2,5)]:ed(T[i],T[j])
    for i,m in enumerate(a,1):
        for y in range(14):
            if m>>y&1:ed(T[i],y)
 return G
def ext(G):
 rows=[];b=[]
 def add(k,v):rows.append(k);b.append(v);return len(b)-1
 add(('sum',),75)
 for u in range(24):add(('d',u),14-len(G[u]))
 for u,v in combinations(range(24),2):add(('p',u,v),2-(v in G[u])-len(G[u]&G[v]))
 assert min(b)>=0
 ri={k:i for i,k in enumerate(rows)};cols=[];sets=[];uup=[tuple()]+[(x,)for x in U]+[(U[i],U[i+3])for i in range(3)];vvp=[tuple()]+[(x,)for x in V]+[(V[i],V[i+3])for i in range(3)]
 for F in [()]+list(product(range(7),range(7,14))):
    for p,q in product(uup,vvp):
        if len(p)!=len(q)or((0 in F)!=(0 in p))or((7 in F)!=(7 in q)):continue
        S=tuple(sorted(set(F)|set(p)|set(q)))
        ars=[0]+[ri['d',x]for x in S]+[ri['p',x,y]for x,y in combinations(S,2)]
        if any(not b[k]for k in ars):continue
        cols.append(ars);sets.append(S)
 return cols,b,sets,rows
from itertools import combinations,product,permutations
from collections import Counter,defaultdict
import json
from functools import lru_cache
def fano_masks():
    H=[0]*24
    def ed(x,y):H[x]|=1<<y;H[y]|=1<<x
    for x,y in product(range(7),repeat=2):
        if ((x+1)&(y+1)).bit_count()%2:ed(x,7+y)
    for T in (U,V):
        for i,j in [(0,1),(0,2),(1,2),(3,4),(3,5),(4,5),(0,3),(1,4),(2,5)]:ed(T[i],T[j])
    return H
def all_profiles(s):
    T=(U,V)[s];G=fano_masks();rows=list(range(14))+T[1:];out=[]
    def valid(x,y):return (G[x]&G[y]).bit_count()<=2-((G[x]>>y)&1)
    def go(i,path):
        if i==6:
            M=sum(1<<x for x in T);h=tuple((G[x]&M).bit_count()for x in range(14))
            if all(x==T[0]or ((int((x<7)==bool(s))<=d<=2))for x,d in enumerate(h)):
                out.append((path,h))
            return
        x=T[i];u=G[x]&1;v=(G[x]>>7)&1
        opts=[0]if not(u or v)else[]
        opts +=[(1<<a)|(1<<b) for a,b in product(range(7),range(7,14))if (a==0)==bool(u)and (b==7)==bool(v)]
        for m in opts:
            old=G[x];G[x]|=m
            add=[k for k in range(14) if ((G[x]^old)>>k)&1]
            for k in add:G[k]|=1<<x
            if all(valid(k,j)for k in [x]+add for j in rows if k!=j):
                go(i+1,path+(m,))
            for k in add:G[k]^=1<<x
            G[x]=old
    go(1,());return out
def fall():
    A=all_profiles(0);B=all_profiles(1);assert len(A)==len(B)==630
    idx=defaultdict(list)
    for q,h in B:idx[h].append(q)
    for q,h in A:
        h2=tuple(v+3*((x==7)-(x==0))-(-1 if x<7 else 1) for x,v in enumerate(h))
        for p in idx[h2]:
            z=(q,p);G=build(z)
            if all(len(G[x]&G[y])<=2-int(y in G[x])for x,y in combinations(range(24),2)):yield z
def fano_group():
    ret=[]
    for c,d in product(range(1,8),repeat=2):
        a=[(1 if t&1 else 0)^(c if t&2 else 0)^(d if t&4 else 0) for t in range(8)]
        if len(set(a))!=8:continue
        q=[next(k for k in range(1,8)if all(((x&y).bit_count()-(a[x]&k).bit_count())%2==0 for x in range(1,8)))for y in range(1,8)]
        if q[0]==1:ret.append(tuple([j-1 for j in a[1:]]+[j+6 for j in q]))
    assert len(ret)==6
    return ret
FG=fano_group()
@lru_cache(None)
def ftrans(m,g,flip):
    return sum(1<<((x+7)%14 if flip else x)for i,x in enumerate(g)if m>>i&1)
def fkey(z):
    keys=[]
    for g,fl in product(FG,range(2)):
        y=tuple(tuple(ftrans(m,g,fl)for m in p)for p in z)
        if fl:y=y[::-1]
        keys.append(y)
    return min(keys)
def root_options(G):
    T=[]
    for x in range(24):
        ww=[]
        h=[len(set(p)&G[x])for p in piv]
        if any(sum(h[i:i+3])>2 and all(x not in p for p in piv[i:i+3])for i in range(4)):return []
        for val in (-1,0,1):
            w=[val]
            for j,p in enumerate(piv):w.append(3*(x in p)-h[j]-w[-1])
            if any(abs(z)>1 for z in w)or any(w[j]*w[j+3]<0 for j in range(4)):continue
            if w[6]-w[0] != (-(x<7)+(7<=x<14)):continue
            if any(x in p and (w[j]!=1 or w[j+1]!=1)for j,p in enumerate(piv)):continue
            ww.append(tuple(w))
        if not ww:return []
        T.append(ww)
    return T
def root_signs(G):
    opt=root_options(G)
    if not opt:return
    for F in product(*opt):
        ok=True
        for j in range(7):
            pp={x for x,w in enumerate(F)if w[j]==1}
            if len(pp)>7 or any(len(G[x]&pp)>1 for x in pp)or sum(len(G[x]&pp)for x in pp)>4:ok=False;break
        if ok:yield F
def actual(G,F):
 old,b,D,R=ext(G);rows=R[:];bb=list(b);co=[];defs=[]
 def add(k,v):rows.append(k);bb.append(v)
 for j in range(7):
    add(('P',j),7-sum(w[j]==1 for w in F));add(('N',j),18-sum(w[j]==-1 for w in F))
    for u in range(24):add(('eq',u,j),-4*F[u][j]-2-sum(F[v][j]for v in G[u]))
    for k in range(j+1,7):
        di=k-j
        dot={1:-7,2:-3,3:7,4:-3,5:-7,6:18}[di]
        add(('yy',j,k),dot-sum(w[j]*w[k] for w in F))
 ix={k:i for i,k in enumerate(rows)}
 for t,S in enumerate(D):
    h=[len(set(S)&set(p))for p in piv]
    if any(sum(h[i:i+3])>2 for i in range(4)):continue
    for val in (-1,0,1):
        w=[val]
        for y in h:w.append(-y-w[-1])
        if w[-1]!=w[0]or any(abs(z)>1 for z in w)or any(w[j]*w[j+3]<0 for j in range(4)):continue
        if any(w[j]==1 and any(F[u][j]==1 for u in S)for j in range(1,6)):continue
        # endpoints have own displayed paired pivot; a newly positive cannot touch its endpoints
        if (w[0]==1 and set(piv[0])&set(S)) or (w[6]==1 and set(piv[-1])&set(S)):continue
        rr=[(i,1)for i in old[t]]
        for j,z in enumerate(w):
            if z:
                rr.append((ix['P'if z>0 else'N',j],1))
                rr.extend((ix['eq',u,j],z)for u in S)
                rr.extend((ix['yy',j,k],z*w[k])for k in range(j+1,7)if w[k])
        co.append(rr);defs.append((S,w))
 return co,bb,defs,rows
prices=json.loads(r'''[[[[257,1025,513,4100,0],[130,136,132,544,0]],{"258":-1}],[[[257,1025,513,4100,0],[130,160,132,520,0]],{"258":-1}],[[[257,1025,513,4100,0],[136,130,132,544,0]],{"258":-1}],[[[257,1025,513,4100,0],[136,160,132,514,0]],{"258":-1}],[[[257,1025,513,4100,0],[160,130,132,520,0]],{"258":-1}],[[[257,1025,513,4100,0],[160,136,132,514,0]],{"258":-1}],[[[257,1025,513,4100,1026],[136,130,132,544,1026]],{"361":-1}],[[[257,1025,513,4100,1026],[160,130,132,520,1026]],{"361":-1}],[[[257,1025,513,4112,0],[130,136,144,544,0]],{"307":1,"361":-1,"391":1,"400":-1}],[[[257,1025,513,4112,0],[130,160,144,520,0]],{"312":1,"361":-1,"391":1,"405":-1}],[[[257,1025,513,4112,0],[136,130,144,544,0]],{"312":1,"361":-1,"391":1,"405":-1}],[[[257,1025,513,4112,0],[136,160,144,514,0]],{"312":1,"361":-1,"391":1,"405":-1}],[[[257,1025,513,4112,0],[160,130,144,520,0]],{"312":1,"361":-1,"391":1,"405":-1}],[[[257,1025,513,4112,0],[160,136,144,514,0]],{"307":1,"361":-1,"391":1,"400":-1}],[[[257,1025,513,4112,1026],[136,130,144,544,1026]],{"361":-1}],[[[257,1025,513,4112,1026],[160,130,144,520,1026]],{"361":-1}],[[[257,1025,513,4160,0],[130,136,192,544,0]],{"258":-1}],[[[257,1025,513,4160,0],[130,160,192,520,0]],{"258":-1}],[[[257,1025,513,4160,0],[136,130,192,544,0]],{"258":-1}],[[[257,1025,513,4160,0],[136,160,192,514,0]],{"258":-1}],[[[257,1025,513,4160,0],[160,130,192,520,0]],{"258":-1}],[[[257,1025,513,4160,1026],[136,130,192,544,1026]],{"361":-1}],[[[257,1025,513,4160,1026],[160,130,192,520,1026]],{"361":-1}],[[[257,1025,2049,4100,0],[136,130,132,2080,0]],{"258":-1}],[[[257,1025,2049,4100,0],[136,160,132,2050,0]],{"314":1,"361":-1,"391":1,"407":-1}],[[[257,1025,2049,4100,0],[160,130,132,2056,0]],{"258":-1}],[[[257,1025,2049,4100,0],[160,136,132,2050,0]],{"314":1,"361":-1,"391":1,"407":-1}],[[[257,1025,2049,4100,1026],[136,130,132,2080,1026]],{"361":-1}],[[[257,1025,2049,4100,1026],[160,130,132,2056,1026]],{"361":-1}],[[[257,1025,2049,4112,0],[130,136,144,2080,0]],{"258":-1}],[[[257,1025,2049,4112,0],[130,160,144,2056,0]],{"258":-1}],[[[257,1025,2049,4112,0],[160,130,144,2056,0]],{"258":-1}],[[[257,1025,2049,4112,0],[160,136,144,2050,0]],{"258":-1}],[[[257,1025,2049,4112,1026],[160,130,144,2056,1026]],{"361":-1}],[[[257,1025,2049,4160,0],[130,136,192,2080,0]],{"258":-1}],[[[257,1025,2049,4160,0],[136,130,192,2080,0]],{"258":-1}],[[[257,1025,2049,4160,0],[136,160,192,2050,0]],{"258":-1}],[[[257,1025,2049,4160,1026],[136,130,192,2080,1026]],{"361":-1}],[[[257,1025,4097,0,0],[130,136,160,0,0]],{"334":1,"343":1,"344":1,"346":1,"347":1,"348":1,"362":1,"461":1,"462":1,"464":1,"465":1,"466":1,"474":-1}],[[[257,1025,4097,0,0],[130,160,136,0,0]],{"334":1,"343":1,"344":1,"346":1,"347":1,"348":1,"362":1,"461":1,"462":1,"464":1,"465":1,"466":1,"474":-1}],[[[257,1025,4097,0,0],[136,130,160,0,0]],{"334":1,"343":1,"344":1,"345":1,"346":1,"347":1,"348":1}],[[[257,1025,4097,0,0],[136,160,130,0,0]],{"334":1,"343":1,"344":1,"345":1,"346":1,"347":1,"348":1}],[[[257,1025,4097,0,0],[160,130,136,0,0]],{"334":1,"343":1,"344":1,"345":1,"346":1,"347":1,"348":1}],[[[257,1025,4097,0,1026],[136,130,160,0,1026]],{"463":1}],[[[257,1025,4097,0,1026],[160,130,136,0,1026]],{"336":1}],[[[257,1025,8193,4100,0],[136,160,132,8194,0]],{"258":-1}],[[[257,1025,8193,4100,0],[160,136,132,8194,0]],{"258":-1}],[[[257,1025,8193,4112,0],[160,130,144,8200,0]],{"258":-1}],[[[257,1025,8193,4112,1026],[160,130,144,8200,1026]],{"361":-1}],[[[257,1025,8193,4160,0],[130,136,192,8224,0]],{"316":1,"361":-1,"391":1,"409":-1}],[[[257,1025,8193,4160,0],[136,130,192,8224,0]],{"309":1,"361":-1,"391":1,"402":-1}],[[[257,1025,8193,4160,1026],[136,130,192,8224,1026]],{"361":-1}]]''')
P={fkey(z):(z,p)for z,p in prices};assert len(P)==52
allB=list(fall());assert len(allB)==2640
O={}
for z in allB:O.setdefault(fkey(z),z)
assert len(O)==247
tested=set();stats=Counter();count=0;rhs=[]
for key,z in O.items():
    if key in P:z,p=P[key]
    G=build(z);Fset=list(root_signs(G));stats[len(Fset)]+=1
    if not Fset:continue
    assert len(Fset)==1 and key in P
    tested.add(key);F=Fset[0];col,b,_,rows=actual(G,F);count+=len(col)
    y={int(i):j for i,j in p.items()}
    assert all(sum(y.get(i,0)*m for i,m in c)>=0 for c in col)
    v=sum(y.get(i,0)*m for i,m in enumerate(b));assert v<0;rhs.append(v)
assert tested==set(P) and stats=={0:195,1:52}
print('side profiles 630+630; named / quotient / real sign classes:',len(allB),len(O),len(tested))
print('strict prices',len(rhs),'outside columns',count,'RHS range',min(rhs),max(rhs))
print('PASS: six-step open genuine-125 reflections never have a norm-14 difference.')
