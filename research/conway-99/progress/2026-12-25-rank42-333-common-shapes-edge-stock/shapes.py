from functools import cache
from itertools import product
from collections import Counter
from math import comb
K=(3,4,5,6,9,10,11,12,13,16,17,18,19,20)
absent={(0,14),(0,16),(0,18),(0,20),(0,24),(1,21),(1,25),(1,27),(2,22),(2,24),(2,26),(3,35),(3,37),(4,44)}
def fold(c,n):
 f=(c+4)//9;return c-9*f,n-22*c*f+99*f*f,f
def allow(a,n):return n>=11*abs(a)and not(a==0 and 0<n<22)and not(abs(a)==1 and n<23) and (abs(a),n)not in absent
@cache
def local(k,t,e):
 for a,b in product(range(-3,4),repeat=2):
  A,B,f=fold(3*(a+b)+t,33*(a*a+b*b)+2*k*a*b+2*t*t+21*t-14*e-2*(a+b)*t)
  if not allow(A,B):return False
  # if shifted field is charged 333 its two actual overlaps are known, including identity
  oth=[33*a+b*k-t-33*f,33*b+a*k-t-33*f]
  if abs(A)==3 and B==33:
   ov=[x*(1 if A>0 else -1)for x in oth]
   if any(x not in K+(33,)for x in ov):return False
   if 33 in ov and k not in ov:return False
  if A==0 and B==22 and any(abs(x)>8 for x in oth):return False
 return True
complete={3:[3,16,17,18,19,20],4:[17,20],5:[20],6:[],7:[],8:[],9:[],10:[],11:[],12:[]}
@cache
def components(n,mi=1):
 if n==0:return [()]
 return [(s,)+p for s in range(mi,2*n+2)if 1<=s//2<=n and(s%2==0 or s//2>=3)for p in components(n-s//2,s)]
@cache
def part(s):
 l=s//2;cy=s%2;return frozenset({(0,0),(l,l-1+cy)}|{(t,t-r)for t in range(1,l)for r in range(1,min(t,l-t+1-cy)+1)})
@cache
def sums(s):
 if not s:return frozenset({(0,0)})
 return frozenset((x+a,y+b)for x,y in part(s[0])for a,b in sums(s[1:]))
def ex(k):
 surv=[]
 for p in components(k):
  paths=[s//2 for s in p if s%2==0]
  cycles=[s//2 for s in p if s%2]
  if any(x>10 or (x==10 and k!=20) for x in paths):continue
  if len(cycles)>1 or any(x>5 or k not in complete[x] for x in cycles):continue
  eK=sum(s//2-1+s%2 for s in p)
  wK=sum(s//2 if s%2 else max(0,s//2-2) for s in p)
  if eK < max(0,2*k-33):continue
  # Projection of all common-neighbour witnesses into the singly and unoccupied sites.
  def price(n,total):
   q,r=divmod(total,n);return n*(q*(q-1)//2)+q*r
  if price(66-2*k,4*k-4*eK)+price(33+k,10*k+2*eK)>k*(k-1)-eK-wK:continue
  if any(not local(k,t,e)for t,e in sums(p)):continue
  if k==10 and any(s//2>=4 for s in p):
    if 8 not in p or sum(s//2-1+s%2 for s in p)>4:continue
  if k==17 and 9 in p and sum(s//2-1+s%2 for s in p)>5:continue
  surv.append(p)
  # purge large cache below
 def ed(p):return sum(s//2-1+s%2 for s in p)
 def wg(p):return sum(s//2 if s%2 else max(0,s//2-2) for s in p)
 def ty(p):return ' '.join(('C' if s%2 else 'P')+str(s//2)for s in p)
 if not surv:print(k,'empty');return []
 print(k,len(components(k)),len(surv),'E',min(map(ed,surv)),max(map(ed,surv)),'w',max(map(wg,surv)),'ex',ty(max(surv,key=ed)),flush=True)
 sums.cache_clear()
 return surv
if __name__=='__main__':
 rows=[]
 for k in K:
  ps=ex(k)
  rows.append((len(ps),max(sum(s//2-1+s%2 for s in p) for p in ps),max(sum(s//2 if s%2 else max(0,s//2-2) for s in p) for p in ps)))
 assert rows==list(zip((3,1,1,3,6,7,9,12,18,39,60,80,111,156),(3,0,0,2,3,3,4,5,5,7,8,8,9,10),(3,0,0,0,1,2,2,2,3,4,5,6,7,8)))
 print('PASS all necessary shape lists and 28 extreme prices.')
