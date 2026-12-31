import sys
from pathlib import Path
import hashlib,json
from math import gcd,lcm
from fractions import Fraction
from itertools import combinations
assert __debug__
base=Path(__file__).resolve().parent
src=Path(sys.argv[1]) if len(sys.argv)>1 else base.parent/'2026-12-31-native-disjoint-matched-cross'
assert hashlib.sha256((src/'verify.py').read_bytes()).hexdigest()=='1c743826a6451c09c08bb7d023be0b6515f2098d0a93f5806fa820906dbba455'
sys.path.insert(0,str(src.resolve()))
from verify import orbit,perms,trans,rank,q
from itertools import product
from collections import Counter
A=(195,165,90,60,60,90,165,195)
R=sorted(orbit(A));idx={x:i for i,x in enumerate(R)}
def move(r,p,b):
 return tuple(sum((r[i]>>j&1)<<s for s,j in enumerate(b)) for i in p)
def cache():
 shifts={}
 for i,r in enumerate(R):
  for j,p in enumerate(perms):
   for k,b in enumerate(perms):shifts[i,j,k]=idx[move(r,p,b)]
 return shifts
def cases():
 shifts=cache();stab=[(i,j)for i,j in product(range(48),repeat=2)if shifts[idx[A],i,j]==idx[A]]
 assert len(stab)==32
 todo=set(product(range(72),repeat=2))
 while todo:
  b,c=min(todo)
  inst={(shifts[b,i,k],shifts[c,j,k])for i,j in stab for k in range(48)}
  assert inst<=todo
  todo-=inst
  yield b,c,len(inst)
def matrix(a,b):
 array=[[0]*24 for i in range(24)]
 for i in range(24):
  for j in range(i+1,24):
   if i//8==j//8:w=i//4==j//4 or i%4==j%4
   else:w={(0,1):A,(0,2):R[a],(1,2):R[b]}[i//8,j//8][i%8]>>(j%8)&1
   array[i][j]=array[j][i]=int(w)
 return array
def kernel(H):
    Z=[list(map(Fraction,r)) for r in H]
    pivots=[]
    for j in range(24):
        h=len(pivots)
        i=next((i for i in range(h,24) if Z[i][j]),None)
        if i is None:continue
        Z[h],Z[i]=Z[i],Z[h]
        Z[h]=[t/Z[h][j] for t in Z[h]]
        for i in range(24):
            if i!=h and Z[i][j]:
                Z[i]=[u-Z[i][j]*v for u,v in zip(Z[i],Z[h])]
        pivots.append(j)
    assert len(pivots)==19
    for j in range(24):
        if j not in pivots:
            v=[Fraction(i==j) for i in range(24)]
            for r,k in enumerate(pivots):v[k]=-Z[r][j]
            den=lcm(*(x.denominator for x in v))
            v=[int(x*den) for x in v]
            assert all(sum(x*y for x,y in zip(r,v))==0 for r in H)
            yield v

def check(M,H,weights):
    words=list(q)
    masks=[a|(b<<8)|(c<<16) for a,b,c in product(words,repeat=3)]
    for u in kernel(H):
        # Dot each station row (9b-2) with this actual null direction.
        score=[[sum(u[8*i+j]*((w>>j)&1) for j in range(8))
                for w in range(256)] for i in range(3)]
        masks=[m for m in masks if 9*sum(s[(m>>(8*i))&255] for i,s in enumerate(score))==2*sum(u)]
    # A row descriptor (mask,value,sign,right hand side) contributes
    # sign times the indicator of exact agreement on the specified mask.
    eq=[(255<<(8*i),m<<(8*i),1,n) for i in range(3) for m,n in q.items()]
    for i,j in combinations(range(24),2):
        if i//8!=j//8:
            goal=(1<<i)|(1<<j)
            eq.append((goal,goal,1,8-7*M[i][j]))
    assert len(eq)==261
    rows=eq+[(m,v,-1,-b) for m,v,s,b in eq]
    for i,j,k in combinations(range(24),3):
        if i//8!=k//8 and not (M[i][j] or M[i][k] or M[j][k]):
            goal=(1<<i)|(1<<j)|(1<<k)
            rows.extend([(goal,goal,1,4),(goal,goal,-1,-3)])
    price=[0]*len(masks);cost=0
    for idx,t in weights:
        assert 0<=idx<len(rows) and type(t)==int and t>0
        mask,val,sign,rhs=rows[idx]
        for i,m in enumerate(masks):
            if (m&mask)==val:price[i]+=sign*t
        cost+=rhs*t
    assert min(price)>=0 and cost<0
    return len(masks),len(weights),-cost
def main():
    prices=json.loads((base/'prices.json').read_text())
    assert len(R)==72
    stats=Counter();covered=0
    for b,c,n in cases():
        covered+=n
        M=matrix(b,c)
        H=[[18*int(i==j)+4-9*w for i,w in enumerate(r)] for j,r in enumerate(M)]
        d=rank(H)
        stats[d]+=1
        if d!=-1:
            print(b,c,n,*check(M,H,prices.pop(f'{b}-{c}')),flush=True)
    assert not prices and stats=={-1:15,19:5} and covered==72**2
    print('PASS: 5184 ordered pairs; 20 orbits; 15 indefinite, five strict contradictions.')
if __name__=='__main__':main()
