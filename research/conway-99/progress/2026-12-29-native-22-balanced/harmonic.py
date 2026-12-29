"""Fixed rank-38 graph: build the height identities for a native 22-anchor."""
I,eq,classes=scheme(V)
def valid(q,t,h):
 for s in range(-12,13):
  for j in range(-5,6):
   nq=q+2*s-9*j;nt=t+2*s*h+22*s*s-22*j*q-44*j*s+99*j*j
   if not possible(abs(nq),nt):return False
 return True
bad={c for (q,t,h),c in I.items() if not valid(q,t,h)}
print('existing',len(classes),'extra removed',len(bad&classes),flush=True)
classes.difference_update(bad)
def iso(q,t):return not (9*t-11*q*q)%7
col=set()
for (q,t,h),c in I.items():
 if c not in classes:continue
 col.add((c,'N'))
 if iso(q,t):col.add((c,'C'))
col=sorted(col);ix={x:i for i,x in enumerate(col)};nc=len(col)
def zer():return [0]*nc
def add(A,B,coef=1):return [x+coef*y for x,y in zip(A,B)]
def ax(q,t,h,sec):
 c=I.get((q,t,h))
 if c not in classes:return []
 return [(ix[c,s],coef)for s,coef in {'C':[('C',1)],'G':[('C',1),('N',1)],'W':[('C',344),('N',1)]}[sec]if (c,s)in ix]
by=defaultdict(list)
for q,t,h in I:
 if I[q,t,h]in classes:by[q,t].append(h)
rels=[]
def rel(z):
 if any(z):rels.append(simp(z))
def moment(q,t,sec,w):
 z=zer()
 for h in by[q,t]:
  v=w(h)
  if not v:continue
  for j,coef in ax(q,t,h,sec):z[j]+=v*coef
 return z
def moments(d,j,s):
 z=zer()
 for q,t in ((0,2*j),(3,2*j+11)):
  if (q,t)in by:z=add(z,moment(q,t,s,lambda h:hp(d,9*h-22*q,1386*2*j,44)),1+bool(q))
 return z
@cache
def ah(n,d,sh,rh):
 z=zer();nr=1 if sh is None else 3;v2=9702+9*dot(rh,times(GRAM,rh))
 for (q,t),vs in projections(sh,n).items():
  hist=Counter((3//nr)*dot(w,rh) for w in vs)
  z=add(z,moment(q,t,'W',lambda h:sum(m*hp(d,9*h-22*q+i,v2*2*n,48)for i,m in hist.items())),1+bool(q))
 return z
for d in (2,4,6,8,10):
 for sh in (None,*SHIFTS):
  for rh in ((0,0,0,0),(1,2,3,1),(1,-1,1,-2),(1,0,0,0),(2,-1,-3,1),(1,-1,0,0),(0,1,1,-1),(2,1,-1,2)):
   a,b,c=(ah(n,d,sh,rh)for n in (1,2,3))
   if d==2:rel(add(b,a,48));rel(add(c,a,195804))
   else:
    u,v={4:(151740,192),6:(-99180,-552),8:(50220,432),10:(-22140,-312)}[d];rel(add(add(c,a,-u),b,-v))
 print('glue',d,'col',nc,'rel',len(rels),flush=True)
for d in (0,4,6,8,10,12,14,16):
 fr=fourier(38,d);xy=[moments(d,j,'G')for j in range(22)]+[moments(d,j*7,'C')for j in range(4)]
 for v in fr:rel([sum(h*z[j]for h,z in zip(v,xy)if h)for j in range(nc)])
 print('level7',d,'rels',len(rels),flush=True)
