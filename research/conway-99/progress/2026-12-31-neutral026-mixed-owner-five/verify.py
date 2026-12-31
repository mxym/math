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
def phys(n,ty):
    l=n+2; G=[[0]*l for _ in range(l)]
    for i,row in enumerate([[26,12]+[13]*n,[12,16]+[6]*n]):
        for j,x in enumerate(row):G[i][j]=G[j][i]=x
    for i in range(2,l):G[i][i]=18
    for (i,j),s in zip(edges(n),ty):G[i+2][j+2]=G[j+2][i+2]=(13+s)//2
    def inner(x,y):return sum(a*sum(b*c for b,c in zip(row,y)) for a,row in zip(x,G))
    sixteen=[]
    for w in product((-1,0,1),repeat=n+1):
        b=-(sum(v*q for v,q in zip(w,G[0][1:]))//26)
        for h in range(b-2,b+2):
            v=(h,)+w
            norm=inner(v,v)
            if 0<norm<14 or norm==24:return 'short'
            if norm==16:sixteen.append(v)
    if any(abs(inner(x,y)) not in (0,1,2,16) for x,y in combinations(sixteen,2)):
        return 'angle'
    return 'keep'

if __name__=='__main__':
  counts=[scan(c) for c in (1,2,3)]
  assert max(counts[0])==5
  for n in (3,4,5):
    live=[a for a in sorted(codes[n]) if phys(n,a)=='keep']
    print(n, 'signed Gram types',len(codes[n]),'surviving red-edge counts',
          sorted(Counter(sum(abs(x)==7 for x in a) for a in live).items()))
    if n==5: assert live==[(3,)*10]
    if n in (3,4): assert max(sum(abs(x)==7 for x in a) for a in live)==n//2
  print('PASS')
