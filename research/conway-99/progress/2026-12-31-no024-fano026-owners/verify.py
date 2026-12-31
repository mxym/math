"""Exact rank-38 four-dimensional angular clips. Python standard library only."""
from itertools import product, combinations, permutations
from collections import Counter, defaultdict

def cell(x,y): return sum(i*j*w for i,j,w in zip(x,y,(1,1,1,3)))%7
P=[v for v in product(range(7),repeat=4) if cell(v,v)==1 and next(x for x in v if x)<=3]
assert len(P)==175
codes=defaultdict(set); EDGE={}
def edges(n):
    return EDGE.setdefault(n,tuple(combinations(range(n),2)))
def canon(L):
    n=len(L); ret=None
    for p in permutations(range(n)):
        sign=[1]+[1 if L[p[0]][j]>0 else -1 for j in p[1:]]
        w=tuple(sign[i]*sign[j]*L[p[i]][p[j]] for i,j in edges(n))
        if ret is None or w<ret: ret=w
    return ret
def record(t):
    n=len(t)
    pairs=edges(n); M=[[0]*n for _ in t]; R=[]
    for i,j in pairs:
        v=cell(t[i],t[j])
        if v==0: R.append((i,j))
        else:
            assert v in (2,5)
            M[i][j]=M[j][i]=3 if v==5 else -3
    for s in product((-7,7),repeat=len(R)):
        for (i,j),a in zip(R,s): M[i][j]=M[j][i]=a
        if any(abs(M[i][j])==abs(M[i][k])==abs(M[j][k])==7
               and M[i][j]*M[i][k]*M[j][k]>0 for i,j,k in combinations(range(n),3)): continue
        codes[n].add(canon(M))
def compatible(t,c):
    for i,x in enumerate(t):
        s=[y for j,y in enumerate(t) if i!=j and cell(x,y)==0]
        if len(s)>=c or any(cell(y,z)!=0 for y,z in combinations(s,2)): return False
    return True
def scan(c):
    A=[tuple(int(j==i) for j in range(4)) for i in range(c)]
    V=[v for v in P if all(cell(v,a) in (2,5) for a in A)]
    visits=Counter()
    def walk(t,cands):
        n=len(t); visits[n]+=1
        if n in (3,4,5):record(t)
        for i,x in enumerate(cands):
            if compatible(t+[x],c):
                walk(t+[x],[y for y in cands[i+1:] if cell(x,y) in (0,2,5)])
    walk(A,V)
    print('largest red component',c,':',len(V),'points;',sorted(visits.items()))
    return visits

def physical(n,ty,Fh):
    l=n+2; G=[[0]*l for _ in range(l)]
    for i,row in enumerate([[26,Fh]+[13]*n,[Fh,14]+[6]*n]):
        for j,x in enumerate(row):G[i][j]=G[j][i]=x
    for i in range(2,l):G[i][i]=18
    for (i,j),t in zip(edges(n),ty):G[i+2][j+2]=G[j+2][i+2]=(13+t)//2
    fields=[]
    for w in product((-1,0,1),repeat=n+1):
        image=[sum(a*b for a,b in zip(row[1:],w))for row in G]
        c=sum(a*b for a,b in zip(w,image[1:]));v=image[0]
        h=-(v//26)
        for k in range(h-2,h+2):
            nn=26*k*k+2*k*v+c
            if 0<nn<14 or nn==24:return False
            if nn==16:fields.append(((k,)+w,tuple(a+k*r[0] for a,r in zip(image,G))))
    return all(abs(sum(a*b for a,b in zip(x,iy))) in (0,1,2,16) for (x,_),(_,iy) in combinations(fields,2))
def fd():
    sizes=[scan(c) for c in [1,2,3]]
    assert max(sizes[0])==5
    for n,want in [(3,{0:2,1:2,3:1}),(4,{0:2,1:4,2:2,3:1}),(5,{0:1})]:
        keep=[ty for ty in codes[n] if physical(n,ty,12)]
        table=Counter(sum(abs(t)==7 for t in ty)for ty in keep)
        print('FD',n,'types',len(codes[n]),'retained',dict(sorted(table.items())))
        assert table==want and len(codes[n])=={3:5,4:13,5:13}[n]
        if n==5:assert keep==[(3,)*10]

from functools import lru_cache
def can0(n,s0):
 M=[[0]*n for _ in range(n)]
 for (i,j),k in zip(edges(n),s0):M[i][j]=M[j][i]=k
 groups=defaultdict(list)
 for i,row in enumerate(M):groups[tuple(sorted(row))].append(i)
 return min(tuple(M[p[i]][p[j]]for i,j in edges(n))for w in product(*(permutations(g)for _,g in sorted(groups.items())))for p in [[i for gg in w for i in gg]])
can0=lru_cache(None)(can0)

def fn():
    points=[p for p in product(range(7),repeat=4)if cell(p,p)==6]
    v0=(0,0,0,3);P=[v0]+[v for v in points if cell(v0,v) in (0,3,5)]
    assert len(points)==350 and len(P)==155
    A=[sum(1<<j for j,y in enumerate(P) if cell(x,y) in (0,3,5)) for x in P]
    red=[sum(1<<j for j,y in enumerate(P) if cell(x,y)==5) for x in P]
    T=defaultdict(set);cnt=Counter()
    def search(s,avail):
        n=len(s);cnt[n]+=1
        if n>=3:
            pattern=tuple({0:-3,3:3,5:7}[cell(P[s[i]],P[s[j]])] for i,j in edges(n))
            T[n].add(can0(n,pattern))
        S=sum(1<<j for j in s)
        while avail:
            z=avail&-avail;avail^=z;i=z.bit_length()-1
            R=S&red[i]
            if R.bit_count()<=2 and all(not(R>>j&1)or (S&red[j])==(R^(1<<j)) for j in s):
                search(s+[i],avail&A[i])
    search([0],(1<<len(P))-2)
    assert cnt=={1:1,2:154,3:3528,4:15960,5:15120,6:1680}
    print('FN finite populations',dict(sorted(cnt.items())))
    for n,want in [(3,{0:4,1:6,3:1}),(4,{0:5,1:12,2:5}),(5,{0:1,1:2,2:3}),(6,{0:1})]:
        lifted=set()
        for ty in T[n]:
            reds=[k for k,w in enumerate(ty) if w==7]
            for signs in product((-7,7),repeat=len(reds)):
                L=list(ty)
                for k,t in zip(reds,signs):L[k]=t
                lifted.add(can0(n,tuple(L)))
        keep=[L for L in lifted if physical(n,L,11)]
        counts=Counter(sum(abs(t)==7 for t in L) for L in keep)
        print('FN',n,'residue, signed, retained',len(T[n]),len(lifted),dict(sorted(counts.items())))
        assert (len(T[n]),len(lifted))=={3:(8,14),4:(19,42),5:(11,37),6:(3,11)}[n]
        assert counts==want
if __name__=='__main__':
    fd();fn();print('PASS')
