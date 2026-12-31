"""Six-clique attachments and recurrence using the preceding satellite test."""
from math import comb
from itertools import permutations,combinations_with_replacement
if not __debug__:raise RuntimeError("enable assertions")
def tau(n,b):
    q,r=divmod(n,b)
    return b*comb(q,2)+q*r
def col(i,j):
    return [2 if k==i else -1 if k==j else 4 for k in range(6)]
def ip(a,b):
    return (5*sum(x*y for x,y in zip(a,b))-sum(a)*sum(b))%7
V=list(permutations(range(6),2))
for i,j in V:
    for k,l in V:
        z=ip(col(i,j),col(k,l))
        assert z==(0 if (i,j)==(k,l) else 4 if (i,j)==(l,k) else
                   1 if i==k or j==l else 3 if i==l or j==k else 2)
assert [2*b+(6-2*b)**2//4 for b in range(4)]==[9,6,5,6]
# At most three two-cycles; none if t>=7.
def lost(t):
    return comb(t,2)-max(b for b in range(4)if 2*b<=t<=2*b+(6-2*b)**2//4)
def test(n,b):
 # all degrees >= n-b. True if forces K333
 if n-b<=n//2:return False
 for x in combinations_with_replacement(range(max(1,n-2*b),b+1),3):
    r=n-sum(x)
    if not 0<=r<=3*b-n:continue
    if not any(u>=3 and v>=3+2*(b-u) and w>=3+2*(b-u)+2*(b-v) for u,v,w in permutations(x)):
        return False
 return True
def cut(n):
 for b in range((n+2)//3,n+2):
    if not test(n,b):return b-1
c=[];d=[];e=[];f=[0]
def req(n,k,low,tmax,q,score):
    r=n-k
    if r<0:return comb(n,2)+1
    z=comb(n,2)+1
    for t in range(min(tmax,r)+1):
        degt=(k*(k-1)+(k-low)*r+t)//k
        if t:degt=min(degt,r-t+k-low+1+2*(comb(t,2)-score(t))//t)
        v=max(low*r-t+max(q[r],score(t)),q[n-1]+n-1-degt)
        z=min(z,v)
    return z
for n in range(55):
    if n:f.append(max(tau(n,3),f[n-1]+cut(n)))
    c.append(min(f[n],req(n,4,2,20,c,lambda t:comb(max(0,t-3),2))))
    d.append(min(c[n],req(n,5,2,5,d,lambda t:tau(t,2))))
    e.append(min(d[n],req(n,6,3,9,e,lost)))
    assert e[n]>=tau(n,3)-10
    if n>=39:assert e[n]>=tau(n,3)
    if n>=40:assert e[n]>tau(n,3)
assert [e[n]for n in (12,19,30,39,40,42,47,50,54)]==[12,42,128,234,248,276,355,408,483]
print("Size, K4-free, K5-free, K6-free, unrestricted, balanced three-part cost")
for n in range(55):print(n, f[n],c[n],d[n],e[n],tau(n,3))
print("PASS: 900 arc products, through n=54; three-part count attained as a lower bound by 39, strict from 40")
