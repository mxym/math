from itertools import combinations, product
from collections import Counter
def vtx(x):
 while x:
  z=x&-x;yield z.bit_length()-1;x-=z
def board(q):
 M=q['xm']
 g=[0]*45
 def ed(a,b):g[a]|=1<<b;g[b]|=1<<a
 for a,b in ((0,1),(0,2),(1,2)):ed(a,b)
 for j in range(12):
  ed(0,3+j);ed(1,15+j);ed(j+3,j+15);ed(j+3,3+M[j]);ed(15+j,15+q['ym'][j])
 for r in range(18):
  for k in vtx(q['F'][r]):ed(27+r,27+k)
  for k in vtx(q['X'][r]):ed(27+r,3+k)
  for k in vtx(q['Y'][r]):ed(27+r,15+k)
 return g
def lost_pair(q):
 A=board(q);N=45;S=[3|(7<<(3+3*i))|(7<<(15+3*i))|(63<<(27+6*i)) for i in range(3)]
 W=[sum(1<<j for j,row in enumerate(A)if not(row&s or s>>j&1))for s in S]
 td=[14-row.bit_count()for row in A]
 R=[[2-(A[i]&A[j]).bit_count()-(A[i]>>j&1)if i!=j else 0 for j in range(N)]for i in range(N)]
 sat=[sum(1<<j for j in range(N)if i!=j and R[i][j]==0)for i in range(N)]
 req={}
 def put(k,t):
  if t<0:raise ValueError((k,t))
  if t:req[k]=t
 put(('n',),54)
 for i in range(3):
  put(('wi',i),15-W[i].bit_count())
  for j in range(i):put(('wij',j,i),2-(W[i]&W[j]).bit_count())
 for i in range(N):
  put(('d',i),td[i])
  for k in range(3):put(('wb',i,k),3*int(not((S[k]|W[k])>>i&1))-(A[i]&W[k]).bit_count())
  for j in range(i):put(('pair',j,i),R[i][j])
 def okay(s):
  return not any(s&sat[i] for i in vtx(s)) and not any((r&s).bit_count()+(s>>i&1)>2 for i,r in enumerate(A))
 def rows(s,w):
  V=list(vtx(s));U=list(vtx(w));yield ('n',)
  for i in U:yield ('wi',i)
  for i,j in combinations(U,2):yield ('wij',i,j)
  for i in V:
   yield ('d',i)
   for k in U:yield ('wb',i,k)
  for i,j in combinations(V,2):yield ('pair',i,j)
 def pairs(base,kind):
  if kind:return [1<<i for i in range(base,base+12)]
  return [(1<<i)|(1<<j)for i,j in combinations(range(base,base+12),2)if R[i][j]]
 # Look for a compulsory pair with empty outside-word domain. A single such pair suffices.
 candidates=[(29,35),(32,35),(31,37),(32,34),(38,41),(32,41)]+list(combinations(range(27,45),2))+list(combinations(range(N),2))
 for first,second in dict.fromkeys(candidates):
  if not R[first][second]:continue
  demand=(1<<first)|(1<<second)
  def witnesses():
   for kind in (0,1):
    for x,y in product(pairs(3,kind),pairs(15,kind)):
     s0=x|y|(kind<<2)|demand
     if (s0&((1<<27)-1))!=x|y|(kind<<2) or not okay(s0):continue
     T=[]
     for i in range(3):
      posmask=(7<<(27+6*i))|(7<<(15+3*i))|1
      negmask=(7<<(30+6*i))|(7<<(3+3*i))|2
      p=(s0&posmask).bit_count();n=(s0&negmask).bit_count()
      if max(n,p)>1:break
      o=[(0,1<<i)]if p==n==0 else []
      ai=[0]if p else[1<<(27+6*i+j)for j in range(3)]
      bi=[0]if n else[1<<(30+6*i+j)for j in range(3)]
      o.extend((a|b,0)for a,b in product(ai,bi)if okay(s0|a|b))
      T.append(o)
     if len(T)<3:continue
     for (s1,w1),(s2,w2),(s3,w3) in product(*T):
      z=s0|s1|s2|s3;w=w1|w2|w3
      if any((w>>i&1)and(z&W[i])for i in range(3))or not okay(z):continue
      if all(k in req for k in rows(z,w)):return True
   return False
  if not witnesses():return first,second,R[first][second]
 return None

if __name__=='__main__':
 import json,sys
 qs=json.load(sys.stdin);assert len(qs)==144
 hist=Counter()
 for i,q in enumerate(qs):
  gap=lost_pair(q);assert gap is not None,(i,'no certificate');a,b,h=gap;assert h>0;hist[(a,b,h)]+=1
 print('PASS 144/144 literal boards; a strictly positive pair demand has empty outward-word domain on each.')
 print('Witness census:',sorted(hist.items()))
