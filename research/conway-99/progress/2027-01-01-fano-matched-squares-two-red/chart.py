"""Two disjoint strong pairs, three blue edges and one red edge."""
from hashlib import sha256
from itertools import combinations,permutations,product

def pair(x,y):return min(x,y),max(x,y)
def lab(n,u,h):
    E=list(combinations(range(n),2))
    V=range(n)
    b=2*n-u//2-2*h
    seen=set()
    for H in combinations(E,h):
        for B in combinations([e for e in E if e not in H],b):
            if (H,B)in seen:continue
            d=[4-sum(i in x for x in B)-2*sum(i in x for x in H)for i in V]
            if min(d)<0:continue
            perms=[]
            for pi in permutations(V):
                fun=lambda X:tuple(sorted(pair(pi[i],pi[j]) for i,j in X))
                a=fun(H),fun(B)
                seen.add(a)
                if a==(H,B):perms.append(pi)
            L=[frozenset(p)for p in H*2+B]+[frozenset({i})for i in V for _ in range(d[i])]
            L+=[frozenset()]*(14-len(L))
            assert len(L)==14
            yield H,B,L,perms
def generate(v,matching=()):
    if not v:
        cross={pair(i,j) for a,b in matching for i in labels[a] for j in labels[b]}
        if set(edges)<=cross:yield matching
        return
    a,*r=v
    for b in r:
        if not (labels[a]&labels[b]):
            yield from generate([j for j in r if j!=b],matching+((a,b),))
def matching_key(m):
    return min(tuple(sorted(pair(v[i],v[j])for i,j in m)) for v in codes)
def signed(m):
    tips=[v for e in m for v in e]
    masks=[sum(1<<j for j,v in enumerate(tips)if v>>i&1)for i in F]
    pos={e for b in masks for e in combinations([t for t in range(14) if b>>t&1],2)}
    neg=[]
    for b in masks:
        u=[2*i for i in range(7) if not (b>>(2*i)&3)]
        assert len(u)==3
        options=[]
        for a,c,d in product((0,1),repeat=3):
            x,y,z=[v+h for v,h in zip(u,(a,c,d))]
            row=((x,y),(x^1,z),(y^1,z^1))
            if not pos.intersection(row):options.append(row)
        neg.append(options)
    for rows in product(*neg):
        if len(set().union(*rows))!=3*len(F):continue
        yield [[(2*i,2*i+1)for i in range(7)],masks,rows]




def autos(M,perms):
    def rec(i,used,idx):
        if i==7:
            yield pi,tuple(idx)
            return
        x,y=mm[i]
        for j in range(7):
            if j in used:continue
            for z in (0,1):
                if (x,y)==(M[j][z],M[j][1-z]):
                    yield from rec(i+1,used|{j},idx+[2*j+z,2*j+1-z])
    for pi in perms:
        conv=lambda b:sum(1<<pi[k]for k in range(len(pi))if b>>k&1)
        mm=[(conv(x),conv(y))for x,y in M]
        if tuple(sorted(pair(a,b)for a,b in mm))==M:
            yield from rec(0,set(),[])

def signedkey(board,A):
    def permute(p,t):
        out=[None]*len(p)
        for i,R in enumerate(board[2]):
            out[p[i]]=tuple(sorted(pair(t[x],t[y])for x,y in R))
        return tuple(out)
    return min(permute(p,t)for p,t in A)


F=range(4)
def domain():
    global codes,edges,labels
    for h in (2,):
        for j,(H,edges,labels,perms) in enumerate(lab(4,2,h)):
            if len(set().union(*H))!=h*2:continue
            codes=[[sum(1<<p[j] for j in s) for s in labels]for p in perms]
            raw=list(generate(list(range(14))))
            mk=sorted(set(map(matching_key,raw)))
            idx={t:i for i,t in enumerate((a,b) for a,b in combinations(range(14),2) if a^1!=b)}
            ns=0;out=[]
            for m in mk:
                A=list(autos(m,perms))
                seen=set()
                for board in signed(m):
                    ns+=1
                    sig=signedkey(board,A)
                    if sig in seen:continue
                    seen.add(sig)
                    _,T,neg=board
                    data=[len(out)]
                    for mask,row in zip(T,neg):
                        data.extend([mask]+[idx[pair(a,b)] for a,b in row])
                    out.append(' '.join(map(str,data))+'\n')
            assert (H,edges)==(((0,1),(2,3)),((0,2),(0,3),(1,2)))
            assert (len(raw),len(mk),ns,len(out))==(8760,26,6042,2024)
            yield out

def acceptable(line):
    i,*q=map(int,line.split());F=q[::4]
    h,b,r=[set()for _ in range(3)]
    for j,k in combinations(range(4),2):
        [r,b,h][(F[j]&F[k]).bit_count()].add((j,k))
    assert h=={(0,1),(2,3)} and r=={(1,3)} and len(b)==3
    X,Y=[{j//2 for j in range(14) if F[i]>>j&1}for i in [1,3]]
    assert len(X)==len(Y)==4
    return len(X&Y)<=2

def chart():
    (raw,)=domain()
    assert sha256(''.join(raw).encode()).hexdigest()=='47adf98727975c6573dacb171c1748fa06d34d2f6395abd7a021ac6ab00c4a77'
    rows=[line for line in raw if acceptable(line)]
    assert len(rows)==773
    return rows
