"""Zhang, Yongxian: integer one-site cover checks for a coherent actual ordinary family."""
from pathlib import Path
from math import comb
import json
def dot(x,y):return sum(a*b for a,b in zip(x,y,strict=True))
def min_tip(m):
 if not m:return 0
 for k in range(1,min(14,4*m)+1):
  a,b=divmod(4*m,k)
  if a+(b>0)>min(4,(k-1)//3):continue
  if (k-b)*comb(a,2)+b*comb(a+1,2)>comb(m,2):continue
  if 6*m>comb(k,2)-max(0,k-7):continue
  return k
 raise ValueError(m)
def columns(n,L,K,z):
 a=n+7;J=11*K-L*L;H=(6237-18*K+L*L)*a-8064*n
 for e in (-1,1):
  shore=(99+e*L)//2-(z if e==1 else 0)
  for m in range(min(n,(shore-1)//7)+1):
   if not m and e<0:continue
   for d in range(min_tip(m),15):
    q=9-d;u=e*((63-18*q)*a-504*m)+L*a;w=11*e*q-L;Q=(56-9*m)*a+9*m*m
    if 2*u*u<=H*Q and 2*w*w<=42*J: yield [1,m,m*m,e,e*m,e*m*m,q*q,e*q,m*q,q,int(m==0)]
def family(n,z,receipts):
 # Test z or more actual zeros; if a case is not excluded, return its parameters.
 surv=[];tested=uniform=0
 h=(64*n+n+6)//(n+7)
 for L in range(1,100,2):
  if L<z or (99-L)//2<h or (99+L)//2-z<h:continue
  for K in range(-495,892):
   if K%4!=3 or 7*K+L*L<18*L or 11*K<L*L or (6237-18*K+L*L)*(n+7)<8064*n:continue
   X=list(columns(n,L,K,z));tested+=1
   T=(99,16*n,2*n*(n+7),L,0,0,(7*K+L*L)//2,9*L,0,K,z)
   if not X:continue
   if any(p[-1]<=0 and dot(p,T)<0 and all(dot(p,row)>=0 for row in X)for p in receipts):uniform+=1;continue
   surv.append([L,K,z])
 return surv,tested,uniform
def main():
 data=json.loads((Path(__file__).resolve().parent/'prices.json').read_text())
 for n,b in zip(range(12,18),(15,11,9,8,5,3),strict=True):
  p=data[str(n)]['prices'];assert all(len(x)==11 and all(type(v)is int for v in x) for x in p)
  surv,t,q=family(n,b+1,p);assert not surv,(n,surv)
  surv,t1,q1=family(n,b,p);assert surv==data[str(n)]['edge'],(n,surv)
  print(n,'coverage at least',99-b,'threshold and equality domains',t,t1,'equality possible budgets',len(surv))
 assert min(99-1-5,99-3-3)==93
 print('PASS all-rank six empty-site bounds; a perpendicular extremal 34-axis pair covers at least 93 sites in common.')
if __name__=='__main__':main()
