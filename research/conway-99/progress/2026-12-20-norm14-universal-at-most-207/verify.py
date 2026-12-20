"""Rational six-column certificate. Python 3, standard library only."""
from fractions import Fraction as Q
def c2(d,sq):return (d*sq-1)/(d-1)
def rows(k,t,u,diag=False):
 pk=Q(9*t+18*u-56,70);qk=(Q(t)-Q(196,99)-Q(10,9)*pk)/Q(120,11)
 a=c2(54,qk*qk);b=pk*qk;z=Q(-5,4)
 c=c2(44,Q(k*k,196))+2*z*c2(44,Q(9,140)if k==1 else Q(0))+z*z*c2(44,pk*pk)
 d= -int(k==4)
 e=(21 if diag else int(k==4))-Q(7,33)-Q(40,39)*pk-Q(1080,319)*qk
 return (a,b,c,d,e)
cases=[(0,4,0),(0,4,2),(1,1,3),(2,2,2),(4,4,0),(4,4,2)];R=[rows(*t)for t in cases];D=list(rows(14,14,0,True));D[3]=42
def gauss(a,b):
 v=[list(map(Q,s))+[Q(t)]for s,t in zip(a,b)];n=len(v)
 for i in range(n):
  j=next(t for t in range(i,n)if v[t][i]);v[i],v[j]=v[j],v[i];u=v[i][i];v[i]=[t/u for t in v[i]]
  for h in range(n):
   if h!=i:
    u=v[h][i];v[h]=[x-u*y for x,y in zip(v[h],v[i])]
 return [v[i][-1]for i in range(n)]
weights=gauss(R[1:],[-1]*5)
def scalar(a,b):return sum(x*y for x,y in zip(a,b))
assert all(w>=0 for w in weights)
assert all(scalar(row,weights)==-1 for row in R)
cap=1+scalar(D,weights)
print('weights',*(str(w)for w in weights));print('columns',*(str(scalar(row,weights))for row in R));print('upper',cap)
assert cap==Q(281517743529,1358434897) and cap<208

