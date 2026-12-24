"""Whole rank-38 polar support: exact finite checks excluding s=28 (standard Python 3.8+)."""
from itertools import combinations,product
from collections import Counter
F=list(product(range(7),repeat=2));R=(1,2,4)
DIR=[(a,b)for a,b in [(0,1)]+[(1,j)for j in range(7)]if (a*a+b*b)%7 in R]
aff=[(x,y,r)for x,y in F for r in R]
circ=[sum(1<<i for i,(x,y)in enumerate(F)if ((x-a)**2+(y-b)**2-r)%7==0)for a,b,r in aff]
lin=[sum(1<<i for i,(x,y)in enumerate(F)if (a*x+b*y-t)%7==0)for a,b in DIR for t in range(7)]
tang=[sum(1<<j for j,L in enumerate(lin)if (L&C).bit_count()==1)for C in circ]
assert all(t.bit_count()==8 and all(((t>>(7*j))&127).bit_count()==2 for j in range(4))for t in tang)
three=0
for i,j,k in combinations(range(147),3):
 a,b,c=tang[i],tang[j],tang[k]
 if (a&b)or(a&c)or(b&c):continue
 three+=1;assert aff[i][:2]==aff[j][:2]==aff[k][:2]
 assert not(circ[i]&circ[j]or circ[i]&circ[k]or circ[j]&circ[k])
 t=a|b|c
 miss=[l for l in range(28)if not (t>>l)&1]
 assert len(miss)==4 and (lin[miss[0]]&lin[miss[1]]&lin[miss[2]]&lin[miss[3]]).bit_count()==1
assert three==49
print("PASS: 147 choose 3 includes exactly 49 disjoint-tangent triples, all concentric and concurrent at the complementary four lines")
assert [(a,b)for a,b in F if all(z%7 in(0,2,5)for z in(a,b,2*(a+b),2*(a-b)))]==[(0,0)]
assert all(not(50<=u<57 and u%2 and u+7*0>=57)for u in range(50,55))
assert [(t,q)for t in range(1,10)for q in range(1,8)if 4*t==8*q and 3*t+q<=28 and t>=8]==[(8,4)]
from itertools import product,combinations
from collections import Counter,defaultdict
def antip(v):return min(v,tuple(-a%7 for a in v))
def Q(g,x,y):return sum(a*b*t for a,b,t in zip(x,y,g))%7 if len(g)==3 and type(g[0])==int else sum(x[i]*y[j]*g[i][j]for i in range(3)for j in range(3))%7
def dist(b):return 'a' if b*b%7==2 else 't' if b*b%7==1 else 'g'

def exactoutside(k,g,cc,pr):
 from collections import Counter
 target=28-len(cc);g2=(1,1,3 if k==5 else 1)
 D=[(u,z)for u,n in pr for z in product(range(7),repeat=3)if (Q(g2,z,z)+n)%7==1 and u+z==antip(u+z)]
 n=len(D); masks=[tuple(int(Q(g,u,c)!=0) for c in cc)for u,z in D]
 def gdot(x,y):return (Q(g,x[0],y[0])+Q(g2,x[1],y[1]))%7
 good=[0]*n;bad=[0]*n;compat=[0]*n;orth=[0]*n
 for i,j in combinations(range(n),2):
  h=gdot(D[i],D[j]);dt=dist(h)
  if dt=='t':continue
  if dt=='g':
   if h and masks[i]!=masks[j]:continue
   if not h and any(x and y for x,y in zip(masks[i],masks[j])):continue
   good[i]|=1<<j;good[j]|=1<<i
   if not h:orth[i]|=1<<j;orth[j]|=1<<i
  else:bad[i]|=1<<j;bad[j]|=1<<i
  compat[i]|=1<<j;compat[j]|=1<<i
 # Clique decision, dynamically removing true singular triples and exceeding 2 zero partners
 step=[0];allset=(1<<n)-1;ans=[]
 def bk(S,P,op):
  step[0]+=1
  if len(S)==target:
   if all((op&bad[i]).bit_count()==2 for i in S):return S
   return
  if P.bit_count()+len(S)<target:return
  for i in S:
   q=(op&bad[i]).bit_count()
   if q==2:P&=~bad[i]
  if P.bit_count()+len(S)<target:return
  for i in S:
   if ((op|P)&bad[i]).bit_count()<2:return
  R=P;strength=[];layer=0
  while R:
   layer+=1;Y=R
   while Y:
    b=Y&-Y;Y^=b;R^=b
    i=b.bit_length()-1;Y&=~compat[i];strength.append((i,layer))
  for i,nt in reversed(strength):
   if nt+len(S)<target:return
   b=1<<i;P^=b;PP=P&compat[i];opf=op|b
   if (bad[i]&op).bit_count()>2:continue
   for j in S:
    if good[i]>>j&1:
     # in any triple of good pairs, two nonorth edges are forbidden
     common=PP&good[i]&good[j]
     if orth[i]>>j&1:PP&=~(common&~orth[i]&~orth[j])
     else:PP&=~(common&(orth[i]^orth[j]))
   ans=bk(S+[i],PP,opf)
   if ans:return ans
 witness=bk([],allset,0)
 print('outside',k,len(cc),'pool',n,'target',target,'nodes',step[0],'witness',witness,flush=True)
 return witness

for k in [0,2,5]:
 g=((1,3,k),(3,1,3),(k,3,1));B=[v for v in product(range(7),repeat=3)if v==antip(v)and Q(g,v,v)==1]
 st=tuple(B.index(v)for v in [(1,0,0),(0,1,0),(0,0,1)])
 adj=[[dist(Q(g,x,y))for y in B]for x in B];dots=[[Q(g,x,y)for y in B]for x in B]
 def allowed(C):
  for i,j,h in combinations(C,3):
   if any(adj[u][v]!='g'for u,v in [(i,j),(i,h),(j,h)]):continue
   a,b,c=dots[i][j],dots[j][h],dots[i][h]
   if(1-a*a-b*b-c*c+2*a*b*c)%7==0:return False
  return True
 def cycles(tup):
  if len(tup)>3 and adj[tup[-1]][tup[0]]=='a':
   yield tup;return
  for j in range(len(B)):
   if j in tup or adj[j][tup[-1]]!='a' or any(adj[j][u]!='g' for u in tup[1:-1])or adj[j][tup[0]]=='t':continue
   if allowed(tup+(j,)):yield from cycles(tup+(j,))
 cycles1=list(cycles(st));sh=Counter();profiles=defaultdict(set)
 for C in cycles1:
  cc=[B[i]for i in C]
  pr=[]
  for t in product(range(7),repeat=3):
   v=[Q(g,t,u)for u in cc]
   if any(dist(a)!='g'for a in v):continue
   if any( (1-v[i]**2-v[j]**2-dots[C[i]][C[j]]**2+2*v[i]*v[j]*dots[C[i]][C[j]])%7==0 for i,j in combinations(range(len(C)),2) if adj[C[i]][C[j]]=='g'):continue
   pr.append((t,Q(g,t,t)))
  sig=tuple(sorted(Counter(v for t,v in pr).items()))
  assert exactoutside(k,g,cc,pr) is None
  sh[(len(C),sig)]+=1;profiles[(len(C),sig)].add((tuple(sorted(C)),tuple(pr)))
 print('k',k,'len',len(B),len(cycles1),'cases',sorted(sh.items()),flush=True)
