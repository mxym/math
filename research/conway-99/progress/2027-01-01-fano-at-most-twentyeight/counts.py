from itertools import product
from functools import lru_cache
def profiles(m):
 for z in range(m//5+1):
  for d in range((m-5*z)//4+1):
   for c in range((m-5*z-4*d)//3+1):
    a0=m-5*z-4*d-3*c
    for b in range(a0//2+1):
        a=a0-2*b
        if a+b+c+d+z<=99:yield(a,b,c,d,z)
def check(F,high,L):
 Z0=max(0,F-28)
 # residual energy after imposing w>=Z0 on deficit five
 K=L-high[2]*Z0*(17+Z0)
 if K<0:return False
 demand=[]
 for D,num in enumerate(high,3):
    if not num:continue
    H=3*D-6;fc=4*(5-D)
    best=1000000
    for i,j,k in product(*(range(min(14,ct-(v==D))+1)for v,ct in enumerate(high,3))):
        if i+j+k>14:continue
        need=3*i+4*j+5*k+max(0,14-i-j-k-fc)
        w=max(0,(need+1)//2-D-30+F)
        rem=w*(w+2*H-1)-int(D==5)*Z0*(17+Z0)
        if rem>K:continue
        want=3*(H+w)+85-3*F-2*i-5*j-(8+Z0)*k
        if want>(K-rem)//2:continue
        best=min(best,want)
    if best==1000000:return False
    demand.extend([best]*num)
 # Any union of s highest residuals. Pair collisions cost at most two.
 total=0
 for s,need in enumerate(sorted(demand,reverse=True),1):
    total+=need
    if total>K//2+s*(s-1):return False
 # fix at w=0 constrained rows.
 for D,num in enumerate(high,3):
    if D==5 and F>=29:continue
    H=3*D-6;fc=4*(5-D)
    m0=num-K//(2*H)
    if m0<1:continue
    best=100000
    for i,j,k in product(*(range(ct-(v==D)+1)for v,ct in enumerate(high,3))):
        if i+j+k>14:continue
        need=3*i+4*j+5*k+max(0,14-i-j-k-fc)
        if need>2*(D+30-F):continue
        best=min(best,3*H+85-3*F-2*i-5*j-(8+Z0)*k)
    for r in range(1,m0+1):
        if r*best>K//2+r*(r-1):return False
 return True

if not __debug__:raise RuntimeError('enable assertions')
for F in (29,28):
 m=495-14*F;u=36-F;G=(135-4*F)*F-5*m;P=F*(F-1)//2
 C=(7*(2*G+2*(30-F)*m)+2*m*m)//4-9*(2*u+1)*m+99*u*(u+1)
 R0=4*P-2475+10*m+14*F
 E0=28*F-2*P+R0
 stats=[0]*4; possible=[]
 for a,b,c,d,z in profiles(m):
    K=99-a-b-c-d-z;D=a+4*b+9*c+16*d+25*z
    L0=14*D+C-6*c-30*d-72*z
    stats[0]+=1
    lo=max((K+1)//2,(12*K-R0+D+3)//4,40 if F==28 else 0)
    hi=min((E0-D-4*K-a-b-2*c-2*d)//2,(D+G)//4,L0//14,5*F//2)
    if hi>=lo: stats[1]+=1
    for h in range(hi,lo-1,-1):
        stats[2]+=1
        L=L0-14*h
        if check(F,(c,d,z),L):
            possible.append((h,K,(a,b,c,d,z),D,L))
            break
 assert not possible,possible[:5]
 print(F, (m,G,C,R0,E0), stats[:3], 'survived',len(possible),flush=True)

def fee(f,h):return 292*(f*(f-1)//2-h)-18600*f
best=fee(28,39)
assert best==-421812 and min(fee(f,5*f//2)for f in range(28))==-419272
for p,n in [(1845815,594),(1824629,585)]:
 assert (p+best+2398)//2399==n
 assert p-419272>n*2399
 print('base',p,'endpoint',n,'slack',n*2399-p-best)
print('PASS F<=28, h<=39 at 28; N=0 gives T>=594; T+13N>=585')

