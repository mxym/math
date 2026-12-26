"""Zhang, Yongxian. No inputs or nonstandard dependencies."""
from collections import Counter
from itertools import permutations, combinations
from math import comb, prod

C=((2,0,4,4),(0,2,4,-4),(4,4,2,0),(4,-4,0,2))
def minor(m,I):
    # D=diag(m); 14I+CD is diagonally similar to the symmetric mean Gram.
    M=[[14*(i==j)+C[i][j]*m[j] for j in I] for i in I]
    n=len(I)
    return sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(n),2)) *
        prod(M[i][p[i]] for i in range(n)) for p in permutations(range(n)))

counts=Counter(); exceptions=Counter(); charts=0
for a in range(45):
    for b in range(45-a):
        for c in range(45-a-b):
            m=(a,b,c,44-a-b-c); charts+=1
            I=tuple(i for i in range(4) if m[i]); k=len(I)
            # All principal minors, no pivot or nonsingularity presumption.
            minors=[minor(m,J) for t in range(1,k+1) for J in combinations(I,t)]
            if min(minors)<0: continue
            DD=14**(44-k)*minors[-1]; assert DD>0, ('singular-PSD',m)
            one=a+b in (0,44)
            counts[one,DD%9]+=1
            if DD%9==0:
                assert one
                x,y=sorted((a,b) if a+b else (c,m[3]))
                exceptions[x,y]+=1
assert charts==comb(47,3)==16215
assert counts=={(False,1):8,(False,3):176,(False,4):94,(False,6):8,
                (True,0):20,(True,3):20,(True,6):20,(True,7):30}
assert exceptions=={(2,42):4,(6,38):4,(11,33):4,(15,29):4,(20,24):4}
for m,n in exceptions:
    rows=[]
    for s in range(m+1):
        for t in range(n+1):
            den=9*(m+7)*(n+7)
            h,r=divmod(56*(m+7)*(n+7)+9*(s*s*(n+7)+t*t*(m+7)),den)
            if r or (h-s-t)%2 or not s+t<=h<=m-(m-s)%2+n-(n-t)%2: continue
            rows.append((s,t,h))
    assert rows==([(0,8,8),(0,28,28)] if m==15 else [])
assert 15*(14+2*15)==660
print('PASS: 16215 labelled charts; 376 PSD, 0 singular; 20 pass determinant-9; no realizable 44.')
