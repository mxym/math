"""Exact certificate: no three compatible norm-18 flags at a positive-charge 226 mark."""
from functools import lru_cache
from itertools import combinations

# (membership bits of the three cocliques, g sign, cardinality).
C = [(0,1,2),(0,0,52),(1,0,7),(1,-1,2),(2,0,7),(2,-1,2),
     (3,-1,5),(4,0,7),(4,-1,2),(5,-1,5),(6,-1,5),(7,-1,3)]
N = len(C)
mask, sign, sz = [list(x) for x in zip(*C)]
F = [[sign[j] + ((mask[j] >> i) & 1) for j in range(N)] for i in range(3)]
allowed = [[not (mask[i]&mask[j]) and
            not any(f[i]*f[j]==1 for f in F) for j in range(N)] for i in range(N)]

@lru_cache(None)
def matched(row):
    i = next((j for j,v in enumerate(row) if v), None)
    if i is None: return True
    a=list(row); a[i]-=1
    for j,v in enumerate(a):
        if v and allowed[i][j]:
            a[j]-=1
            if matched(tuple(a)): return True
            a[j]+=1
    return False

def stars(u):
    order=[j for j in range(N) if allowed[u][j]]
    order.sort(key=lambda j:(-mask[j].bit_count(),-abs(sign[j])))
    row=[0]*N
    def visit(d,rem,T,G):
        if d==len(order):
            if rem==0 and not any(T) and G==0 and matched(tuple(row)):
                yield tuple(row)
            return
        i=order[d]
        high=min(rem,sz[i]-(i==u),min((T[k] for k in range(3) if mask[i]>>k&1),default=14))
        for v in range(high+1):
            r=rem-v
            t=[x-v*((mask[i]>>k)&1) for k,x in enumerate(T)]
            g=G-v*sign[i]
            if max(t)>r or abs(g)>r: continue
            row[i]=v
            yield from visit(d+1,r,t,g)
        row[i]=0
    yield from visit(0,14,[0 if mask[u]>>i&1 else 4 for i in range(3)],-4-4*sign[u])

# Rows: cell mass; oriented cross-cell edge balance; symmetric two-step equation.
keys=[(0,i,0) for i in range(N)]+[(1,i,j) for i,j in combinations(range(N),2)]+[
     (2,i,j) for i in range(N) for j in range(i,N)]
weights={0:80,1:90,2:272,3:28,4:272,5:28,6:188,7:272,8:28,9:188,10:188,11:504,
 12:-42,23:-126,25:-126,27:40,28:-126,30:40,31:40,78:246,79:-42,80:20,81:242,
 82:20,83:242,85:20,86:242,89:-486,90:-6,91:-50,92:6,93:-50,94:6,95:-10,
 96:-50,97:6,98:-10,99:-10,100:132,101:142,103:-68,106:-68,109:242,111:244,
 113:6,116:6,118:-242,119:-94,120:142,123:-68,125:242,128:244,131:6,132:-242,
 134:-94,136:242,137:-242,141:142,146:244,149:-94,155:-150}
def coeff(key,u,h):
    k,i,j=key
    if k==0: return int(u==i)
    if k==1: return (u==i)*h[j]-(u==j)*h[i]
    return 2*h[i]*h[j]+(u==i)*h[j]+(u==j)*h[i]
def target(key):
    k,i,j=key
    return sz[i] if k==0 else 0 if k==1 else 4*sz[i]*sz[j]+24*sz[i]*(i==j)
rhs=sum(w*target(keys[i]) for i,w in weights.items())
A=[sum(w*coeff(keys[i],u,h) for i,w in weights.items()) for u in range(N) for h in stars(u)]
assert (len(keys),len(A),min(A),max(A),rhs)==(156,726,0,16806,-3644)
print('rows, stars, coefficient range, target:',len(keys),len(A),min(A),max(A),rhs)
