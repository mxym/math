from fields import *
def deg(E,t,z,p):
 if t==28:return 2*int(21<=p<28)
 if p==28:return int(21<=t<28)
 if t>=21:return int(t==p)if p>=21 else 2*int((t-21)in V[p])
 if p>=21:return int((p-21)in V[t])
 return (2 if t==p else int(not set(V[t])&set(V[p])))-dot(z,E.get(V[p],(0,0,0)))
def cloud(E,g,B,t,j):
 u=B[t][j];F=tuple(v for v in product(range(-3,4),repeat=3)if v>(0,0,0)and form(g,v,v)==2);f=lambda z:z+tuple(int(dot(v,z)==e)for v in F for e in(1,-1));goal=tuple(-4*i for i in u);D=len(goal)+2*len(F)
 lo=goal+sum(((0,4)if dot(v,u)>0 else(4,0)if dot(v,u)<0 else(0,0)for v in F),());hi=goal+sum(((0,4)if dot(v,u)>0 else(4,0)if dot(v,u)<0 else(1,1)for v in F),());ss=[];Z=(0,)*D
 for p in range(21):
  d=deg(E,t,u,p)
  if not d:continue
  av=[i for i,z in enumerate(B[p])if (p,i)!=(t,j)and deg(E,p,z,t)>0 and all(dot(v,u)*dot(v,z)!=1 for v in F)]
  vals={}
  for h in combinations(av,d):
   y=tuple(sorted(B[p][i]for i in h))
   if y not in vals:vals[y]=h
  if not vals:return
  opts=[(tuple(sum(a)for a in zip(*map(f,y))),h)for y,h in vals.items()]
  ss.append((p,opts))
 ss.sort(key=lambda s:len(s[1]));lb=[tuple(sum(min(v[i]for v,a in l)for p,l in ss[h:])for i in range(D))for h in range(len(ss)+1)];ub=[tuple(sum(max(v[i]for v,a in l)for p,l in ss[h:])for i in range(D))for h in range(len(ss)+1)]
 def go(h,v,q):
  if any(z+x>b or z+y<a for z,x,y,a,b in zip(v,lb[h],ub[h],lo,hi)):return
  if h==len(ss):yield frozenset(q);return
  p,L=ss[h]
  for w,u in L:yield from go(h+1,tuple(x+y for x,y in zip(v,w)),q+[(p,i)for i in u])
 yield from go(0,Z,[])
def ledger(E,g,B,t0,j0,S,raw=False):
 zero=(0,0,0);F=tuple(v for v in product(range(-3,4),repeat=3)if v>zero and form(g,v,v)==2);P=Counter()
 for t,m in enumerate(B):
  for j,z in enumerate(m):P[t,z,int((t,j)==(t0,j0)),int((t,j)in S)]+=1
 for h in range(7):
  if h in V[t0]:P[21+h,zero,0,0]=P[21+h,zero,0,1]=1
  else:P[21+h,zero,0,0]=2
 P[28,zero,0,0]=1
 rows={};rhs=[];col=[];K=sorted(P)
 def addkey(q,v):
  if q not in rows:rows[q]=len(rhs);rhs.append(v)
  return rows[q]
 for i,(t,z,c,s)in enumerate(K):
  mask=P[K[i]]
  for p in range(29):
   d=deg(E,t,z,p)
   if d:addkey(('d',i,p),mask*d)
  for k in range(3):addkey(('e',i,k),-4*mask*z[k])
  for j,v in enumerate(F):
   x=dot(v,z)
   if x or 21<=t<28:
    for e,w in zip((1,-1),((0,4)if x>0 else (4,0)if x<0 else(1,1))):addkey(('u',i,j,e),mask*w)
  addkey(('cap',i),mask*(2+12*c-s))
 for i,(t,z,c,s)in enumerate(K):
  for j in range(i,len(K)):
   p,w,d,b=K[j];cc=Counter()
   if not(deg(E,t,z,p)and deg(E,p,w,t)):continue
   if i==j and P[K[i]]<2 or c and not b or d and not s or any(dot(v,z)*dot(v,w)==1 for v in F):continue
   for h,y,q,a in ((i,z,p,w),(j,w,t,z)):
    b0=K[j][3]if h==i else K[i][3];cc[rows['d',h,q]]+=1
    for k in range(3):
     if a[k]:cc[rows['e',h,k]]+=a[k]
    for k,v in enumerate(F):
     k1=dot(v,a)
     if k1 and ('u',h,k,1)in rows:cc[rows['u',h,k,k1]]+=1
    if b0:cc[rows['cap',h]]+=b0
   col.append(tuple(cc.items()))
 return col,rhs
