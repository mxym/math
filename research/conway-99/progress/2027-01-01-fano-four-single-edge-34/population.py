from itertools import product
from collections import Counter
from functools import lru_cache
from math import comb

def beta(k,n):
 if n==0:return 10000 if k else 0
 q,r=divmod(k,n)
 return q*(q-1)//2*n+q*r

def prof(total, weights,caps):
 if not weights:
  if total==0:yield ()
  return
 for i in range(min(caps[0],total//weights[0])+1):
  for y in prof(total-i*weights[0],weights[1:],caps[1:]):yield (i,)+y

@lru_cache(None)
def ed(n,W):
 q=range(1,6)
 T=tuple(2*((j-2)*nc+w)for j,nc,w in zip(q,n,W))
 G=[[0]*5 for i in q]
 def go(k,R):
  if k<0:
   odds=sum(n[i]for i in (0,2,4));eo=sum(G[i][j]for i in (0,2,4)for j in (0,2,4))//2
   if (odds*(odds-8)-eo)<0 or (odds*(odds-8)-eo)%4:return
   for j in range(5):
    ex=14*n[j]-sum(G[j])
    if ex<0 or sum(beta(G[i][j],n[i])for i in range(5))+beta(ex,99-sum(n))>n[j]*(n[j]-1)-G[j][j]//2:return
   yield tuple(tuple(r)for r in G);return
  caps=tuple(min(n[k]*n[j],R[j]//(k+1))for j in range(k))+(n[k]*(n[k]-1)//2,)
  for x in prof(R[k],tuple(range(1,k+1))+(2*(k+1),),caps):
   for j in range(k):G[k][j]=G[j][k]=x[j]
   G[k][k]=2*x[k]
   # codegree lower already on prefix for this class
   if sum(G[k])>14*n[k] or sum(beta(G[i][k],n[i])for i in range(5))+beta(14*n[k]-sum(G[k]),99-sum(n))>n[k]*(n[k]-1)-x[k]:continue
   yield from go(k-1,tuple(R[j]-(k+1)*x[j]for j in range(k)))
 return tuple(go(4,T))

def run():
 n0=w0=t0=0
 for n in prof(47,range(1,6),(47,23,15,11,9)):
  a,b,c,d,z=n;D=a+4*b+9*c+16*d+25*z;h=35;tot=D-11-4*h
  if 331-D-2*h<99+c+d-z or 2*(tot-a)<5*z or 14*(D-h)-1090<6*c+30*d+72*z:continue
  n0+=1
  for U in prof(tot-a,range(1,6),[32*j for j in n]):
   W=(a+U[0],)+U[1:];w0+=1;t0+=len(ed(n,W))
 print("F32 h35 positive populations, blind tables, legal edge totals:",n0,w0,t0,flush=True)
 assert (n0,w0,t0)==(12,88,0)
if __name__=="__main__":run()
