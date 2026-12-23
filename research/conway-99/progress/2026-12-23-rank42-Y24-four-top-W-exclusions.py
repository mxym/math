"""Four top W exclusions from the actual-host price. No third-party dependencies."""
from fractions import Fraction as Q
from collections import Counter

def parts(s,k):
    if s==0: yield ()
    for a in range(1,min(s,k)+1):
        for tail in parts(s-a,a): yield (a,)+tail

def score(d,L):
    n=len(d)
    return 2*sum(x*x for x in d)+(2*L-5)*sum(d)-8*L*n-2*L*(L-2)*(L+2)**2

def verify(t,W):
    def f(d):return max(0,(84*d+36*(W+t)-22542+17)//18)
    m=max(d for d in range(51) if not f(d))
    c=3 if m==4 else 4
    assert all(f(d)>=c*max(0,d-m) for d in range(51))
    out={};pre=[];post=[]
    for R in range(0,2*(W-360-3*t)+1,2): # E>=0, E even
        e0=1339-2*W+3*t+R
        xmax=3*R//c
        if 51*m+xmax<2*e0:continue
        cnt=[0,0,0]
        for X in range(xmax+1):
            for xx in parts(X,50-m):
                if sum(f(m+x) for x in xx)>3*R:continue
                for Y in range(51*m+X-2*e0+1):
                    s=51*m+X-Y
                    if s%2:continue
                    if 38*R+56*(s//2-e0)>308298-500*W-797*t-17*(4-t):continue
                    for yy in parts(Y,m):
                        if len(xx)+len(yy)>51:continue
                        d=[m+x for x in xx]+[m-y for y in yy]+[m]*(51-len(xx)-len(yy))
                        mu=Q(s,51); var=Q(sum(x*x for x in d),51)-mu**2
                        assert mu>2
                        L=min(Q(max(d)),mu+var/(mu-2))
                        cnt[0]+=1
                        if score(d,L)>0:continue
                        cnt[1]+=1;pre.append((R,xx,yy,L))
                        if score([v for v in d if v],L)>0:continue
                        cnt[2]+=1;post.append((R,xx,yy))
        out[R]=cnt
    print(t,W,out)
    assert pre==([(2,(1,),(5,5),Q(31,6))] if t==2 else [])
    assert not post

if __name__=='__main__':
    for t,w in ((0,616),(2,612),(3,611),(4,610)):verify(t,w)
    print('VERIFIED all four complete W layers')
