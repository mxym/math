from fractions import Fraction as F
from math import comb

def K(n,j,t):
    return sum((-1)**i*comb(t,i)*comb(n-t,j-i)
               for i in range(max(0,t+j-n),min(j,t)+1))

# Row ordering: A_total, total weight, (optional dual_B2=0),
# then -sum(A_w K_j(w)) <= binom(n,j), j=2,...,n.
cases=[
 (17,6,False,None,{0:'-1',1:'-13/128',14:'27/512',15:'153/512',16:'1'}),
 (18,6,False,36,{0:'-84',2:'4',17:'48'}),
 (19,6,False,80,{0:'-46',18:'44'}),
 (18,7,False,None,{0:'-1',1:'-26/393',15:'19/262',16:'133/393',17:'1'}),
 (19,7,False,10,{0:'-74',2:'14',18:'58'}),
 (20,7,False,52,{0:'-32',2:'8',19:'42'}),
 (21,7,True,14,{3:'5/3',21:'16/3'}),
]
for n,k,simple,upper,sparse in cases:
    N=1<<k; V=list(range(8,n+1,2)); rows=[[1]*len(V),V]; rhs=[N-1,n*N//2]
    if simple:
        rows.append([K(n,2,w) for w in V]);rhs.append(-comb(n,2))
    eq=len(rows)
    for j in range(2,n+1):
        rows.append([-K(n,j,w) for w in V]);rhs.append(comb(n,j))
    y=[F(sparse.get(i,'0')) for i in range(len(rows))]
    assert all(y[i]>=0 for i in range(eq,len(rows))) and max(sparse)<len(rows)
    obj={} if upper is None else ({3:1} if simple else {2:8,3:6})
    for a,w in enumerate(V):
        assert sum(z*r[a] for z,r in zip(y,rows))>=sum(v*K(n,j,w) for j,v in obj.items())
    value=(sum(z*b for z,b in zip(y,rhs))+sum(v*comb(n,j) for j,v in obj.items()))/N
    if upper is None:assert value<0
    elif simple:assert value==14
    else:assert value==upper<2*n*(22-n)
    print(n,k,'strict infeasible' if upper is None else ('dual stock cap',value))
assert all(sum((8+(1<<i)-1)//(1<<i)for i in range(k))==m for k,m in [(6,17),(7,18)])
assert not any(3*j>=42+2*19 and 3*j<=84 and (294-3*j)%4==0 for j in range(29))
print('PASS binary physical 6-space support >=20, 7-space >=21; 21 sites have at most 18 edges')
