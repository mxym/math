"""Exact 42-site gluing check. Python 3.10+, no dependencies."""
from itertools import combinations,product
from local import local

def bitset(points):
    return sum(1 << x for x in points)

def add(A,v,w):
    A[v] |= 1 << w
    A[w] |= 1 << v

pairs=list(combinations(range(3),2))
def site(i,j):
    if j<12:return 12*i+j
    k=[k for k in range(3) if k!=i][(j-12)//2]
    return 36+2*pairs.index(tuple(sorted((i,k))))+(j%2)

def layer(i,js):
    return bitset(site(i,j) for j in js)
G=0; GP=0
F=[]
for i in range(3):
    G |= layer(i,[0,1,2,3,8,9,10,11,12,13,14,15])
    GP |= layer(i,[0,1,8,9,12,14])
    F.append((layer(i,[0,1,6,7,10,11,13,15]),layer(i,[2,3,4,5,8,9,12,14])))
def possible(A):
    for u,nb in enumerate(A):
        if nb.bit_count()>14 or (nb&G).bit_count()>8:return False
        if (G>>u)&1 and (nb&G&(GP if ((GP>>u)&1) else ~GP)).bit_count()>2:return False
        for v in range(u):
            if (nb&A[v]).bit_count()>2-((nb>>v)&1):return False
    return True

counts=[0]*5
single=[0]*5
def single_steps(A,t):
    single[t]+=1
    if t==4:return
    # Two individual g-positive sites of the first layer, each considered
    # against the two other root groups; no other unknown single-site
    # adjacencies are imposed.
    node=8+t//2
    j=1+t%2
    for k in (2,3):
        B=A[:];add(B,node,site(j,k))
        if possible(B):single_steps(B,t+1)

def double_steps(A,t):
    if t<6:
        v=36+t
        k,=set(range(3)).difference(pairs[t//2])
        for b in (0,1):
            B=A[:];add(B,v,site(k,(0 if t%2 else 2)+b))
            if possible(B):double_steps(B,t+1)
        return
    counts[3]+=1
    for v in range(36,42):
        assert (A[v]&G).bit_count()==8
        k,=set(range(3)).difference(pairs[(v-36)//2])
        a,b=F[k]
        # No further signed neighbors in G, and no hat-neighbors
        # anywhere: an outside site has equal counts in the 016.
        if (A[v]&a).bit_count()!=(A[v]&b).bit_count():return
    counts[4]+=1
    single_steps(A,0)

def main():
    C,raw=local()
    for ws in product(C,repeat=3):
        A=[0]*42
        for i,w in enumerate(ws):
            for x,y in combinations(range(16),2):
                if (w[x]>>y)&1:add(A,site(i,x),site(i,y))
        counts[0]+=1
        if not possible(A):continue
        counts[1]+=1
        for bits in range(64):
            B=A[:]
            for e,(i,j) in enumerate(pairs):
                for s,b in product(range(2),repeat=2):
                    target=b^((bits>>(2*e+s))&1)
                    add(B,site(i,2*s+b),site(j,2*(1-s)+target))
            if possible(B):
                counts[2]+=1
                double_steps(B,0)
    assert counts==[27,15,15,186,2] and single==[2,1,1,1,0]
    print('PASS: local labelings',raw,'canonical decks',len(C),
          'triple stages',*counts,'single-site stages',*single)
if __name__=='__main__':main()
