from itertools import product
rows=[]
for D,E in product(range(22),range(15)):
    C=42-2*D-3*E
    if C<0: continue
    n=99-C-D-E
    for B in range(n+1):
        A=n-B
        if 3*A+5*B+4*C+E!=357: continue
        n4,n2=A+C,B+D+E
        if A and n4-1>51 or C and n4-1>74: continue
        if D and n2-1>26 or E and n2-1>59: continue
        rows.append((A,B,C,D,E))
assert sorted(rows)==[(41,44,0,0,14),(42,39,6,0,12)]
print(*sorted(rows),sep='\n')
