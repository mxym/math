from fractions import Fraction as Q
from math import isqrt
from itertools import combinations_with_replacement
import numpy as np
S=10**5
for d in (18,20):
    co=[]
    for j in range(d+1):
        if j==d:
            co.append(S//2)
            continue
        x=Q(22*j,21*d)
        lo=1-x*x/2+x**4/24-x**6/720
        co.append(int(S*lo))
    sq=[isqrt(v*S*S//d) for v in range(2*d+1)]
    cells=[]
    for i in range(d):
        for j in range(min(d-1,d-i)+1):
            a,b,c=sq[d+i],sq[d+j],sq[max(0,d-i-j-2)]
            for u in range(d):
                for v in range(d):
                    if 2*(a*co[u+1]+b*co[v+1])<=3*S*S:
                        cells.append((a,b,c,u,v))
    alive=0
    A,B,C,U,V=np.asarray(cells,dtype=np.int64).T
    CO=np.asarray(co,dtype=np.int64)
    for i,(a,b,c,u,v) in enumerate(cells):
        k=np.minimum(d,np.minimum(u+U[i:]+2,2*d-u-U[i:]))
        l=np.minimum(d,np.minimum(v+V[i:]+2,2*d-v-V[i:]))
        alive+=int(np.count_nonzero(2*(a*A[i:]*CO[k]+b*B[i:]*CO[l]+S*c*C[i:])<=3*S**3))
    print(d,len(cells),alive,flush=True)
    assert alive==0
