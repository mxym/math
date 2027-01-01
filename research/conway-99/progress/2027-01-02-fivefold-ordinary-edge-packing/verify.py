from itertools import product,combinations
from collections import Counter

def code(shared,light=False):
 vset=(-2,0,1,2,4)if light else(0,1,2,4);a=4 if shared else 5;target=7 if shared else 10
 L=[]
 for col in product(vset,repeat=a):
  deg=col.count(4)
  if deg not in ((1,2)if shared else (2,)):continue
  w=((4,)if shared else())+col;s=sum(w);t=2-3*sum(x*x for x in w)-4*s*s
  for z in range(7):
   if (z*z-t)%7==0:L.append((w,s,z,tuple(int(x==4)for x in col)))
 def meet(v,w):
  return (3*sum(x*y for x,y in zip(v[0],w[0]))+4*v[1]*w[1]+v[2]*w[2])%7==4
 A=[sum(1<<j for j in range(i+1,len(L))if meet(L[i],L[j]))for i in range(len(L))]
 states=Counter();fin=0
 def expand(I,n,dd):
  nonlocal fin
  states[n]+=1
  if n==a:
   if sum(dd)==target and min(dd)>=(1 if shared else 2):fin+=1
   return
  while I:
   b=I&-I;I-=b;i=b.bit_length()-1;new=tuple(x+y for x,y in zip(dd,L[i][3]))
   if max(new)<=2:expand(I&A[i],n+1,new)
 expand((1<<len(L))-1,0,(0,)*a)
 return len(L),list(states[i]for i in range(a+1)),fin

def squares():
 # Rows: neighborhoods of the eight positive support sites amongst the eight negatives.
 A=[53,77,83,106,154,166,169,212];S=[]
 for p,q in combinations(range(8),2):
  for x,y in combinations(range(8),2):
   c=(1<<x)|(1<<y)
   if A[p]&A[q]&c==c:
    S.append(sum(1<<(8*i+j)for i in(p,q)for j in(x,y)))
 assert len(S)==20 and sum(i.bit_count()for i in A)==32
 st=Counter()
 def rec(i,used,n):
  if i==len(S):st[n]+=1;return
  rec(i+1,used,n)
  if not used&S[i]:rec(i+1,used|S[i],n+1)
 rec(0,0,0);return dict(sorted(st.items()))
if __name__=='__main__':
 if not __debug__:raise RuntimeError('assertions required')
 for shared,light in [(True,False),(False,False),(True,True)]:
  k,z,fin=code(shared,light);print('shared',shared,'allow -2',light,'columns',k,'prefix',z,'full',fin,flush=True)
  assert (k,fin)=={(1,0):(138,0),(0,0):(270,0),(1,1):(266,8)}[shared,light]
 assert squares()==dict(enumerate((1,20,126,288,227,72,14)));print('core edge-independent square sets',squares())
