"""Physical adjacent twenty-point cuts. Python 3.10+."""
from collections import Counter,deque
from itertools import combinations
from functools import reduce
from operator import xor
def walsh(S):
    return [len(S)-2*sum((x&t).bit_count()&1 for x in S)for t in range(256)]
def bits(v):
    return sum(1<<t for t in v)
def dirs(S):
    return Counter(x^y for x,y in combinations(S,2))
V=[1<<i for i in range(8)]
U=[x|y for x,y in combinations(V,2)]
mon=V+U
E=[bits(i for i,a in enumerate(mon)if t&a==a)for t in range(256)]
W=[bits(t for t in range(256)if t&a==a)for a in mon]

def lines(Z):
    for x,y in combinations(sorted(Z),2):
        h=x^y
        if y>=h or h not in Z:continue
        yield (x,y,h)

def kernel(H):
    piv=[0]*36
    for x in H:
        while x:
            i=x.bit_length()-1
            if piv[i]:x^=piv[i]
            else:
                piv[i]=x
                break
    R=[]
    for i in range(36):
        if piv[i]:continue
        coeff=1<<i
        val=W[i]
        for j in range(i+1,36):
            if (piv[j]&coeff).bit_count()&1:
                coeff|=1<<j
                val^=W[j]
        R.append(val)
    return R
def fw(a):
    b=a[:]
    for x in V:
        for i in range(256):
            if i&x:
                j=i^x
                b[i],b[j]=b[j]-b[i],b[j]+b[i]
    return b
def bitsF(ga,line):
    f=[int((ga>>t)&1)+4*int(t in line or not t)for t in range(256)]
    m=fw(f)
    if m[0]!=128 or any(u not in (0,32,64)for u in m[1:]):return None
    return Counter({i:u//32 for i,u in enumerate(m)if i and u})
def poolGA(line,HP):
    basis=line[:2]
    A=[E[t] for t in HP]+[E[t]for t in basis]+[E[x]^E[t]^E[x^t]for x in V for t in basis]
    R=kernel(A)
    pool=[0]
    for x in R:pool+=[x^y for y in pool]
    return pool

def matrices(g):
    # Linear polar columns, calculated by finite differences and paired to the ordinary basis.
    row=[0]
    for t in V:
        col=bits(i for i,r in enumerate(V)if (g^(g>>t)^(g>>r)^(g>>(t^r)))&1)
        row+= [y^col for y in row]
    return [x for x in range(1,256)if not row[x]]

def physical(D):
    X=set(D)
    if len(X)!=28 or set(D.values())!={1}:return None
    a=min(X)
    b=min((x for x in X if x^a in X),default=None)
    if b is None:return None
    A={0,a,b}|{x for x in X if x^a in X and x^b in X and x!=a^b}
    if len(A)!=8 or reduce(xor,A) or dirs(A)!=D:return None
    return tuple(sorted(A))

def twelve(p):
    # Three independent colours first: 00,01,10 with leading bit 1.
    sizes=((3,3,3,3),(4,4,2,2),(5,3,3,1))[p]
    colors=[1,2,4,7]
    tail=[v for i,v in enumerate(colors)for k in range(sizes[i]-(i<3))]
    P=[sum(1<<j for j,x in enumerate(tail[:8])if x>>i&1)for i in range(3)]+V+[0]
    assert sum(y==2 for y in dirs(P).values())==3*p
    return P


def gens(P):
    labels=[]
    for i in range(3):labels.append(1<<i)
    for j in range(8):labels.append(sum(1<<i for i in range(3)if P[i]>>j&1))
    labels.append(reduce(xor,labels))
    blocks=[[i for i,a in enumerate(labels)if a==v]for v in (1,2,4,7)]
    swaps=[]
    for g in blocks:
        for i,j in zip(g,g[1:]):swaps.append([(i,j)])
    for a,b in combinations(blocks,2):
        if len(a)==len(b):swaps.append(list(zip(a,b)))
    for s in swaps:
        Q=P[:]
        for i,j in s:Q[i],Q[j]=P[j],P[i]
        T=[0]
        for t in Q[3:11]:T+=[v^Q[11]^t for v in T]
        assert len(set(T))==256 and [T[x]^Q[11]for x in P]==Q
        yield T,Q[11]
def lineorbits(P,Z):
    pool=set(lines(Z))
    trans=[]
    for T,b in gens(P):
        d=[sum(1<<i for i in range(8)if ((T[1<<i]&t).bit_count()%2))for t in range(256)]
        assert len(set(d))==256 and all(T[T[x]]==x for x in range(256)) and T[b]==b
        trans.append((T,b,d))
    O={}
    while pool:
        l=min(pool)
        q=deque([l])
        parent={l:None}
        while q:
            x=q.popleft()
            for i,(T,b,d) in enumerate(trans):
                y=tuple(sorted(d[j]for j in x))
                if y not in parent:
                    parent[y]=(x,i)
                    q.append(y)
        assert parent.keys()<=pool
        pool-=parent.keys()
        O[l]=parent
    return trans,O

def arms(P,p,l):
    vp=walsh(P)
    HP=[i for i,z in enumerate(vp)if abs(z)==8]
    gp=bits(i for i,z in enumerate(vp)if z%8)
    c=[0]*6
    accepted=[]
    for gi in poolGA(l,HP):
        c[0]+=1
        if gi.bit_count()!=112:continue
        c[1]+=1
        G=gp^gi
        d=256-2*G.bit_count()
        if d%16 or not 16*p<=d<=32:continue
        D=d//16
        c[2]+=1
        M=bitsF(gi,l)
        if not M:continue
        I=physical(M)
        if not I:continue
        c[3]+=1
        v=walsh(I)
        assert [t for t in range(1,256)if abs(v[t])==8]==list(l)
        assert bits(i for i,z in enumerate(v)if z%8)==gi
        assert max(abs(x)+abs(y)for x,y in zip(v[1:],vp[1:]))<=8
        assert len(matrices(G))==(0 if D==1 else 3)
        assert D==p+sum(dirs(P)[i]for i in M)
        c[4]+=1
        T=P+[x+256 for x in I]
        if max(dirs(T).values())>2:continue
        c[5]+=1
        accepted.append((I,D))
    return c,accepted

from hashlib import sha256

ID=bytes(range(256)),0
def follow(f,g):
    T,b=f
    U,c=g
    return T.translate(U),U[b]^c
def inv(f):
    T,b=f
    u=bytearray(256)
    for x,y in enumerate(T):u[y]=x
    return bytes(u),u[b]
def short(f):
    T,b=f
    return bytes(T[x]for x in V).hex()+' '+str(b)
def checkmap(P,f,L,K):
    T,b=f
    assert {T[x]^b for x in P}==set(P)
    assert set(L)=={sum(1<<i for i in range(8)if (t&T[1<<i]).bit_count()%2)for t in K}
def stabilizer(P,p,l,par,trans,f):
    paths={}
    for a,z in par.items():
        if z is None: paths[a]=ID
        else:
            x,i=z
            paths[a]=follow(paths[x],trans[i][:2])
        checkmap(P,paths[a],l,a)
        print(p,*l,*a,short(paths[a]),file=f)
    back={a:inv(g)for a,g in paths.items()}
    loops={}
    for x,g in paths.items():
        for T,b,d in trans:
            y=tuple(sorted(d[j]for j in x))
            R=follow(follow(g,(T,b)),back[y])
            loops[R]=None
    for R in loops:checkmap(P,R,l,l)
    return paths,loops

def norm(I):
    return min(bytes(sorted(y^x for y in I))for x in I)

def act(f,I):
    T,b=f
    return norm(I.translate(T))

def classes(P,p,l,arms,loops,out):
    systems={norm(I):D for I,D in arms}
    assert len(systems)==len(arms)
    pool=set(systems)
    groups=[]
    while pool:
        I=min(pool)
        q=deque([I])
        maps={I:ID}
        while q:
            J=q.popleft()
            for f in loops:
                K=act(f,J)
                assert K in pool and systems[K]==systems[I]
                if K not in maps:
                    q.append(K)
                    maps[K]=follow(maps[J],f)
        for J,f in maps.items():
            T,b=f
            shift=min(z for z in I.translate(T)if bytes(sorted(v^z for v in I.translate(T)))==J)
            checkmap(P,f,l,l)
            print(p,*l,systems[I],I.hex(),J.hex(),short(f),shift,file=out)
        groups.append((I,systems[I],sorted(maps)))
        pool-=maps.keys()
    return groups

def main(p,hfile,ifile,ofile):
    P=twelve(p)
    Z={i for i,y in enumerate(walsh(P))if not y}
    trans,O=lineorbits(P,Z)
    trans=[(bytes(T),b,d)for T,b,d in trans]
    print('P',p,P,'H',sum(map(len,O.values())),'orbits',len(O))
    cnt=Counter()
    allI={}
    k=0
    for l,par in O.items():
        paths,loops=stabilizer(P,p,l,par,trans,hfile)
        c,accepted=arms(P,p,l)
        groups=classes(P,p,l,accepted,loops,ifile)
        print('H',l,'size',len(par),'tally',c,'D',sorted(Counter(d for _,d in accepted).items()),'orbits',len(groups))
        for I,D,group in groups:
            T=P+[x+256 for x in I]
            n=len(group)*len(par)
            assert max(dirs(T).values())<=2
            assert sum(reduce(xor,c)==0 for c in combinations(T,4))==D
            print(p,k,*l,D,len(group),n,*I,file=ofile)
            for J in group:
                for F in paths.values():
                    K=act(F,J)
                    assert K not in allI
                    allI[K]=D,k
            cnt[D]+=n
            k+=1
    stream=b''.join(bytes([p,*allI[I]])+I for I in sorted(allI))
    print('p',p,'totals',k,sorted(cnt.items()),len(allI),'sha256',sha256(stream).hexdigest())
    if p==0:
        for I,D in [([0,15,84,121,162,185,222,231],2),([0,25,39,77,83,124,170,246],0)]:
            assert allI[norm(I)][0]==D
            print('control',I,allI[norm(I)])
    return allI
if __name__=='__main__':
    with open('h-maps.txt','w')as h,open('i-maps.txt','w')as i,open('models.txt','w')as o:
        for p in range(3):main(p,h,i,o)

