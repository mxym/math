"""Pure-integer end check for the full principal graph kernels."""
def rank7(g):
 a=[[(28 if i==j else 1-9*(v>>j&1))%7 for j in range(len(g))] for i,v in enumerate(g)]
 p=0
 for j in range(len(g)):
  k=next((k for k in range(p,len(g)) if a[k][j]),None)
  if k is None:continue
  a[p],a[k]=a[k],a[p];iv=pow(a[p][j],-1,7)
  for k in range(p+1,len(g)):
   t=a[k][j]*iv%7
   if t:a[k]=[(x-t*y)%7 for x,y in zip(a[k],a[p])]
  p+=1
 return p
def psd(a):
 # Finite exact symmetric Bareiss congruences. A zero diagonal with a nonzero
 # off-diagonal row is already an indefinite two-point form.
 den=1
 while a:
  d=[r[i] for i,r in enumerate(a)]
  if min(d)<0:return False
  if any(v==0 and any(a[i]) for i,v in enumerate(d)):return False
  k=next((i for i,v in enumerate(d)if v>0),None)
  if k is None:return True
  ix=[i for i in range(len(a))if i!=k]
  piv=a[k][k]
  b=[[a[i][j]*piv-a[i][k]*a[k][j] for j in ix]for i in ix]
  assert den>0 and all(v%den==0 for r in b for v in r)
  a=[[v//den for v in r]for r in b];den=piv
 return True
def verify(path):
 n=0
 for s in open(path):
  ix,k,*g=map(int,s.split());n+=1;assert len(g)==k and 45<=k<=47
  assert all(not(v>>i&1)and v.bit_length()<=k and all((v>>j&1)==(g[j]>>i&1)for j in range(k))for i,v in enumerate(g))
  assert rank7(g)<=38
  p=[[42 if i==j else 11*(w>>j&1)-2 for j in range(k)]for i,w in enumerate(g)]
  m=[[28 if i==j else 1-9*(w>>j&1) for j in range(k)]for i,w in enumerate(g)]
  assert not psd(p) or not psd(m)
 return n
if __name__=='__main__':
 import sys
 print('Exact ranks and real principal quadratic forms:',[(q,verify(q))for q in sys.argv[1:]])
