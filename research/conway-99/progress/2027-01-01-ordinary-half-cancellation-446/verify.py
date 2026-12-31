"""Integer-only check of the 99-station transfer bounds."""
from math import comb
if not __debug__:raise RuntimeError("keep assertions enabled")
CAP=(0,0,0,0,1,0,3,6,8,11,15,19,23,23,23)

# For fixed gap and n: alpha, e, t, beta, l, u (scaled by 100).
prices={
4:[(93708,592127,0,52962,0,0),
   (93708,592127,0,52962,388071,0),
   (93708,592127,0,52962,388071,198962),
   (93708,592127,0,52962,388071,198962),
   (58400,583300,20075,0,253675,47450),
   (48460,554100,14911,0,238570,-14911)],
3:[(91655,591614,0,49882,0,0),
   (91655,591614,0,49882,512518,0),
   (91655,591614,0,49882,512518,129169),
   (91655,591614,0,49882,512518,129169),
   (91655,591614,36845,49882,549363,3314),
   (52967,554100,8149,0,342251,-61116)]}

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
    a,e,t,beta,l,u=prices[g][n]
    assert 0<=beta<=4*a and e>=0 and t>=0
    mn=[10**15,10**15]
    for m,k,j,b,s,C in states(n):
        r=14-k
        d=r-b
        B=comb(r,2)-(7-k+j)
        U=84-s-2*m
        H=max(0,B+n-b-U) if m else 0
        J=2*H-b*d
        K=b*(b-1)+b*(m==0)
        base=400*C+4*(-e*(m%2==0)+t*J+l*b+u*K)
        if m==0:
            mn[1]=min(mn[1],base)
            continue
        w=min(7-k+j,d//2)
        p=comb(d,2)-w
        A=max(0,s+2*m-comb(k,2)+j)
        if A>m+U-B:continue
        zmax=min((84-m-s)//2, m+U-B-A+(g-1)*p+12*w,
                 (m+U-B-A+12*d)//2)
        L=b*k-max(0,b-2*(7-k+j))
        assert L>=0
        A0=min(A,L)
        for z in range(zmax+1):
            I=min(4*z,d*z,12*d,z+g*p+12*w,2*z+min(B,comb(d,2)))
            y=base+4*a*(A-I-A0)+beta*(4*z-2*m+A0)
            mn[0]=min(mn[0],y)
    assert mn[0]<10**15 and (n==0 or mn[1]<10**15)
    bill=(99-n)*mn[0]+n*mn[1]+4*(9*e-14*n*l-2*n*(n-1)*u)
    return (bill+399)//400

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
    assert cost6==-29239
    if g==4:
        assert C==1614733
        best=[min(mn(n))[0] for n in range(50)]
        vals=[min(t+k*n for n,t in enumerate(best)) for k in (10,11,12)]
        assert vals==[395,427,440] and 50*10>=max(vals)
        bound=min((C+292*comb(f,2)-18600*f+30222)//30223 for f in range(9))
        assert bound==49
        print('T+10N, T+11N, T+12N:',vals,'T=0 requires N>=',bound)
    else:
        assert C==1629492 and min(mn(0))[0]==446
        print('N=0 requires T>=446')

print('PASS')

