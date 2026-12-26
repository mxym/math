from itertools import product,combinations
for d in (0,1,2):
    t=26-4*d
    ell=(46-t)//4
    assert t+4*ell==46 and 4*d+t==26
    splits=[(a,ell-a) for a in range(ell+1) if 0<=a<=3 and 0<=ell-a<=3]
    assert splits==[[(2,3),(3,2)],[(3,3)],[]][d]
assert 46+2*4**2-7*4-44==6<8
edges=list(combinations(range(4),2))
unbalanced=0
for signs in product((-1,1),repeat=len(edges)):
    D=dict(zip(edges,signs))
    if any(D[i,j]*D[j,k]*D[i,k]>0 for i,j,k in combinations(range(4),3)):continue
    w=[1]+[-D[0,i] for i in (1,2,3)]
    assert all(w[i]*w[j]*D[i,j]==-1 for i,j in edges)
    unbalanced+=1
assert unbalanced==8 and (4*46-12*14)==4*4
for n in range(4): assert n*(n-1)<=2*n<=6
print('PASS all 3 raw types, 64 signed K4s, and all 4 active multiplicities on T=0')
