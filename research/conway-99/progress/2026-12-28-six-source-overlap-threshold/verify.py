from math import comb,ceil
def c(a,j):return comb(a,j) if a>=j else 0
def ok(m,h,k):
    X=max(0,4*m-(k-1)*(14-h))
    if X>m*min(4,h):return False
    a,l=divmod(X,max(1,m));b=max(0,h-7);p=c(h,2)-b;t=c(h,3)-b*(h-2)
    def lo(j):return (m-l)*c(a,j)+l*c(a+1,j)
    return lo(2)<=4*p+min(p,h) and lo(3)<=t
def ceilrat(n,d):return -((-n)//d)
for k,missing,rows in [(6,20,[0]*18+[1,1,1,1,3,3]),(7,22,None)]:
    vals=[min(h for h in range(15) if ok(m,h,k)) for m in range(24)]
    if rows is not None:assert vals==rows,(k,vals)
    assert max(m-h for m,h in enumerate(vals))==missing
    constant=16417+11*101-4*2772-4*99*missing
    assert constant=={6:-1480,7:-2272}[k]
    minima=[max(0,ceilrat(constant+498*S,8)) for S in range(6)]
    assert minima==({6:[0,0,0,2,64,127],7:[0,0,0,0,0,28]}[k])
    print('PASS',k,vals,constant,minima)

