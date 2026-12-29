from fractions import Fraction as F
from itertools import combinations_with_replacement,combinations,product
from math import comb,prod
C=[(10,6,6),(7,6,9),(7,9,6),(7,0,15)];gp=range(9)
def d(a,b):return (a%3*(b%3)+a//3*(b//3))%3
forms=[1,3,4,7]
assert {k for k in range(1,9)if (k%3 or k//3)==1}==set(forms)
GL=[p for a,b in product(gp,repeat=2)if len(set(p:=tuple(d(a,x)+3*d(b,x)for x in gp)))==9]
assert len(GL)==48
def projective(mono):
 keep=set()
 for pat in product(*[(3,)if mono and j==0 else range(3)for j in range(4)]):
  x=[sum(C[k][d(f,v)]for f,k in zip(forms,pat))-22 for v in gp]
  if all(t>=0 and t%3==0 for t in x):keep.add(tuple(t//3 for t in x))
 out=[]
 while keep:
  x=min(keep);g={tuple(x[j]for j in p)for p in GL};out.append((x,len(keep&g)));keep-=g
 return out
def rm(A):
 R=[list(map(F,row))for row in A];p=[]
 for j in range(len(R[0])):
  nxt=next((i for i in range(len(p),len(R))if R[i][j]),None)
  if nxt is None:continue
  k=len(p);R[k],R[nxt]=R[nxt],R[k];v=R[k][j];R[k]=[x/v for x in R[k]]
  for i in range(len(R)):
   if i!=k:
    z=R[i][j]
    if z:R[i]=[a-z*b for a,b in zip(R[i],R[k])]
  p.append(j)
 return R,p
def table(sz):
 def sig(x):return tuple(x.count(j)for j in gp)
 T=[];counts=[];mx=[]
 mult=lambda t,s:prod(comb(v,k)for v,k in zip(t,s))
 for t in combinations_with_replacement(gp,4):
  if sum(v%3 for v in t)%3 or sum(v//3 for v in t)%3:continue
  c=sig(t);n=mult(sz,c)
  if n:T.append(t);counts.append(c);mx.append(n)
 A=[];B=[];a=[];b=[]
 for k,X,y,l in [(2,A,a,2),(3,B,b,1)]:
  for v in combinations_with_replacement(gp,k):
   s=sig(v);n=mult(sz,s)
   if n:X.append([mult(c,s)for c in counts]);y.append(n*l)
 for row,n in zip(A+B,a+b):
  for i,z in enumerate(row):
   if z:mx[i]=min(mx[i],n//z)
 p=sorted(range(len(T)),key=lambda j:-mx[j]);R,J=rm([[row[j]for j in p]+[n]for row,n in zip(A,a)])
 if len(T)in J:return [],T
 ff=[f for f in range(len(T))if f not in J];sol=[]
 for vals in product(*(range(1+mx[p[j]])for j in ff)):
  y=[0]*len(T)
  for j,v in zip(ff,vals):y[p[j]]=v
  for i,j in enumerate(J):
   v=R[i][-1]-sum(R[i][k]*a for k,a in zip(ff,vals))
   if v.denominator!=1 or not 0<=v<=mx[p[j]]:break
   y[p[j]]=int(v)
  else:
   assert all(sum(v*t for t,v in zip(row,y))==n for row,n in zip(A,a))
   if all(sum(v*t for t,v in zip(row,y))<=n for row,n in zip(B,b)):sol.append(tuple(y))
 return sol,T
def study():
 accepted=[];summary=[]
 for m in (0,1):
  reps=projective(m)
  assert len(reps)==(6 if m==0 else 3)
  for x,mult in reps:
   sol,T=table(x);g=[p for p in GL if tuple(x[j]for j in p)==x];perms=[[T.index(tuple(sorted(p[j]for j in t)))for t in T]for p in g]
   rem=set(sol);orbits=[]
   while rem:
    s=min(rem);orb={tuple(s[j]for j in perm)for perm in perms};assert orb<=rem;orbits.append(len(orb));rem-=orb
   summary.append((m,mult,len(sol),sorted(orbits)));print('colors',x,'mono',m,'block tables',len(sol),'orbit sizes',sorted(orbits))
   if not sol:continue
   labels=[i for i,n in enumerate(x)for j in range(n)]
   tot=sum(1 for t in combinations(labels,3)if sum(v%3 for v in t)%3==sum(v//3 for v in t)%3==0)
   accepted.append((x[0],sorted(x[1:]),len(sol),tot,tot-14*x[0]))
 assert sorted(accepted)==[(3,[2,2,2,2,2,2,2,5],25,177,135),(6,[2,2,2,2,2,2,2,2],15,180,96)]
 assert sum(len(q[-1])for q in summary)==12
 print('PASS: two label inventories, 40 tables / 12 orbits; at most 96/135 marked triples, forcing at least 57/18 repeated records among 153.')
if __name__=='__main__':study()
