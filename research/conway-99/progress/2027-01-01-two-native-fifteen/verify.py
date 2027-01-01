from math import comb
def minsq(M,L):
    q,r=divmod(M,L);return (L-r)*q*q+r*(q+1)**2
def universe(n,i):
    U=55+i;a=14*i;aa=a+2*i*(i-1);det=U*aa-a*a
    assert det>0
    def bil(m,x,m1,x1):
        return aa*m*m1-a*(x*m1+x1*m)+U*x*x1
    kcap = 2 if n>=16 else 3
    checked=0;postpsd=[];final=[]
    for s in range(min(2*n,i*kcap)+1):
        if 2*n-s>kcap*(22-i):continue
        K=10*n+s;W=15*n;X=2*n*i+2*s;Y=3*(n*i-s)
        pinned=minsq(s,i)+2*minsq(2*n-s,22-i)
        p=comb(n,2)
        for h in range(3*n//2+1):
            for b in range(n-11,p-h+1):
                checked+=1
                kk=14*n+2*(p+b+3*h)-pinned
                ww=15*n+6*p-2*b+4*h
                kw=6*p-2*b-2*h
                A=det*kk-bil(K,X,K,X);D=det*ww-bil(W,Y,W,Y);B=det*kw-bil(K,X,W,Y)
                if min(A,D)<0 or A*D < B**2:continue
                postpsd.append((s,h,b))
                if i==1:
                    if any(u*u*kk+2*u*v*kw+v*v*ww<minsq(u*X+v*Y,14)+minsq(u*(K-X)+v*(W-Y),42) for u,v in ((1,0),(0,1),(1,2))):continue
                final.append((s,h,b))
    return checked,postpsd,final
for n,i in ((16,1),(16,8),(15,1),(15,8)):
    cells,stage,tail=universe(n,i)
    print(n,i,cells,len(stage),len(tail),sorted({x for x,h,b in tail}))
    if n==16 or i==1:assert not tail
    else:assert sorted({x for x,h,b in tail})==list(range(5))
def price(j,f):return 13929579*j-6954955+748548+29806*(54-f)
assert (price(1,22),price(2,15))==(8676964,22815185)
assert [(price(j,f)+6507)//6508 for j,f in ((1,22),(2,15))]==[1334,3506]
print("PASS J>=2 implies F<=15; F=15 requires intersection eight, with at most four support incidences there.")
