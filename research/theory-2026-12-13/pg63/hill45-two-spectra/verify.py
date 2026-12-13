
from itertools import combinations,product
from collections import Counter
import subprocess
from hashlib import sha256
def dot(a,b):return sum(x*y for x,y in zip(a,b))%3
def norm(a):
 t=next(i for i in a if i)
 return tuple(i*t%3 for i in a)
def rank(rows):
 A=[list(x)for x in rows]
 r=0
 for k in range(6):
  i=next((j for j in range(r,len(A))if A[j][k]),None)
  if i is None:continue
  A[r],A[i]=A[i],A[r]
  for j in range(r+1,len(A)):
   t=A[j][k]*A[r][k]%3
   A[j]=[(a-t*b)%3 for a,b in zip(A[j],A[r])]
  r+=1
 return r
def matmul(M,x):return tuple(dot(u,x)for u in M)
P=[x for x in product(range(3),repeat=6)if any(x) and x==norm(x)]
T={'123','124','245','345','135','146','156','236','256','346'}
Hill=[p for p in P if ''.join(str(i+1)for i,x in enumerate(p)if x)in T or all(p)and p.count(1)%2==0]
assert __debug__ and len(P)==364 and len(Hill)==56
G=[list(map(lambda s:tuple(map(int,s)),row.split()))for row in [
 '210012 120012 002111 001211 111100 221100',
 '221200 222100 120011 210011 001121 001112',
 '100000 001000 000010 010000 000001 000100',
 '200000 010000 001000 000100 000010 000002']]
def mask(k):return sum(1<<i for i in k)
allcuts=[mask(i for i,x in enumerate(Hill) if not dot(p,x))for p in P]
big=[u for u in allcuts if u.bit_count()==20]
small=[u for u in allcuts if u.bit_count()==11]
assert (len(big),len(small),len(set(allcuts)))==(308,56,364)
assert all((x&y).bit_count()>=2 for x in big for y in small)
D={i: [j for j,x in enumerate(Hill)if not dot(P[i],x)]for i in range(364)}
D={j:s for j,s in D.items()if len(s)==20}
S={(j,i,k)for j,Q in D.items()for i,k in combinations(Q,2)}
def cover(G):
 assert len(S)==58520
 idh={x:i for i,x in enumerate(Hill)}
 perms=[]
 for g in G:
  assert {norm(matmul(g,x))for x in Hill}==set(Hill)
  assert rank(g)==6
  a={i:idh[norm(matmul(g,x))]for i,x in enumerate(Hill)}
  b={frozenset(a[i]for i in j):k for k,j in D.items()}
  p={k:b[frozenset(j)] for k,j in D.items()}
  assert set(p)==set(p.values())==set(D)
  perms.append(({j:k for k,j in p.items()},a))
 left=S.copy()
 out=[]
 while left:
  first=min(left);left.remove(first)
  Q=[first]
  for j,i,k in Q:
   for p,a in perms:
    z=(p[j],min(a[i],a[k]),max(a[i],a[k]))
    if z in left:left.remove(z);Q.append(z)
  out.append((first,len(Q)))
 return out

def main():
 out=cover(G)
 assert len(out)==13 and sum(n for _,n in out)==58520
 subprocess.run(['g++','-std=c++17','-mpopcnt','-O3','delete.cpp','-o','trial'],check=True)
 flags=Counter();samples=Counter();example={};rows=[];freq=Counter()
 for (j,i,k),size in out:
  pair=mask((i,k));row=allcuts[j];pool=(1<<56)-1-row
  data=(' '.join(map(str,big+[pair,pool]))+'\n').encode()
  answer=subprocess.check_output(['./trial'],input=data).decode().splitlines()
  kind,calls,n=answer[-1].split()
  assert kind=='END' and int(calls)>0 and int(n)==len(answer)-1
  result=[int(z.split()[1])for z in answer[:-1]if z.startswith('S ')]
  assert len(result)==len(set(result))==int(n)
  for s in sorted(result):
   assert s.bit_count()==11 and s&row==pair and s<1<<56
   A=[x for i,x in enumerate(Hill)if not s>>i&1]
   h=[(y&~s).bit_count()for y in allcuts]
   cuts=[p for p,v in zip(P,h)if v==18]
   B=tuple(tuple(sum(x[i]*x[j]for x in A)%3 for i in range(6))for j in range(6))
   t=rank(B)
   assert t in [0,1] and rank(cuts)==6-t
   if t==0:
    assert s in small and Counter(h)=={0:1,9:55,15:198,18:110}
    a='-'
   else:
    assert s not in small and Counter(h)=={8:33,9:11,11:12,14:66,15:66,17:132,18:44}
    m=norm(next(x for x in B if any(x)))
    assert m in A and B==tuple(tuple(x*y%3 for x in m)for y in m)
    assert all(not dot(p,m)for p in cuts)
    a=''.join(map(str,m))
   c=Counter(sum(dot(p,z)!=0 for p in cuts)for z in A)
   samples[t]+=1;flags[t]+=size;freq[t,tuple(sorted(c.items()))]+=1
   print('ROW',s,t,a)
   example.setdefault(t,(s,a))
  print('REP',j,i,k,size,sha256(data).hexdigest(),answer[-1],flush=True)
 print('SAMPLES',sorted(samples.items()),'FLAGS',sorted(flags.items()),'EXAMPLES',example)
 print('ACTUAL POINTS',sorted(freq.items()))
 print('UNFLAGGED',flags[0]//110,flags[1]//44)
 assert flags[0]==56*110 and flags[1]%44==0
 print('PASS')
if __name__=='__main__':main()
