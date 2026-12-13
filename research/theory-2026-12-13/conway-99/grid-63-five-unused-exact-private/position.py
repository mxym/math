from pathlib import Path
from hashlib import sha256
if not __debug__:raise RuntimeError("enable assertions")
assert sha256(Path("priced.py").read_bytes().replace(b'\r\n',b'\n')).hexdigest()=='1d2fc861f805acf5cfa4b96fa4d39ecf48a383d50c6e9f55ffb055b52e9daf71'
from priced import model,Counter,json
idx,N,C,rhs,ub,eq=model()
def enrich():
    extra=[]
    for h in (3,4):
        u=len(idx);idx['proj',h]=u;extra.append(u)
        for n,c in zip(N,C):
            f=0
            if n[0]=='line':
                d,W,V=n[1:]
                f=-sum(Q.count(h)*(sum(max(0,t-1)for t in Q)-h+1) for Q in V)
            if n[0]=='assign':
                d,W,H=n[1:]
                ts=[sum(max(0,t-1)for t in Q) for Q in W]
                rs=[sum(S)-len(S)for S in H]
                f=sum((sum(ts)-s)*(Q.count(h)-S.count(h))-(sum(rs)-r)*(Q.count(h)+Q.count(-h))for Q,S,s,r in zip(W,H,ts,rs))
            z=3*f+2*c[idx['load',h]]
            if z:c[u]=z
    return extra

def retain(e):
    def accept(n):
        if n[0]=='p':return not n[-1]
        if n[0]=='g':return not n[3] and n[-1]<=e
        if n[0]=='line':return all(min(W)>0 for W in n[2])
        if n[0]=='assign':return all(min(W)>0 for W in n[2]) and sum(1 for X,H in zip(n[2],n[3])if X.count(1)+2-len(H)>2)<=e
        return False
    J=[j for j,n in enumerate(N) if accept(n)]
    while True:
        print('subset',len(J),Counter(N[j][0]for j in J))
        pos=set();neg=set()
        for j in J:
            for i,v in C[j].items():
                if v>0:pos.add(i)
                if v<0:neg.add(i)
        active={i for i in eq if rhs[i]==0 and i not in pos&neg}
        J1=[j for j in J if not any(i in active and v!=0 for i,v in C[j].items())]
        if len(J)==len(J1):return J
        J=J1
J=retain(1)
N=[N[j]for j in J];C=[C[j]for j in J]
extra=enrich()
ub=ub[:2]+extra
eq=eq+[idx['Z3'],idx['e']]
rhs[idx['Z3']]=15
rhs[idx['e']]=0
from priced import keep
from itertools import permutations,product
def enrich2():
    labels={}
    for n,c in keep:
        if n[0]!='p':continue
        _,d,F=n
        if 6 in d:continue
        G=[set()for i in d]
        for i,j in F:G[i].add(j);G[j].add(i)
        if any(G[i]&G[j]for i,j in F):continue
        S=tuple(sorted((d[i],tuple(sorted(d[j]for j in g)))for i,g in enumerate(G)if d[i]>=2))
        E=tuple(sorted(tuple(sorted((d[i],d[j])))+(0,)for i,j in F))
        W=tuple(sorted((tuple(sorted((d[u],d[v]))),len(G[u]&G[v]))for j,Q in enumerate(G)if d[j]==2 for u,v in [tuple(Q)]))
        labels.setdefault(('p',S,E,d.count(0),len(F),0),set()).add(W)
    def add(c,k,v):
        if not v:return
        if k not in idx:
            idx[k]=len(idx);eq.append(idx[k])
        c[idx[k]]+=v
    def post(c,n):
        N.append(n);C.append(c)
    for h in (3,4):
        idx['single',h]=len(idx);ub.append(idx['single',h])
        for c in C:
            z=c[idx['load',h]]
            if z:c[idx['single',h]]=z
    costs={}
    size=len(N)
    for a,n in enumerate(N[:size]):
        if n[0]!='p':continue
        add(C[a],('enrich',a),1)
        for W in sorted(labels[n]):
            c=Counter();add(c,('enrich',a),-1)
            for X,u in W:
                add(c,('ticket',X,u),1)
                costs.setdefault(X,set()).add(u)
            post(c,('price',a,W))
    for a,n in enumerate(N[:size]):
        if n[:2]!=('line',2):continue
        _,d,(X,Y),V=n;ways=set()
        for R0 in permutations(Y):
            A=[tuple(sorted(pair))for pair in zip(X,R0)]
            if tuple(sorted(A))!=V:continue
            for b in product(*(sorted(costs[v])for v in A)):
                loss=Counter();D=Counter()
                for S,T in [(X,R0),(R0,X)]:
                    for i,s in enumerate(S):
                        if s<3:continue
                        for j,t in enumerate(T):
                            if j==i or t<3:continue
                            loss[t]+=max(0,s-b[i]-t+b[j])
                            D[s,t]+=s-b[i]
                ways.add((tuple(sorted(zip(A,b))),(loss[3],loss[4]),tuple(D[s,t]for s in (3,4)for t in (3,4))))
        add(C[a],('linefill',a),1)
        for W,L,D in sorted(ways):
            c=Counter();add(c,('linefill',a),-1)
            for X,u in W:add(c,('ticket',X,u),-1)
            for h,v in zip((3,4),L):
                add(c,('proj',h),3*v)
                add(c,('single',h),3*v)
            post(c,('meeting',a,W,L,D))
    print('extra',len(idx),len(C))
enrich2()

NN={}
for n,c in keep:
 if n[0]!='p':continue
 _,d,F0=n
 if 6 in d:continue
 G=[set()for i in d]
 for i,j in F0:G[i].add(j);G[j].add(i)
 def word(i):return tuple(sorted(-d[j]if G[i]&G[j]else d[j]for j in G[i]))
 S=tuple(sorted((d[i],word(i))for i in range(7)if d[i]>=2))
 T=tuple(sorted(word(i)for i in range(7)if d[i]==3 and any(G[i]<=G[j] for j in range(7)if i!=j)))
 E=tuple(sorted(tuple(sorted((d[i],d[j])))+(int(bool(G[i]&G[j])),)for i,j in F0))
 n1=('p',S,E,d.count(0),len(F0),sum(len(G[i]&G[j])for i,j in F0)//3)
 if n1 not in N:continue
 j=N.index(n1)
 NN.setdefault(j,set()).add(T)
Q=sorted({q for L in NN.values()for t in L for q in t})
assert Q==[(2,2,2),(2,2,3),(2,3,3)]
print('covered',[(j,next(iter(NN[j])))for j in sorted(NN)if any(NN[j])])
assert all(len(L)==1 for L in NN.values())
import itertools
def covrows():
    for s in range(1,len(Q)+1):
        for q0 in itertools.combinations(Q,s):
            u=len(idx);ub.append(u);idx['cov',q0]=u
            for j,L in NN.items():
                f=min(sum(z in q0 for z in T)for T in L)
                if f:C[j][u]=f
            for j,n in enumerate(N):
                if n[:2]==('line',3) and set(q0)&set(n[3]):C[j][u]=-1

assert set(NN)=={j for j,n in enumerate(N)if n[0]=='p'}
covrows()

eq.remove(idx['e'])
def a1():
    from collections import defaultdict
    def add(c,k,v):
        if not v:return
        if k not in idx:
            idx[k]=len(idx);eq.append(idx[k])
        c[idx[k]]+=v
    p=idx['same',4]=len(idx);ub.append(p)
    pos=defaultdict(list);T=defaultdict(set)
    for j,(n,c)in enumerate(zip(N,C)):
        if n[:2]==('line',2):
            pos[n[2]].append(j);add(c,('linepos',j),1)
        v=3*c[idx['single',4]]+c[idx['load',4]]
        if n[0]=='meeting':v+=3*n[-1][-1]
        if v:c[p]=v
    def register(c,k,r):
        T[k].add(r);add(c,('ticket4',k,r),1)
    base=len(C)
    for j,(n,c)in enumerate(zip(N[:base],C[:base])):
        if n[0]!='assign':continue
        _,d,W,S=n
        if d!=2:
            for i,X in enumerate(W):
                r=tuple(sorted(Y.count(4)for z,Y in enumerate(W)if z!=i))
                for a in S[i]:register(c,(d,a,X),r)
            continue
        add(c,('assignpos',j),1)
        for l in pos[W]:
            X,Y=W;V=N[l][-1];ways=set()
            for R in sorted(set(permutations(Y))):
                if tuple(sorted(tuple(sorted(q))for q in zip(X,R)))!=V:continue
                vals=[]
                for i,(L,Z)in enumerate(((X,R),(R,X))):
                    hits=tuple(sorted(t for t,z in zip(L,Z)if z==4))
                    for a in S[i]:
                        r=hits if a==2 else (len(hits),)
                        vals.append(((2,a,W[i]),r))
                ways.add(tuple(sorted(vals)))
            assert ways
            for vals in sorted(ways):
                col=Counter();add(col,('linepos',l),-1);add(col,('assignpos',j),-1)
                for k,r in vals:register(col,k,r)
                N.append(('position',l,j,vals));C.append(col)
    for d,a,X in sorted(T):
        if d>a:continue
        U,V=(d,a,X),(a,d,X)
        for P,B in product(sorted(T[U]),sorted(T[V])):
            if d==a and P>B:continue
            col=Counter();add(col,('ticket4',U,P),-1);add(col,('ticket4',V,B),-1)
            if d==a==2:
                m=min(len(P),len(B))
                if m and not any(s!=t or X.count(s)>1 for s in P for t in B):m=0
            else:m=sum(min(s,t)for s in P for t in B)
            if m:col[p]=-6*m
            N.append(('pair',U,P,B));C.append(col)
    print('with A1',len(idx),len(eq),len(ub),len(C),Counter(n[0]for n in N[base:]))
a1()

