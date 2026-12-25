from itertools import product,combinations
from math import comb
f=lambda a,n:n>=([0,23,28,33,46][abs(a)]) and not (a==0 and (0<n<22 or n==24)) and not (abs(a)==1 and n in (21,25,27))
circle=[(u,v)for u,v in product(range(7),repeat=2) if (u*u+v*v)%7==1]
leaves=[(u,v)for u,v in circle if u==2]
assert len(circle)==8 and leaves==[(2,2),(2,5)]
for u,v in product(leaves,repeat=2):
    vals=[d for d in range(-9,10)if (sum(x*y for x,y in zip(u,v))-d)%7==0]
    allowed=[d for d in vals if f(0,30+2*d)]
    assert allowed==([1,8] if u==v else [0,7])
for n in [30,32]:
    assert not any(f(-1,n+23-14*j) for j in range(2,8))
for d in [0,1,7,8]:
    for c,l,o in product(range(10),range(14),range(14)):
        if d!=c+l-o:continue
        if d in (0,1):
            if l==0:assert o==c-d
        if d==7 or d==8:
            if o==0:assert l==d-c
            if d==8 and o==1:assert l==9-c
nk=lambda m,n,k,H: 22*m+2*(comb(n,2)+comb(m-n,2))+14*H+22*k*k-18*m*k
assert max(nk(7,n,3,0) for n in range(8))==16 and 9*7-22*3==-3
assert [nk(6,n,2,0)for n in range(4)]==[34,24,18,16]
assert nk(6,0,3,0)==36
assert [a for a in range(7) if abs(a-2)<=2 and abs(a-3)<=2]==[1,2,3,4]
assert 34+36-2*28==14 and not f(-2,14)
assert 34+50-2*28==28
assert 28+23-2*(14+4)==15 and 28+23+2*(-14+4)==31
# +2 actually yields 15 (stronger than missing 121); both sides fail.
assert not f(1,15) and not f(3,31)
poss=[]
for r in product(range(1,5),repeat=4):
    D=[i for i in range(4) if r[i]==4]
    if any((i^1) in D for i in D):continue
    if len(D)>=2 and any(r[i^1]>2 for i in D):continue
    poss.append(sum(r))
assert max(poss)==13
out={}
for nminus in range(7):
    T=6-2*nminus
    out[T]=max(sum(P)for P in product((12,13,14),repeat=6)
               if 2*sum(P)-102+3*abs(T)<=62) if 144-102+3*abs(T)<=62 else None
    assert out[T] == 82-3*abs(T)//2
assert out=={6:73,4:76,2:79,0:82,-2:79,-4:76,-6:73}
assert (6*14>82 and 5*14+13>82 and 5*14+12==82)
print('PASS: actual two-direction star; low sixth leaf / high seventh leaf; sharp-to-this-budget projected sums by sign',out)
