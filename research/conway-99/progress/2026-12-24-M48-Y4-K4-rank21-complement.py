"""Rank-21 cutoff for the selected no-018, no-020, no-024 rank-42 face. Standard library."""
from math import lcm,isqrt,prod
def types(n):
 T=sorted([(j,'A'+str(j),j+1,j+1)for j in range(1,n+1)]+[(j,'D'+str(j),4,(4 if j%2 else 2))for j in range(4,n+1)]+[(6,'E6',3,3),(7,'E7',2,2),(8,'E8',1,1)])
 def f(left,off):
  if left==0:yield []
  for i in range(off,len(T)):
   if T[i][0]>left:break
   for t in f(left-T[i][0],i):yield [T[i]]+t
 yield from f(n,0)
def bipbound(n):
 best=0
 for a in range(1,n):
  b=n-a
  for m in range(a*b+1):
   q,r=divmod(m,b);s,t=divmod(m,a)
   if r*(q+1)*q+(b-r)*q*(q-1)<=a*(a-1) and t*(s+1)*s+(a-t)*s*(s-1)<=b*(b-1):best=max(best,m)
 return best
def cases():
 by=[list(types(8)),list(types(21))];left=[];k1=[];other=set();small=0
 for k in range(3):
  for tt in by[1]:
   T=tuple(x[1]for x in tt);s3=sum(x[2]%3==0 for x in tt);s7=sum(x[2]%7==0 for x in tt)
   if 21-s3>21-2*k-2*('A2'in T):continue
   if 21-s7>20-2*('A6'in T):continue
   if 'A6'in T:
    assert k==0 and T.count('A6')==3
    extra=[x for x in T if x!='A6'];assert all(x.startswith('A')for x in extra)
    assert sum(bipbound(int(x[1:])+1)for x in T)<=25;small+=1;continue
   if 'A20'in T:
    assert k==0 and set(T)=={'A1','A20'};other.add(T);continue
   assert T.count('A13')==1
   R=[x for x in tt if x[1]!='A13'];tags=tuple(x[1]for x in R);d=prod(x[2]for x in R);exp=lcm(14,*(x[3]for x in R))
   if k==1:k1.append(tags)
   else:assert k==0
   if s3==0 and d%3!=1:continue
   if d%7 not in (1,2,4):continue
   N=[]
   for m in range(7,21*exp+1,7):
    if (21*exp)%m or isqrt(42*d*m)**2!=42*d*m:continue
    assert m%49!=0;norm=3*m//7;assert norm%7 in (1,2,4)
    if norm%2 or norm<14 or norm in (14,16,18,20,24):continue
    N.append(norm)
   if not N:continue
   assert k==0 and all(x.startswith('A')for x in tags)
   total=bipbound(14)+sum(bipbound(int(x[1:])+1)for x in tags)
   left.append((tags,N,total))
 assert set(k1)=={('A2','A2','A2','A2')} and len(other)==1
 assert left==[(('A1','A2','A2','A3'),[36],29),(('A1','A7'),[72],31),(('A8',),[162],31)]
 print('full rank-21 ADE census:',len(by[1]),'; rank-eight census:',len(by[0]),'; 3 A6 cases:',small)
 print('A20 conjugate 3- and 7-divisibilities; unique rank-21 k=1 tail:',k1)
 for z in left:print('rank-21 A13 tail / necessary physical complement norms / high-count cap:',z)
 print('At 32 high partners the physical high-root rank is at most 20 on the indicated face.')
if __name__=='__main__':cases()