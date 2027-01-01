from itertools import combinations
from math import comb,ceil
def det(x):
    if len(x)==1:return x[0][0]
    if len(x)==2:return x[0][0]*x[1][1]-x[0][1]*x[1][0]
    return sum((-1)**i*z*det([a[:i]+a[i+1:] for a in x[1:]]) for i,z in enumerate(x[0]))
def beta(k,n):return sum(((k+i)//n)**2 for i in range(n))
for n in [16,15]:
 for i in (1,8):
    r=3-(n>=16);allct=0;passed=set();N=comb(n,2)
    for s in range(i*r+1):
        k=10*n+s;w=15*n;t=2*(i*n+s);y=3*(i*n-s)
        baseline=beta(s,i)+2*beta(2*n-s,22-i)
        for h in range(3*n//2+1):
            for b in range(n-11,N-h+1):
                allct+=1
                red=N-h-b
                kk=14*n+2*(red+2*b+4*h)-baseline
                kw=2*(3*red+2*(b+h))
                ww=w+2*(3*red+2*b+5*h)
                if i==1 and kk+4*kw+4*ww<beta(t+2*y,14)+beta(k+2*w-t-2*y,42):continue
                mat=[[55+i,14*i,k,w],[14*i,14*i+4*comb(i,2),t,y],[k,t,kk,kw],[w,y,kw,ww]]
                if det(mat)>=0 and all(det([[mat[z][j] for z in [0,1,g]] for j in [0,1,g]])>=0 for g in [2,3]):passed.add(s)
    print('before applying union cap',n,i,sorted(passed),flush=True)
    passed={s for s in passed if 2*n-s<=(22-i)*r and s<=2*n}
    assert passed==(set(range(5))if n==15 and i==8 else set())
    print('PASS',n,i,allct,sorted(passed),flush=True)

