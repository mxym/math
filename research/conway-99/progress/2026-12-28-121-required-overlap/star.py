from math import comb,ceil
def c(a,j):return comb(a,j) if a>=j else 0
def ok(m,h,k):
    X=max(0,4*m-(k-1)*(14-h))
    if X>m*min(4,h):return False
    a,l=divmod(X,max(1,m));b=max(0,h-7);p=c(h,2)-b;t=c(h,3)-b*(h-2)
    def lo(j):return (m-l)*c(a,j)+l*c(a+1,j)
    return lo(2)<=4*p+min(p,h) and lo(3)<=t
for k,price,n in ((2,13,163),(3,14,113),(4,16,14)):
    mx=max(m-h for m in range(24)for h in range(15)if ok(m,h,k))
    assert mx==price and (4384-2772-99*mx+1)//2==n
    print('PASS multiplicity',k,': h>=m-',mx,'double edges>=',n)

