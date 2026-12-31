"""Uniform empty-endpoint prices. All comparisons are on integers."""
from math import comb
if not __debug__:raise RuntimeError('enable assertions')
CAP=(0,0,0,0,1,0,3,6,8,11,15,19,23,23,23)

def verify(g,a,e,beta,c):
    assert 0 < c <= a and 2*c >= a+beta and e>=0
    y=-e                  # empty station
    count=0
    for k in range(4,15):
        r=14-k
        for j in range(max(k-7,0),k//2+1):
            p=7-k+j
            B=comb(r,2)-p
            for m in range(1,CAP[k]+1):
                if k==12 and j==6 and m>20:continue
                top=min(5*m,comb(k,2)-j-m,84-2*m-B)
                for s in range(max(m,5),top+1):
                    P=max(5*m*i-comb(i+1,2)*s for i in range(6))
                    if (m,k)==(23,12):P=max(P,125)
                    C=19012*k+292*P-13133*m
                    U=84-2*m-s
                    R=U-B
                    A=s+2*m-comb(k,2)+j
                    for b in range(r+1):
                        d=r-b
                        w=min(p,d//2)
                        v=comb(d,2)-w
                        for z in range((U+m)//2+1):
                            I=min(4*z,d*z,12*d,z+g*v+12*w,2*z+min(B,comb(d,2)))
                            L=min(m+R,I+m-2*z+R,m+R-z+(g-1)*v+12*w)
                            if L<max(0,A):continue
                            pi=min(m,R,L-A)
                            O=max(0,A+pi)
                            O0=min(O,b*k)
                            q=100*C-e*(m%2==0)+a*(O-O0-I)+c*O0+beta*(2*z-m)+(beta-2*c)*pi
                            y=min(y,q)
                            count+=1
    total=(99*y+9*e+99)//100
    lower=1049215+900172+292*1386+(total+3)//4
    print(g,count,y,total,lower,flush=True)
    return lower
regular=verify(4,93708,592127,26481,80000)
no18=verify(3,91655,591614,24941,78000)
assert (regular,no18)==(1653335,1684949)

def choices(n):
    c=no18 if n==0 else regular
    for f in range(46):
        p=comb(f,2)
        for h in range(min(p,4*f)+1):
            if 4*h*h>f*f*(f-1):continue
            yield max(0,2*h,f*(f-43)+4*h,p+h-77*f//6,
                      (26*f*f-740*f+62*h+46)//47,
                      (c+292*(p-h)-18600*f-30223*n+2398)//2399),f,h

best=[min(choices(n)) for n in range(60)]
slopes=[min(t+k*n for n,(t,f,h)in enumerate(best))for k in range(9,15)]
assert best[0][0]==468 and slopes==[375,415,447,456,457,458] and 60*9>max(slopes)
first=min((regular+292*comb(f,2)-18600*f+30222)//30223 for f in range(9))
assert first==51
print('T=0 requires N>=',first,'; N=0 requires T>=',best[0][0])
print('T + k N, k=9,...,14:',slopes)
print('PASS: uniform split price')
