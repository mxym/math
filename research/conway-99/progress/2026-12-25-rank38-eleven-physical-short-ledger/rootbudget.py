"""Finite exact packing for the two high-site classes; ordinary integer arithmetic."""
from math import comb,isqrt
from fractions import Fraction as F
def beta(n,d):
 q,r=divmod(n,d);return d*comb(q,2)+r*q
def T(n):return comb(n,2)-beta(n,5)
def rho(n):
 best=0
 for m in range(2,min(31,n)+1):
  k=1+beta(m,5)
  if n<2*k+m-2:continue
  if n>=k*m:val=n//m*T(m)+T(n%m)
  else:
   j,a=divmod(n-2*k,m-2);val=j*T(m)+T(2+a)+k-j-1
  best=max(best,val)
 return best
def smax(r,d):
 q=(1+isqrt(1+8*(r//d)))//2
 while d*q*(q+1)//2<=r:q+=1
 while d*q*(q-1)//2>r:q-=1
 t=q*d+(r-d*q*(q-1)//2)//q
 assert beta(t,d)<=r<beta(t+1,d);return t
def cut(L,targets):
 todo=set(targets); thr=max(todo); res={}
 assert T(31)==384 and L<=384
 rates=[((v.numerator,v.denominator))for v in [max(F(min(d,T(j)),j) for j in range(1,32)) for d in range(1,L+1)]]
 D=[0];fl=[0]
 for n in range(1,thr+1):
  r0=rho(n);f=max(0,max(2*smax(min(r0,n*a//b),d)-5*d for d,(a,b) in enumerate(rates,1)))
  fl.append(f);D.append(max((fj+dj for fj,dj in zip(fl[1:],reversed(D)))))
  for need in sorted(todo.copy()):
   if D[n]+2*n>=2*need:
    assert D[n-1]+2*(n-1)<2*need
    res[need]=n;print('PASS',L,need,n,D[n-1]+2*(n-1),D[n]+2*n);todo.remove(need)
  if not todo: return res
 raise AssertionError
if __name__=='__main__':
 for L,Fmax,base,after in [(334,932,19635,18706),(223,904,23324,22421)]:
  res=cut(L,[base, max(base,after+Fmax)])
  print('actual outside A/C and with F removed',res[base],res[max(base,after+Fmax)]-Fmax)
