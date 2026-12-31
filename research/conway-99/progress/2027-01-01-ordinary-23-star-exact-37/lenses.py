FIXED={}
NMIN=0
from itertools import combinations,combinations_with_replacement,product,permutations
from collections import defaultdict,Counter
def b2(a):return a*(a-1)//2
def group_frames(k,j):
 A=list(range(2*j))+list(range(2*j,2*(k-j),2));G={}
 for m in range(1<<k):
  hi={A[t]for t in range(k)if m>>t&1};u=sum((x^1)not in A for x in hi);q=sum(2*i in hi and 2*i+1 in hi for i in range(j))
  key=len(hi),u,q
  if key not in G:G[key]=(tuple(A),hi)
 return G
def tint(t):
 return 2 if not t[1] else t[0]
def tri(x,ed):
 return tuple(sorted((x[i],tuple(sorted((x[j],ed[min(i,j),max(i,j)])for j in range(3)if i!=j)))for i in range(3)))
def sparts(size,n):
 if len(size)==1:
  if 0<=n<=size[0]:yield (n,)
  return
 for a in range(min(size[0],n)+1):
  for r in sparts(size[1:],n-a):yield (a,)+r
from functools import lru_cache
@lru_cache(None)
def key4(tones,m):
 E0=list(combinations(range(4),2));ed={e:m>>i&1 for i,e in enumerate(E0)}
 def f(pi):
  return (tuple(tones[i]for i in pi),tuple(ed[tuple(sorted((pi[i],pi[j])))]for i,j in E0))
 return min(f(pi)for pi in permutations(range(4)))
def c3(a):return a*(a-1)*(a-2)//6
def lim3(L):
 C=Counter(L);ret={}
 for F in combinations_with_replacement(sorted(C),3):
  D0=Counter(F);n=1
  for a,i in D0.items():n*=(C[a] if i==1 else b2(C[a])if i==2 else c3(C[a]))
  if n:ret[F]=n
 return ret
def lens(du,dv,l):
 w=tuple(sorted(l));wr=tuple(sorted((a%2*2+a//2)for a in l))
 return min((du,dv,w),(dv,du,wr))
def population(k,j,m,s,level,frame):
 A,H=group_frames(k,j)[frame];G={t:(int(t in H),int((t^1)in A),int((t^1)in H),FIXED.get(t,0),FIXED.get(t^1,0))for t in A}
 # by tag T==(high/low,paired,mate-high), then actual full degree c
 N=Counter(G.values());rid={};ineq=set();need=max(0,s+2*m-k*(k-1)//2+j);rhs={'a':4*m,'b':2*m,'c':2*s,'M':m,'out':-need};ineq.add('out');cols=[]
 def add(f,obj=0):
  col=[]
  for z,x in f.items():
   if x:col.append((rid.setdefault(z,len(rid)),x))
  cols.append((col,obj))
 for T,v in N.items():rhs['pop',T]=v
 Tlist=set();pairs=Counter();triples=Counter();quartets={}
 for t in range(2,5):
  for I in combinations(A,t):
   if any((i^1)in I for i in I):continue
   K=tuple(sorted(G[i]for i in I))
   if t==2:pairs[K]+=1
   if t==3:triples[K]+=1
   if t==4:quartets[K]=1
 if (k,j)==(12,5):
  rhs['opp']=-need-2*m+50-2*NMIN;ineq.add('opp')
 for T,size in sorted(N.items()):
  high,e,mateH,fix,fixmate=T
  for a in range(1,m+1):
   if (k,j)==(12,5) and not e and a<m+need-36+NMIN:continue
   for b in range(a+1):
    for c in range(2,k-e):
     if (c>=level)!=bool(high) or (fix and c!=fix):continue
     x=3*a-b;L=lambda w:b2(w)-max(0,w-(k-j-1));u=min(c,k-2*j-(1-e))
     if c+b>k-1-e or x<c or 3*a>L(c+b) or 3*a-2*b>L(c) or x>u*((k-2-e)//2)+(c-u)*((k-3-e)//2):continue
     scope=14-k-(1-e);U=min(b,scope)
     # A single bad row cannot consume more than the whole source's available deficit.
     if scope-U>sum((14-k-int((r^1)not in A))for r in A)-need:continue
     ty=T,c;Tlist.add(ty);dd={('pop',T):1,'a':a,'b':b,'c':c,('deg',ty):c,('n',ty):x,('r',ty):a-b,('i',ty):2*b,'out':-U}
     # Each mate-pair fully present among c has two memberships, each has escape from the used 2n-x slots.
     if (k,j)==(12,5) and not e:dd['opp']=-a
     dd['mates',ty]=2*(c-j+e);ineq.add(('mates',ty))
     # Each tip eligible in the same tag neighbor set except self and active mate.
     for B,nb in N.items():
      w=nb-int(T==B)-int(e and B==(mateH,1,high,fixmate,fix))
      dd['nbr',ty,B]=-w;ineq.add(('nbr',ty,B))
     # Exact neighbor-colour degrees at every physical vertex.
     D=range(3);own=tint(T);mt=mateH;nt=[sum(v for w,v in N.items() if tint(w)==j0)-int(j0==own) for j0 in D]
     rest=[v-int(e and j0==mt) for j0,v in enumerate(nt)];gaps=k-1-e-b-c
     if gaps>b2(k)-j-m-s:continue
     for gap in sparts(rest,gaps):
      for full in sparts([v-g for v,g in zip(rest,gap)],c):
       priv=[v-g-f for v,g,f in zip(rest,gap,full)]
       near=[(color,status) for color in D for status,qty in [('m',int(e and mt==color)),('g',gap[color]),('h',full[color]),('p',priv[color])] for z in range(qty)]
       assert len(near)==k-1
       d1=defaultdict(int,dd)
       for color in D:
        d1['fdeg',ty,color]+=full[color];d1['pdeg',T,color]+=priv[color]
       for xx,yy in combinations(near,2):d1['wed',own,tuple(sorted((xx,yy)))]+=1
       for w,v in lim3([(co,g=='h')for co,g in near]).items():d1['w4',own,w]+=v
       d1['disH']+=b2(c)
       add(d1)
 for tu,tv in combinations_with_replacement(sorted(Tlist),2):
  T,c=tu;B,d=tv
  pair=tuple(sorted((T,B)))
  if not pairs[pair]:continue
  for n in range(1,(k-2-T[1]-B[1])//2+1):
   for x in range(n+1):
    for y in range(n-x+1):
     r=n-x-y
     if 2*n-x>c-1 or 2*n-y>d-1:continue
     dd=defaultdict(int); dd['pairs',pair]+=1
     for uu,i,other in ((tu,x,B),(tv,y,T)):
      v,g=uu
      for role,qty in [('deg',1),('n',n),('r',r),('i',i)]:dd[role,uu]-=qty
      dd['mates',uu]-=(int(other[1] and 2*n-i<g-1)+2*int(not other[1]));dd['nbr',uu,other]+=1
      dd['fdeg',uu,tint(other)]-=1;dd['aspriv',v,other]+=i
     dd['spine',pair]+=r
     du,dv=tint(T),tint(B)
     for nu in range(max(n+r,c+d-k),min(c-1-y,d-1-x)+1):
      N2=[0]*(k-c-d+nu)+[2]*(c-1-nu)+[1]*(d-1-nu)+[3]*nu
      assert len(N2)==k-2
      d1=dd.copy()
      d1['disby',tuple(sorted((du,dv)))]+=s-c-d+1
      for x0 in range(4):
       for x1 in range(x0,4):
        v=N2.count(x0)*N2.count(x1) if x0!=x1 else b2(N2.count(x0))
        if v:d1['lens',lens(du,dv,[x0,x1])]+=v
      add(d1,b2(n))
 for K in sorted(quartets):
  for private in set(tuple(sorted((K[i],K[l])))for i,l in combinations(range(4),2)):
   sQ=list(K)
   for q in private:sQ.remove(q)
   sp=tuple(sQ);dd=defaultdict(int);dd['M']=1;dd['spine',sp]-=1;dd['pairs',private]+=1
   for a in private:
    for b in sp:dd['aspriv',a,b]-=1
   for a,b in (private,private[::-1]):dd['pdeg',a,tint(b)]-=1
   pp=private+sp
   for inds in combinations(range(4),3):
    types=tuple(tint(pp[i])for i in inds)
    status={(i,j):('p' if inds[i]==0 and inds[j]==1 else 'h') for i,j in combinations(range(3),2)}
    which=tri(types,status);ineq.add(('take',which));dd['take',which]+=1
   for t in combinations(K,3):dd['triples',t]+=1
   q4=key4(tuple(tint(t)for t in pp),62);dd['using4',q4]+=1;ineq.add(('using4',q4))
   add(dd,0)
 # All actual unordered triples, coloured by their vertices and HH/priv/gap/mate graph.
 seen=set();lim=Counter()
 for trip in combinations(A,3):
  tones=tuple(tint(G[t])for t in trip);ee=list(combinations(range(3),2))
  original=['m' if trip[i]^1==trip[j] else '?' for i,j in ee];real=tri(tones,dict(zip(ee,original)));lim[real]+=1
  for ed in product(*[('m',)if e=='m'else('h','p','g') for e in original]):
   if ed.count('g')>b2(k)-j-m-s:continue
   key=tri(tones,dict(zip(ee,ed)))
   if key in seen:continue
   seen.add(key);dd=defaultdict(int);dd['phys-tri',real]=1
   for own,w in key:dd['wed',own,w]-=1
   dd['take',key]-=1;ineq.add(('take',key))
   tplain=tri(tones,{e:int(s=='h')for e,s in zip(ee,ed)})
   for color in range(3):dd['ext',tplain,color]+=sum(tint(G[t])==color for t in A)-tones.count(color)
   add(dd)
 # Four-set H graph extends every coloured H-triple, and all centred binomial triples.
 mk=set();rhs['disH']=b2(s)
 E0=list(combinations(range(4),2))
 for Q in combinations(A,4):
  tones=tuple(tint(G[t])for t in Q);allowed=sum((Q[i]^1!=Q[j])<<idx for idx,(i,j)in enumerate(E0))
  for ebits in range(64):
   if ebits&~allowed:continue
   mk.add(key4(tones,ebits))
 for key in sorted(mk):
  tones,bits=key;ed=dict(zip(E0,bits));dd=defaultdict(int)
  for i in range(4):
   keep=[j for j in range(4)if j!=i];q3=tri(tuple(tones[j]for j in keep),{(b,c):ed[keep[b],keep[c]]for b in range(3)for c in range(b+1,3)})
   dd['ext',q3,tones[i]]-=1
   edges=tuple(sorted((tones[j],ed[tuple(sorted((i,j)))])for j in keep));dd['w4',tones[i],edges]-=1
  dd['using4',key]-=1;ineq.add(('using4',key))
  for i,j in E0:
   if not ed[i,j]:continue
   oth=[v for v in range(4)if v not in (i,j)]
   pair=tuple(sorted((tones[i],tones[j])))
   dd['disby',pair]-=ed[tuple(oth)]
   slots=[2*ed[tuple(sorted((i,v)))]+ed[tuple(sorted((j,v)))]for v in oth]
   dd['lens',lens(tones[i],tones[j],slots)]-=1
  dd['disH']+=sum(ed[0,i]*ed[tuple(j for j in (1,2,3)if j!=i)]for i in (1,2,3))
  add(dd)
 for r,num in lim.items():rhs['phys-tri',r]=num
 for pair,v in pairs.items():rhs['pairs',pair]=v;ineq.add(('pairs',pair))
 for t,v in triples.items():rhs['triples',t]=v;ineq.add(('triples',t))
 for t in rhs:rid.setdefault(t,len(rid))
 RHS=[0]*len(rid)
 for t,v in rhs.items():RHS[rid[t]]=v
 return cols,rid,RHS,{rid[t]for t in ineq if t in rid}
