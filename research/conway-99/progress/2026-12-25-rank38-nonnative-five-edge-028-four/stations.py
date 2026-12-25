from boards import *
from itertools import product,combinations
CATS=[]
for q in product((0,1),repeat=5):
 for sign in(-1,1):
  if sign<0 and not any(q):continue
  c=tuple(k*sign for k in q)
  for t in(1,2,3):
   x=tuple(k+t-2 for k in c)
   if max(x)<=1 and min(x)>=-1:CATS.append((0,t,c,x))
CATS +=[(1,0,(0,)*5,(0,)*5),(2,0,(1,)*5,(0,)*5)]
P5=list(combinations(range(5),2));R=(8,8,10,10,10,10,10,10,10,7)
def array(ms,p,O,P,N,extra=True):
 S0=[[int(P[i]>>k&1)-int(N[i]>>k&1)for i in range(5)]for k in range(14)]
 B=[D[m]if p==4 else ALL^D[m]for m in ms]
 rid={};rhs=[];uu=[];cols=[]
 def setr(k,b,ub=False):
  assert k not in rid;rid[k]=len(rhs);rhs.append(b);uu.append(ub)
 def col(v):
  cols.append([(rid[k],int(x))for k,x in v.items()if x])
 # F = singleton labelled, H = parent pair with capacity 1 or 2, W = blind.
 groups=[((i,),1)for i in range(14)]+[((i,7+j),2-M(i,j))for i in range(7)for j in range(7)]+[((),15)]
 for key,cap in groups:setr(('type',key),cap)
 for t,k in enumerate((26,41,4),1):setr(('t',t),k)
 for y,k in((1,20),(2,8)):setr(('shore',y),k)
 for i in range(5):
  for lab,v in [('c+',16),('c-',5),('x+',2),('x-',21)]:setr((lab,i),v)
  setr(('Wc',i),3*sum(row[i]for row in S0)-3)
  setr(('eN',i),1-ec[N[i]],True)
  for k in range(14):
   setr(('Ac',k,i),2-4*S0[k][i]-sum(S0[j][i]for j in inds(nb[k])))
   if S0[k][i]==1:setr(('N',k,i),2-pc(nb[k]&N[i]))
 for k in range(14):setr(('tquery',k),0);setr(('Ay',k),0)
 for (i,j),r in zip(P5,R):
  setr(('CC',i,j),21-r);setr(('XX',i,j),23-r)
  if r in (7,8):setr(('XP',i,j),1,True)
 for tkey,cap in groups:
  isF=len(tkey)==1;isW=not len(tkey)
  for s,t,c,x in CATS:
   if isF and (s or tuple(S0[tkey[0]])!=c):continue
   if not isF and c[3]!=c[4]:continue
   y=-1 if s==2 else (0 if s else t-2)
   if not isF and not isW:
    i,j=tkey;at=(1<<i)|(1<<j)
    if any((c[3]>c[l] and b&at) or (c[3]<c[l] and b&at!=at) for l,b in enumerate(B)):continue
    if any((P[l]&at and c[l]==1)or(pc(N[l]&at)>1 and c[l]==-1)for l in range(5)):continue
   if isW and any((c[3]-c[l])*(p*2-7)<0 for l in range(3)):continue
   d={('type',tkey):1}
   if s:d['shore',s]=1
   else:d['t',t]=1
   for i in range(5):
    d['c+',i]=c[i]==1;d['c-',i]=c[i]==-1;d['x+',i]=x[i]==1;d['x-',i]=x[i]==-1
    if isW:d['Wc',i]=c[i]
   for i,j in P5:
    d['CC',i,j]=c[i]*c[j];d['XX',i,j]=x[i]*x[j]
    if ('XP',i,j)in rid:d['XP',i,j]=(x[i]==x[j]==1)
   if isF:
    k=tkey[0];d['tquery',k]=-2*t;d['Ay',k]=3*t
    for j in inds(nb[k]):d['Ay',j]=y
   elif not isW:
    for k in tkey:
     d['tquery',k]=int(s>0);d['Ay',k]=y
     for i in range(5):
      d['Ac',k,i]=c[i]
      if ('N',k,i)in rid:d['N',k,i]=(c[i]<0)
      if c[i]==S0[k][i]==-1:d['eN',i]=d.get(('eN',i),0)+1
   col(d)
 return cols,rhs,uu
