from fractions import Fraction as F
from itertools import product
from functools import cache
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def inv(A):
    T=[list(map(F,a))+[F(i==j)for j in range(len(A))]for i,a in enumerate(A)]
    for i in range(len(A)):
        k=next(j for j in range(i,len(A))if T[j][i]);T[i],T[k]=T[k],T[i]
        T[i]=[v/T[i][i] for v in T[i]]
        for k in range(len(A)):
            if k!=i:T[k]=[a-T[k][i]*b for a,b in zip(T[k],T[i])]
    return [a[len(A):]for a in T]
def qform(A,v):return dot(v,[dot(a,v)for a in A])
def mean(v):return sum(v)/len(v)
def variance(v):m=mean(v);return sum((x-m)**2 for x in v)
@cache
def cost(tag,n,t):
    t=F(t)%1
    if tag=='A':
        v=sorted((i*t)%1 for i in range(n+1))
        return min(variance(v[k:]+[x+1 for x in v[:k]])for k in range(n+1))
    if tag=='D':
        return min(sum(min((i*t-c)%1,(-i*t+c)%1)**2 for i in range(n))for c in [0,F(1,2)])
    arms={6:(1,2,2),7:(1,2,3),8:(1,2,4)}[n]
    A=[[2*(i==j)for j in range(n)]for i in range(n)];k=0
    for z in arms:
        i=0
        for _ in range(z):k+=1;A[i][k]=A[k][i]=-1;i=k
    H=inv(A)
    return min(qform(H,[F(b)-t for b in w])for w in product(range(2),repeat=n))
def weight(tag,n):
    if tag=='A':return F(n*(n+1)*(n+2),12)
    if tag=='D':return F(n*(n-1)*(2*n-1),6)
    return {6:F(78),7:F(399,2),8:F(620)}[n]
T=[('A',n)for n in range(1,38)]+[('D',n)for n in range(4,38)]+[('E',n)for n in [6,7,8]]
base=[[99,-11]+[-22]*4,[-11,37]+[-10]*4]+[[-22,-10]+[22 if i==j else 8 for j in range(4)]for i in range(4)];B=inv(base)
def capsite(f,k,side):
    w=[-11,2+7*f]+[4-7*(i<k)for i in range(4)]
    d=qform(B,w)+(0 if not side else F(49,30 if side==1 else 32))
    return (23-d)/7
def core():
    assert capsite(1,4,0)==F(12,5) and capsite(1,3,0)==F(73,30)
    assert capsite(0,1,2)==F(1207,480) and capsite(0,0,1)==F(8,3)
    assert capsite(0,0,2)==F(429,160)
    for other,M,prices in [
        ('plain',[F(12,5),F(73,30),F(1207,480)],[F(86,15),F(27,5),F(12,5)]),
        ('opposite',[F(12,5),F(2),F(1207,480)],[F(1),F(27,2),F(0)]),
        ('mixed',[F(12,5),F(73,30),2+F(7,480)],[F(13,3),F(39,8),F(9,2)]),
        ('opposite+mixed',[F(12,5),F(2),2+F(7,480)],[F(0),F(2925,392),F(675,98)])]:
        for a,n in T:
            cc=[cost(a,n,t)for t in [F(18,30),F(14,30),F(7,30)]]
            assert dot(cc,prices)>=n,(other,a,n,cc,dot(cc,prices))
        z=dot(M,prices);print(other,z,int(z))
def price(u,tag):
    # Gram /7 price for the favorable physical empty sites
    q,t,delta=(F(13,3),F(2,15),F(0)) if tag=='S' else (F(677,160),F(19,160),F(7,480))
    den=21-F(q-2)*u
    if den<0:return None
    if not den:return 'empty'
    return 7*u*t*t/den-delta
def extra():
    # C4-color empty + singleton station slack.
    D=[]
    for a in range(4):
        e=F(7,24)-F(14,15)**2/(F(21,7-a)-F(7,8))
        D.append(e)
    assert D==[F(-3619,30600),F(-217,5400),F(203,6840),F(833,9000)]
    assert [int(2*D[a]/(7*F(2,15)**2))for a in [2,3]]==[0,1]
    # Four-host sign projection and high-pair subset discrepancy for induced paths.
    R=lambda x:-F(23,840)*x*x-F(59,140)*x+F(11409,3080)
    for n,a0 in [(21,-1),(15,0)]:
        for x in range(a0,7):
            g=F(8+2*x,15)
            assert g>0 and n*n*g*g>14*R(x)
    assert 21**2*2*F(2,15)**2>14
    cs=[(a,b,c,d)for a,b,c,d in product(range(10),repeat=4)
        if a+b+c+d==20 and max(c,d)<=2 and abs(a-b)<=6
        and (a!=9 or b==3) and (b!=9 or a==3)]
    assert cs==[(8,8,2,2)]
    assert price(2,'M')<0<price(3,'M')
    print('dual-mixed-small: ',cs,'same-group exact quadratic budgets',D)
if __name__=='__main__':
    extra()
    core()
    for z in ['S','M']:
        print(z,[(u,price(u,z))for u in range(11)])
