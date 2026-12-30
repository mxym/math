def dot(x,y):return sum(a*b for a,b in zip(x,y))
def short(g,marked,fields,prop):
 B,L,U=map(list,zip(*(list(map(int,w.split(':')))for w in marked.split())))
 H,B0,_,Y,V,E,D=prop(g,B,17);assert B==B0
 raw=[[22 if i==j else 1 if H[i][j]<0 else 8 for j in range(17)]+[22]for i in range(17)]+[[22]*17+[99]]
 ld={b:i for i,b in enumerate(B)};eligible=[i for i,e in enumerate(E)if e==28*D or e<19*D]
 for c in fields:
  assert len(c)==18 and all(type(t)==int for t in c);p=[dot(v,c)for v in raw];w=dot(c,p);q,r=divmod(p[-1],11);assert r==0 and(q,w)in((0,28),(2,36))
  v=[(1<<j,a)for j,a in enumerate(c[:17])if a]
  def val(b):return c[-1]+sum(a for m,a in v if b&m)
  keep=[]
  for i in eligible:
   b=B[i];x=val(b);bad=False
   for t in (-2,-1,1,2):
    s=w+23*t*t+2*t*(7*x-2*q);bad|=(s<11*abs(q-t))or(q==t and 0<s<28)
   if bad:continue
   if q==0 and abs(x)==2 and E[i]!=28*D:continue
   if q==2 and x==-2 and E[i]!=28*D:
    sig=[p[j]+7*((b>>j)&1)-4 for j in range(17)]
    if not all(a in(-3,4)for a in sig):continue
    mb=sum(1<<j for j,a in enumerate(sig)if a==-3);k=ld.get(mb)
    if k is None or b&mb or(i==k and U[i]<2)or E[k]!=E[i]or val(mb)!=-2 or dot(Y[k],V[i])!=20*D-E[i]:continue
   keep.append(i)
  eligible=keep
 return eligible,H,B,Y,V,E,D,L,U
