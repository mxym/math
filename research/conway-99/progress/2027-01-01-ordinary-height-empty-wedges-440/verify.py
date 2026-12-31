"""Integer-only check of the 99-station transfer bounds."""
from math import comb
if not __debug__:raise RuntimeError("keep assertions enabled")
CAP=(0,0,0,0,1,0,3,6,8,11,15,19,23,23,23)

# Each row has alpha, beta, gamma, lambda, mu.
# All five coefficients scaled by 1,000.
prices={
4:[(1037340,6904990,0,0,0),
   (1035979,6775010,66010,4600943,0),
   (1028442,6055221,361779,5456216,1403105),
   (1020745,5759372,365628,5435048,1383862),
   (1012882,5755441,369559,5413425,1276374),
   (713778,5605889,519111,4590889,373111)],
3:[(1026755,6920867,0,0,0),
   (1025299,6780351,71351,5596871,0),
   (1017729,6049865,367135,6444484,867458),
   (1010000,5754000,371000,6415500,852000),
   (1002106,5750053,374947,6385899,752423),
   (741231,5619615,505385,5407615,50539)]
}

def states(n):
    for k,mx in enumerate(CAP):
        for m in range(int(k>0),mx+1):
            empty=int(m==0)
            for j in range(max(0,k-7),k//2+1):
                if k==12 and j==6 and m>=21:continue
                r=14-k
                top=min(comb(k,2)-j-m,84-2*m-comb(r,2)+7-k+j)
                for b in range(min(n-empty,r)+1):
                    for s in range(m,min(top,84-n+b+empty-2*m)+1):
                        P=max(5*m*a-comb(a+1,2)*s for a in range(6))
                        if (m,k)==(23,12):P=max(P,125)
                        C=19012*k+292*P-13133*m
                        yield m,k,j,b,s,C

def check(g,n):
    a,e,t,l,u=prices[g][n]
    assert a>=0 and e>=0 and t>=0
    mn=[10**15,10**15]
    for m,k,j,b,s,C in states(n):
        r=14-k
        d=r-b
        p=min(7-k+j,d//2)
        z=(84-m-s)//2
        V=g*(comb(d,2)-p)+12*p
        A=max(0,s+2*m-comb(k,2)+j)
        L=b*k-max(0,b-2*(7-k+j))
        assert L>=0
        F4=4*(A-min(3*z,9*d,V))-2*m-3*min(L,A) if m else 0
        H=int(k==12 and j==5 and 84-s-2*m==n-b)
        J=2*H-b*d
        K=b*(b-1)+b*(m==0)
        y=4000*C+a*F4+4*(-e*(m%2==0)+t*J+l*b+u*K)
        mn[m==0]=min(mn[m==0],y)
    bill=(99-n)*mn[0]+n*mn[1]+4*(9*e-14*n*l-2*n*(n-1)*u)
    return (bill+3999)//4000

cost6=min(C+1752*b for m,k,j,b,s,C in states(6) if m)
print("cost6",cost6)
for g in [4,3]:
    values=[check(g,n)for n in range(6)]
    values+= [min((99-n)*cost6-1752*14*n for n in range(6,100))]
    print(g,values)
    C=1049215+900172+292*1386+(min(values)+3)//4
    print('constant',C)
    def mn(n):
        for f in range(46):
            p=comb(f,2)
            for h in range(min(p,4*f)+1):
                yield max(0,2*h,f*(f-43)+4*h,p-14*f+h,
                    (11*f*f-347*f+30*h+17)//18,
                    (C+292*(p-h)-18600*f-30223*n+2398)//2399),f,h
    if g==3:
        assert C==1614634
        assert min(mn(0))[0]==440
        print('N=0: T >= 440')
    else:
        assert C==1600825
        best=[min(mn(n))[0] for n in range(50)]
        vals=[min(t+k*n for n,t in enumerate(best)) for k in (10,11,12)]
        assert vals==[391,422,435] and 50*10>=max(vals)
        print("unrestricted, T+kN, k=10,11,12:",vals)
        # T=0 implies a=h=0, so F<=8.
        bound=min((C+292*comb(f,2)-18600*f+30222)//30223 for f in range(9))
        assert bound==49
        print('T=0: N >=',bound)
print('PASS')

