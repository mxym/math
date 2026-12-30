from pathlib import Path
from itertools import combinations
import runpy,sys
globals().update({k:v for k,v in runpy.run_path(str(sys.argv[1])).items()if not k.startswith('__')})
def masks(d,allg):
 if not allg:return local(d)
 if not d:return [0]
 if d==1:return [1<<i for i in range(8)]
 return [(1<<i)|(1<<j)for i in range(4)for j in range(4,8)]
def shapes(allg):
 for d in range(3):
  for a,b,t,extra in product(masks(d,allg),masks(d,allg),range(4),range(16)):
   for q in (combinations(range(5),t)if allg else [range(t)]):
    mask=a|(b<<8)|(sum(1<<i for i in q)<<16)|(extra<<21)
    n1,n2=(sum(mask>>i&1 for i in k)for k in(k1,k2))
    if n1 not in(0,3)or n2 not in(0,3):continue
    for fx,gx in product((-1,1)if n1==0 else(0,),(-1,1)if n2==0 else(0,)):
     v=[1-9*(mask>>i&1)for i in range(25)]+[63*fx,63*gx];v=[v[i]for i in I]
     w=[sum(a*b for a,b in zip(row,v))for row in K];sig=28*den-sum(a*b for a,b in zip(v,w))
     yield (2*d,mask,fx,gx,sig,v,w)
ls=list(shapes(0));rs=list(shapes(1));ms=vals(17,1);print('raw',len(rs),'masses',len(ms),flush=True)
def eq(x,y):
 hx,mx,fx,gx,X,vx,wx=x;hy,my,fy,gy,Y,vy,wy=y
 if (mx&my).bit_count()>2:return
 z=den-sum(a*b for a,b in zip(vy,wx));dt=X*Y-z*z;sl=hx*hx*Y+hy*hy*X-2*hx*hy*z
 if dt<0 or sl<0:return
 if sl==0:
  if dt==0:return -1
  return
 s=F(64*dt,9*den*sl)
 if s in ms and 64*X>=9*den*hx**2*s and 64*Y>=9*den*hy**2*s:return s
def form(x,s):return 64*x[4]>=9*den*x[0]**2*s
def comp(x,y,s):return form(x,s)and form(y,s)and eq(x,y)in(s,-1)
def best(t,T,s):
 global mx,witnesses,nodes
 nodes+=1
 if 1+len(t)>mx:mx=1+len(t);witnesses=(s,[row[:4] for row in [x0]+t])
 if len(t)==4:return 1
 while T:
  i=T.pop();P=[j for j in T+[i] if comp(i,j,s)]
  if best(t+[i],P,s):return 1
 return 0
mx=0;cl=Counter();nodes=0;witnesses=None
for ii,x0 in enumerate(ls):
 by={};univ=[]
 for r in rs:
  q=eq(x0,r)
  if q==-1:univ.append(r)
  elif q is not None:by.setdefault(q,[]).append(r)
 keys=ms if univ else by.keys()
 for s in keys:
  if not form(x0,s):continue
  choices=by.get(s,[])+[r for r in univ if form(r,s)]
  if choices and best([],choices.copy(),s):cl[s]+=1
print('max',mx,'cl',cl,'nodes',nodes,'ex',witnesses,flush=True)

assert len(ls)==52 and len(rs)==3643 and len(ms)==517 and mx==4 and not cl and nodes==3498
