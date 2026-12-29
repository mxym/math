from math import comb
from itertools import product
def bal(n,x):q,r=divmod(x,n);return (n-r)*comb(q,2)+r*comb(q+1,2)
def pop(a,r):
 # (n,b,d,d_p,D_H) support-group row. Refine memberships when necessary.
 t=[(1,1,-1,3,-2),(1,1,0,0,-2),(2,-1,1,-1,3),
    (2,-1,-1,-1,-1),(2,-1,-1,0,-1), # leaves
    (4,-1,0,-1,0),(6,0,0,-1,0), # p wing
    (a,-1,-1,0,0),(4-a,-1,0,0,0),(4-a,0,-1,0,0),(2+a,0,0,0,0), # q wing
    (10,0,-1,0,-1),(10,0,0,0,-1), # two h,z wings
    (r,-1,-1,0,0),(10-r,-1,0,0,0),(5-r,0,-1,0,0),(36+r,0,0,0,0)]
 assert sum(n for n,*_ in t)==99
 R=[(n,sp-b+d)for n,b,d,sp,sh in t];S=[(n,sh+b-d)for n,b,d,sp,sh in t]
 assert all(-1<=x<=1 for rows in (R,S)for n,x in rows if n)
 for rows,charge,norm in ((R,1,45-2*(a+r)),(S,2,44-2*(a+r))):
  assert sum(n*x for n,x in rows)==-11*charge and sum(n*x*x for n,x in rows)==norm
 if a+r==9:assert sum(n for n,b,d,sp,sh in t if d==sh+b-d==-1)==4
cases=[]
for a,r in product(range(5),range(6)):
 pop(a,r)
 if a+r<=6 and bal(6,2*r)+bal(2+a,2*r)+2*bal(5,2*r)+bal(36+r,6*r)<=2*comb(r,2):cases.append((a,r))
assert max(r for a,r in cases)==4 and [(a,r)for a,r in cases if r==4]==[(2,4)]
for a,c,b,d in product(range(5),range(5),range(2),range(2)):
 S=comb(a,2)+comb(c,2);D=b*d;M=a*d+b*c;k=a+b+c+d
 assert k-3<=S+D and 2*(k-3)<=2*S+M
 if a<=1 and c<=1 and k==4:assert M==2 and D==1 and a*b+c*d==2
for N,g,p in [(500,7944,1707),(550,7660,1423)]:
 assert (104910812-55344*N+9722)//9723==g and g-6237==p
print('PASS 30 literal assignments; surviving (a,4)=(2,4); 100 square populations; both cumulative thresholds')
