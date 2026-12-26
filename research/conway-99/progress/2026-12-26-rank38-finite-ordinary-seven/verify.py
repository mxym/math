from itertools import product
from math import comb,ceil
from fractions import Fraction as F
X=(2,0,0,0,0,0)
def dot(x,y):return sum(a*b for a,b in zip(x,y))%7
def wt(a):return (0,0,1,-1)[min(a,7-a)]
P=list(product(range(7),repeat=6));Z=[v for v in P if dot(v,v)==0]
Y=[X]+[next(v for v in P if any(v[1:])and dot(v,v)==4 and dot(X,v)==2*i%7)for i in (0,1,2,4)]
counts=[sum(wt(dot(z,X))*wt(dot(z,v))for z in Z)for v in Y]
assert counts==[9408,0,196,-196,0]
print('PASS finite correlation, 7^6',len(P),'isotropic',len(Z),'counts',counts,'at physical products diagonal,0,1,2,4')
def Lcap(D):
 def ff(q,d,lam,p):
  c=F(256,q)-4;return (c*(2*d*D-d*d)-252*D-lam*(D-d)-p)/24
 return min(ff(33,418,3500,F(1008880,363)),ff(34,429,3250,F(314982,2057)))

def sph(k):
 if k<=1:return k
 # 6-degree poly; plenty beyond dimensions 10 but compact all
 if k>=11:return 1000000
 ff=F(15,k*(k+2)*(k+4))-F(15,16*k*(k+2))+F(1,64*k)
 return int(F(45,64)/ff)

def gcheck(n):
    # Verify that Gegenbauer expansion of F(t)=t^2(t^2-1/16)(t^2-1/4) is PSD.
    pol=[[F(1)],[F(0),F(1)]]
    for k in range(2,7):
        p=[0]+[(2*k+n-4)*v for v in pol[-1]];q=pol[-2]
        for j,v in enumerate(q):p[j]-=(k-1)*v
        pol.append([F(v,k+n-3)for v in p])
    r=[F(0),F(0),F(1,64),F(0),F(-5,16),F(0),F(1)]
    cs=[]
    for k in range(6,-1,-1):
        c=r[k]/pol[k][-1];cs.insert(0,c)
        for j,v in enumerate(pol[k]):r[j]-=c*v
    assert not any(r) and min(cs)>=0 and cs[0]>0
    assert F(45,64)//cs[0]==sph(n)
for k in range(2,11):gcheck(k)
ranks=[];caps=[];es=[];true7=[]
for n in range(10):
    lo=422 if n==9 else 346+8*n
    maxc=maxe=maxk=0
    for d in range(lo,433):
        t=16*d;P0=328*d+5*comb(d,2)+27*Lcap(d)
        for e in range(44):
            z=comb(e+1,2);Qmax=P0+147*z
            for k in range(44-e):
                r=44-k
                lower=196*e+F((t-14*e)**2,r-e)
                if lower>Qmax:continue
                c=sph(k)+z
                maxc=max(maxc,c);maxe=max(maxe,e);maxk=max(maxk,k)
    ranks.append(44-maxk);es.append(maxe);caps.append(maxc)
    if n>=5:
        b=comb(n,2);u=312 if n==9 else 303
        e0=236 if n==9 else max(0,66*n-326-b)
        # Independent-shore families have no extreme. Others may include z.
        true7.append((max(0,u-b-maxc),max(0,e0-sph(maxk))))
print('ranks',ranks,'max excess',es,'no7 caps N5..9',caps[5:],'ordinary-seven clean/all and independent',true7)
assert ranks==[29,30,31,32,33,34,35,36,37,39]and es==[18,17,15,14,13,12,11,9,8,7]
assert caps[5:]==[262,179,120,78,30]
assert true7==[(31,0),(109,0),(162,0),(197,96),(246,207)]
