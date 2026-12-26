"""Exact rank-38 reciprocal 024: 48 shape classes, restored empty-shape and triangle charges."""
from itertools import combinations, product

side=[(tuple(I),k) for I in combinations(range(4),2) for k in range(4)]
shapes=[(s,I,k) for s in range(2) for I,k in side]
def H(x,y):
    s,I,k=x; t,J,l=y
    return len(set(I)&set(J))+(k==l)-1 if s==t else (l in I)+(k in J)-1
def components(x):
    s,I,k=x
    a=[int(i in I) for i in range(4)]; b=[int(i==k) for i in range(4)]
    return (a,b) if s==0 else (b,a)
def tet2(a,b):
    return 28*sum(x*y for x,y in zip(a,b))-7*sum(a)*sum(b)
def prod2(x,y):
    a,b=components(x); d,e=components(y)
    return 3*int(x[0]==y[0])+tet2(a,d)+tet2(b,e)
for x,y in product(shapes,repeat=2):
    assert H(x,y)==H(y,x)
    assert prod2(x,y)==28*H(x,y)-4*int(x[0]==y[0])
    assert (H(x,y)==2)==(x==y)
    if x==y: assert prod2(x,y)==52
# Same class may occur twice with opposite sign. A signed triangle among the classes would be
# detected by the (unchanged) product of the three coefficients; a −2 pair is antipodal.
for x,y,z in combinations(shapes,3):
    assert H(x,y)*H(y,z)*H(z,x)!=-1
assert all(d*d>=17*d-72 for d in range(15))
assert all(d*d>=10*d-24 for d in range(0,15,2))
assert 14*48+2*48*47==5184
assert 10*(14*48)-72*48-24*51==2040
eligible=[]
for c in range(25):
    for f in range(337):
        I=384-2*c+2*f
        if I<=392 and 3*f>=I-336:
            eligible.append((c,f))
assert min(c for c,f in eligible)==15
assert all(m*(m-1)//2 <= m+2*__import__('math').comb(m,4) for m in range(6))
print('PASS all 48^2 Gram evaluations; triangle-free including sign switches, restored 15 independent true 026 shapes; one-way inventory for T<=14.')
