import itertools,collections
def meet(K,ms,field):
 groups=[[w for w in ms if w&3==a]for a in (1,2,3)];D=[14-k.bit_count()for k in K];rest=[[2-(K[i]>>j&1)-(K[i]&K[j]).bit_count()for j in range(26)]for i in range(26)]
 def sides(a,hat):
  target=[rest[a][i]-(hat>>i&1)for i in range(26)]
  target[a]=D[a]-1;n=target[a];assert n==6
  if min(target)<0:return []
  P=[[i for i in range(26)if z>>i&1]for z in groups[a]]
  assert all(len(s)>=3 for s in P)
  bm=[sum(1<<k for k,u in enumerate(P)if i in u)for i in range(26)]
  ini=(1<<len(P))-1
  for i in range(26):
   if not target[i]:ini&=~bm[i]
  qs=[]
  def rec(allowed,used):
   n=target[a]
   if not n:
    if not any(target):qs.append(tuple(groups[a][j] for j in sorted(used)))
    return
   options=[]
   for i,v in enumerate(target):
    if v:
     poss=allowed&bm[i]
     if poss.bit_count()<v:return
     options.append((poss.bit_count()-v,poss.bit_count(),i,v,poss))
   _,_,i,v,poss=min(options)
   for inner in itertools.combinations((j for j in range(len(P))if poss>>j&1),v):
    new=allowed&~poss;features=[u for j in inner for u in P[j]]
    fine=True
    for u in features:
     target[u]-=1
     if target[u]==0:new&=~bm[u]
     if target[u]<0:fine=False
    if fine:rec(new,used+list(inner))
    for u in features:target[u]+=1
  rec(ini,[]);return qs
 for hh in groups[2]:
  if not all(sum((hh>>i)&1 for i in range(26)if f[i]==1)==2 for f in field):continue
  if not any(hh>>i&1 and field[0][i]+field[1][i]==1 for i in range(2,26)):continue
  L,R=sides(0,hh),sides(1,hh)
  for l,r in itertools.product(L,R):
   z=[hh,*l,*r]; cnt=collections.Counter((i,j)for m in z for i,j in itertools.combinations((k for k in range(26)if m>>k&1),2))
   if any(n>rest[i][j]for (i,j),n in cnt.items())or any(sum(m>>i&1 for m in z)>D[i]for i in range(26)):continue
   if any((x&y).bit_count()>2 for x,y in itertools.combinations(z,2)):continue
   yield z
