from itertools import combinations, permutations, product
from functools import lru_cache
from collections import Counter,defaultdict
import sys,time
def pc(n): return n.bit_count()
def nodes(n,m): return [i for i in range(n) if m>>i&1]
def restore(d,cc,code):
 assert d==0
 G={(i,s):[4*i+2*(s<0)+b for b in range(2)] for i in range(3)for s in (1,-1)}
 a=[0]*12
 def setblock(mask,pairs):
  for j,(x,y) in enumerate(pairs):
   if mask>>j&1: a[x]|=1<<y; a[y]|=1<<x
 for i in range(3):setblock(cc[i],product(G[i,1],G[i,-1]))
 setblock(code,[p for s in (1,-1)for i,j in combinations(range(3),2)for p in product(G[i,s],G[j,s])])
 return a,None,G
def choices(A,G,i,s):
 inds=[G[i,-s],G[(i+1)%3,s],G[(i+2)%3,s]]
 X=sum(inds,[]); lists=[]
 for m in range(64):
  ys=[X[z] for z in nodes(6,m)];b=sum(1<<z for z in ys)
  h=[pc(m>>(2*j)&3)for j in range(3)]
  if min(h[0]+h[1],h[0]+h[2])<1 or max(h[0]+h[1],h[0]+h[2])>2:continue
  # a site's selected far-neighbors induce a matching (edges have exactly one cap)
  if any(pc(A[y]&b)>1 for y in ys):continue
  if any(pc(A[x]&A[y])+1>2-(A[x]>>y&1)for x,y in combinations(ys,2)):continue
  lists.append((m,b))
 def rec(start,rs,d,used,mismatch):
  if len(rs)==6:
   if d==[2]*6 and mismatch==(2,2):yield tuple(rs)
   return
  cnt=6-len(rs)
  for k in range(start,len(lists)):
   m,b=lists[k];vs=nodes(6,m)
   if any(d[z]>=2 for z in vs)or any(d[z]+cnt-1<2 for z in range(6)if z not in vs):continue
   if any(pc(b&old)>1 for old in rs):continue
   h=[pc(m>>(2*j)&3)for j in range(3)];mm=tuple(x+(h[0]+a==2) for x,a in zip(mismatch,h[1:]))
   if max(mm)>2:continue
   dd=[v+(j in vs)for j,v in enumerate(d)]
   yield from rec(k+(pc(m)>1),rs+[b],dd,used,mm)
 return list(rec(0,[],[0]*6,0,(0,0)))



def mv(m,p):return sum(1<<v for i,v in enumerate(p)if m>>i&1)
def witness_sets(cc,key):
 A,_,G=restore(0,cc,key);sorts=list(G)
 opts=[choices(A,G,i,s) for i,s in sorts]
 pairs=list(combinations(range(12),2))
 budget=[2-(A[x]>>y&1)-pc(A[x]&A[y]) for x,y in pairs]
 one=sum(1<<t for t,q in enumerate(budget)if q<2)
 def bm(i,s):return sum(1<<x for x in G[i,s])
 def lift(g,opt):
  i,s=sorts[g]; b=sum(1<<t for t,(x,y) in enumerate(pairs)if any((m>>x&m>>y)&1 for m in opt))
  cross=[]
  for j,t in sorts:
   Q=bm(i,-s)|bm(j,s)
   cross.append(tuple(m for m in opt if (pc(m&Q)==2)==(s!=t)) if i!=j else opt)
  return b,cross
 lifts=[[lift(g,opt) for opt in os]for g,os in enumerate(opts)]
 def compatible(g,n,h,r):
  i,s=sorts[g];j,t=sorts[h];b,c=lifts[g][n];d,e=lifts[h][r]
  if b&d&one:return False
  if i==j:return not(b&d)
  X=c[h];Y=e[g];assert len(X)==len(Y)==(2 if s!=t else 4)
  if s!=t:
   Q=bm(i,-s)|bm(j,s)
   return any(all(not(a&z) and (a|z)&Q==Q for a,z in zip(X,P)) for P in permutations(Y))
  miss=3-i-j;far=G[miss,s];good=[]
  for f in far:
   Z=[z for z in nodes(12,A[f]) if z//4!=miss]
   un=[z for z in Z if not any(A[z]>>q&1 for q in Z)]
   assert len(un)%2==0
   attach=sum(any((m>>f&m>>u)&1 for m in opts[g][n]+opts[h][r])for u in un)
   good.append({1+len(un)//2-attach+t for t in (0,1) if 2*t<=2-len(un)+attach})
  return any(all(pc(a&z)<=1 for a,z in zip(X,P)) and all(sum((a>>f&z>>f)&1 for a,z in zip(X,P))in ok for f,ok in zip(far,good))for P in permutations(Y))
 @lru_cache(None)
 def ok(g,n,h,r):return compatible(g,n,h,r)

 allsets=set()
 def dfs(dom,once,twice,sel):
  if not dom:allsets.add(tuple(sel[g]for g in range(6)));return
  g=min(dom,key=lambda j:len(dom[j]))
  for n in dom[g]:
   b=lifts[g][n][0]
   if b&twice:continue
   D={j:[r for r in dom[j]if ok(g,n,j,r)]for j in dom if j!=g}
   if all(D.values()):dfs(D,once|b,twice|(b&once),{**sel,g:n})
 dfs({g:[r for r,ss in enumerate(opt)if all(pc(m&bm(sorts[g][0],-sorts[g][1]))<=1 for m in ss)]for g,opt in enumerate(opts)},0,0,{})
 return A, opts, allsets


def orbit_data(A,opts):
 ids=[{tuple(sorted(ms)):i for i,ms in enumerate(os)}for os in opts];out=[]
 for pi in permutations(range(3)):
  for flip in (0,1):
   gg=[2*pi[g//2]+(g%2^flip)for g in range(6)]
   for bt in range(64):
    p=[2*gg[x//2]+(x%2^(bt>>(x//2)&1))for x in range(12)]
    if any(mv(A[x],p)!=A[p[x]]for x in range(12)):continue
    ix=[[ids[gg[g]][tuple(sorted(mv(v,p)for v in ss))]for ss in os]for g,os in enumerate(opts)]
    out.append((gg,ix))
 return out


def calc(k):
 A,opts,F=witness_sets((6,6,6),k);G=orbit_data(A,opts);rep=[]
 while F:
  o=next(iter(F));O=set()
  for gg,ix in G:
   z=[0]*6
   for i in range(6):z[gg[i]]=ix[i][o[i]]
   O.add(tuple(z))
  assert O<=F;F-=O;rep.append(min(O))
 return A,opts,sorted(rep)

def strong(A,opts):
 def gaxis(g):return g//2
 def sign(g):return 1-2*(g%2)
 def mask(i,s):return 3<<(4*i+2*(s<0))
 @lru_cache(None)
 def cc(z):
  L=[2-(z>>f&1)-pc(A[f]&z)for f in range(12)]
  return sum(1<<f for f,l in enumerate(L) if l<=0),sum(1<<f for f,l in enumerate(L)if l<=1)
 @lru_cache(None)
 def pair(g,h,og,oh):
  i,j=g//2,h//2;s,t=sign(g),sign(h);U,V=opts[g][og],opts[h][oh]
  X=[v for v,m in enumerate(U)if i==j or (pc(m&(mask(i,-s)|mask(j,s)))==2)==(s!=t)]
  Y=[w for w,n in enumerate(V)if i==j or (pc(n&(mask(j,-t)|mask(i,t)))==2)==(s!=t)]
  assert len(X)==len(Y)
  allowed=[set(w for w in Y if pc(U[v]&V[w])<=int(i!=j and s==t)and not(cc(U[v])[0]&V[w] or cc(V[w])[0]&U[v]))for v in X]
  if not all(allowed):return None
  far=[];Good=[]
  if i!=j and s==t:
   miss=3-i-j;far=nodes(12,mask(miss,s))
   for f in far:
    cross=[w for w in nodes(12,A[f])if w//4!=miss]
    pend=[w for w in cross if not any(A[w]>>r&1 for r in cross)]
    att=sum(any(m>>f&m>>w&1 for m in U+V)for w in pend)
    Good.append({1+len(pend)//2-att+t0 for t0 in (0,1)if 2*t0<=2-len(pend)+att})
  R=[0]*12;hit=False
  for q in permutations(Y):
   if any(w not in al for w,al in zip(q,allowed)):continue
   if any(sum((U[v]>>f&V[w]>>f)&1 for v,w in zip(X,q))not in ok for f,ok in zip(far,Good)):continue
   hit=True
   for v,w in zip(X,q):R[v]|=1<<w;R[6+w]|=1<<v
  return R if hit else None
 def test(o):
  m=sum((list(opts[g][o[g]])for g in range(6)),[]);L=[[None]*3 for _ in m]
  for g,h in combinations(range(6),2):
   P=pair(g,h,o[g],o[h])
   if P is None:return 1
   for i in range(6):
    if P[i]:L[g*6+i][h//2]=[h*6+y for y in nodes(6,P[i])]
    if P[i+6]:L[h*6+i][g//2]=[g*6+y for y in nodes(6,P[i+6])]
  rows=[]
  for v in range(36):
   dom=[];n0,n1=cc(m[v])
   for tpl in product(*L[v]):
    x,y,z=(m[u]for u in tpl);xy=x&y;yz=y&z;zx=z&x
    if (x|y|z)&n0 or (xy|yz|zx)&n1 or xy&z or max(pc(xy),pc(yz),pc(zx))>1:continue
    dom.append(tpl)
   if not dom:return 2
   rows.append(dom)
  live=True
  while live:
   live=False;D=[[False]*36 for _ in m]
   for v,rr in enumerate(rows):
    for x,y,z in rr:D[v][x]=D[v][y]=D[v][z]=True
   for v in range(36):
    rr=rows[v];q=[r for r in rr if all(D[w][v]for w in r)]
    if not q:return 3
    if len(q)<len(rr):rows[v]=q;live=True
  # Slot bitsets let us test every compatible pair exactly. Counters and data
  # generated by stages 1..3 above are not used as prescribed answers.
  inc=[[0]*36 for _ in m]
  for v,rr in enumerate(rows):
   for j,tpl in enumerate(rr):
    for w in tpl:inc[v][w]|=1<<j
  live=[(1<<len(rr))-1 for rr in rows]
  def filter_row(v,row,D):
   x,y,z=row
   for w,op in enumerate(D):
    if w==v:continue
    e=w in row;B=inc[w];others=op&B[v] if e else op&~B[v]
    if not others:return False
    cap=2-int(v//12==w//12)-pc(m[v]&m[w])-e
    if cap<0:return False
    a,b,c=B[x],B[y],B[z]
    forbidden=(a|b|c)if cap==0 else ((a&b)|(b&c)|(c&a))if cap==1 else (a&b&c)
    if not others&~forbidden:return False
   return True
  def build(v):
   for j,r in enumerate(rows[v]):
    if live[v]>>j&1 and filter_row(v,r,live):yield j
  changed=True
  while changed:
   changed=False
   for v in range(36):
    n=sum(1<<j for j in build(v))
    if not n:return 4
    if n!=live[v]:live[v]=n;changed=True
  return 0
 return test
def prices(A,opts,weights):
 sx=lambda x:1-2*(x//2%2);masks=[];rows=[];ps=list(combinations(range(12),2))
 caps=tuple(2-(A[x]>>y&1)-pc(A[x]&A[y])for x,y in ps)
 for s in (1,-1,0):
  for f in range(4096):
   T=nodes(12,f);delta=[sum(sx(x)for x in T if x//4==i)for i in range(3)]
   if max(abs(s-v)for v in delta)>1 or any(pc(z&f)>2-(f>>x&1)for x,z in enumerate(A)):continue
   if any(q==0 and (f>>x&f>>y)&1 for (x,y),q in zip(ps,caps)):continue
   m=[f>>x&1 for x in range(12)]
   masks.append((s,f,delta));rows.append([int(s==ss)for ss in (1,-1,0)]+m+[s*u for u in m]+[m[x]*m[y]for x,y in ps])
 nbits=len(rows);allc=(1<<nbits)-1
 bads=[sum(1<<i for i,row in enumerate(rows)if sum(row[j]*p for j,p in yy)<0)for yy in weights]
 forb=[sum(1<<j for j,(s,f,d)in enumerate(masks)if (f>>x&f>>y)&1)for x,y in ps]
 # Per signed class use physical row degree restriction and private cap when far contacts are already fixed.
 good6=[];inc=[];fw=[]
 for g,opts0 in enumerate(opts):
  oc=[];ic=[];fw0=[];sg=1-2*(g%2)
  for ss in opts0:
   classdata=[]
   for j,(s,f,d)in enumerate(masks):
    nc=1+sg*(s-d[g//2])
    if any(pc(z&f)>2 for z in ss):
     classdata.append(None);continue
    if nc==0:
     classdata.append((0,));continue
    a=tuple(sorted({z for z in ss if pc(z&f)<=1 and all(pc(A[y]&f)<2-(f>>y&1)for y in nodes(12,z))}))
    if nc==1:classdata.append(a or None);continue
    if len(a)==0:classdata.append(None);continue
    ok=any(x!=y and not(x&y)for x in a for y in a) # masks never empty, identical masks cannot pair
    classdata.append((0,) if ok else None)
   oc.append(classdata)
   ic.append([sum((z>>x&z>>y)&1 for z in ss)for x,y in ps])
   own=3<<(4*(g//2)+2*(g%2==0))
   fw0.append([sg*sum((z>>x)&1 for z in ss if not z&own) if sg==sx(x)and g//2!=x//4 else 0 for x in range(12)])
  good6.append(oc);inc.append(ic);fw.append(fw0)
 @lru_cache(None)
 def polar(i,o,t):
  u=good6[2*i][o];v=good6[2*i+1][t]
  return sum(1<<q for q,(a,b)in enumerate(zip(u,v))if a and b and any(not(x&y)for x in a for y in b))

 base=[5,5,38]+[5]*12+[3*sx(x)for x in range(12)]+list(caps)
 const=[sum(base[j]*c for j,c in yy)for yy in weights]
 tcost=[[[sum((fw[g][i][j-15]if 15<=j<27 else inc[g][i][j-27]if j>=27 else 0)*c for j,c in yy)for yy in weights]for i in range(len(oo))]for g,oo in enumerate(opts)]
 @lru_cache(None)
 def frag(g,t):
  a=inc[g][t]
  return sum(1<<j for j,v in enumerate(a)if v)
 def instance(o):
  once=0;twice=0
  for g,t in enumerate(o):
   aa=frag(g,t);twice|=once&aa;once|=aa
  needed=polar(0,o[0],o[1])&polar(1,o[2],o[3])&polar(2,o[4],o[5])
  for j,cap in enumerate(caps):
   if cap==0 or (cap==1 and (once>>j)&1)or (cap==2 and (twice>>j)&1):needed&=~forb[j]
  for i,(y,bad)in enumerate(zip(const,bads)):
   if not bad&needed and y<sum(tcost[g][t][i]for g,t in enumerate(o)):return True
  return False
 return instance

PRICES=[[[20,1],[22,-1],[65,-1],[67,1],[72,1],[78,-1]],[[16,1],[18,-1],[27,-1],[29,1],[38,1],[48,-1]],[[23,1],[25,-1],[87,-1],[89,1],[90,1],[92,-1]],[[15,1],[18,-1],[27,-1],[28,1],[39,1],[48,-1]],[[5,3],[14,6],[15,1],[16,1],[17,2],[18,-2],[20,3],[22,-3],[25,-3],[26,3],[27,-2],[29,1],[39,1],[48,-3],[53,-3],[55,-3],[56,-9],[65,-3],[67,3],[72,3],[78,-3],[86,-6],[88,3],[89,-3],[90,3],[91,-3],[92,-6]],[[24,1],[26,-1],[87,-1],[89,1],[90,1],[92,-1]],[[5,4],[16,1],[17,2],[18,-1],[19,2],[21,-2],[23,2],[25,-2],[27,-1],[28,-2],[29,1],[48,-2],[51,-4],[54,-2],[55,-4],[56,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-2],[89,2],[90,2],[92,-2]],[[19,1],[21,-1],[65,-1],[67,1],[72,1],[78,-1]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[21,-1],[23,1],[25,-1],[38,-2],[40,-1],[44,-1],[47,-1],[52,-1],[54,-1],[55,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[89,1],[90,1],[92,-1]],[[4,4],[5,1],[15,2],[16,-3],[18,-1],[19,3],[21,-3],[27,-3],[28,1],[29,1],[38,-2],[40,-4],[41,-4],[45,-4],[48,-2],[52,-1],[53,-1],[56,-1],[65,-3],[67,3],[72,3],[78,-3]],[[5,3],[15,1],[16,1],[17,2],[18,-2],[19,2],[21,-2],[24,2],[26,-2],[27,-2],[29,1],[39,1],[48,-3],[51,-3],[53,-3],[56,-3],[65,-2],[67,2],[72,2],[78,-2],[87,-2],[89,2],[90,2],[92,-2]],[[4,4],[15,1],[16,-2],[18,-2],[19,2],[21,-2],[23,4],[25,-4],[27,-2],[28,1],[29,1],[38,-2],[40,-4],[41,-4],[44,-4],[48,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-4],[89,4],[90,4],[92,-4]],[[7,1],[9,1],[19,-1],[21,1],[23,1],[25,-1],[30,-1],[42,-1],[57,-1],[66,-2],[68,-1],[81,-1],[87,-1],[89,1],[90,1],[92,-1]],[[5,3],[15,1],[16,1],[17,2],[18,-2],[23,3],[25,-3],[27,-2],[29,1],[39,1],[48,-3],[52,-3],[54,-3],[55,-3],[87,-3],[89,3],[90,3],[92,-3]],[[4,1],[5,1],[16,-1],[17,1],[23,1],[25,-1],[38,-2],[41,-1],[44,-1],[47,-1],[54,-1],[55,-1],[87,-1],[89,1],[90,1],[92,-1]],[[4,1],[5,1],[27,-1],[28,-1],[29,1],[38,1],[39,-1],[41,-1],[44,-1],[45,-1],[48,-1],[51,-1],[52,-1],[56,-1]],[[3,1],[5,1],[15,-1],[17,1],[19,1],[21,-1],[23,1],[25,-1],[28,-2],[30,-1],[37,-1],[51,-1],[54,-1],[55,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[89,1],[90,1],[92,-1]],[[5,4],[16,1],[17,2],[18,-1],[19,2],[21,-2],[23,4],[25,-4],[27,-1],[28,-2],[29,1],[48,-2],[51,-4],[54,-4],[55,-4],[65,-2],[67,2],[72,2],[78,-2],[87,-4],[89,4],[90,4],[92,-4]],[[7,1],[9,1],[19,-1],[21,1],[23,1],[24,1],[25,-1],[26,-1],[30,-1],[42,-1],[57,-1],[66,-2],[68,-1],[82,-1],[87,-2],[89,2],[90,2],[92,-2]],[[7,1],[9,1],[19,-1],[21,1],[23,1],[24,1],[25,-1],[26,-1],[30,-1],[42,-1],[57,-1],[66,-2],[69,-1],[81,-1],[87,-2],[89,2],[90,2],[92,-2]],[[5,4],[15,2],[17,2],[18,-1],[19,4],[21,-4],[24,2],[26,-2],[27,-2],[29,1],[38,-2],[39,1],[48,-2],[51,-4],[53,-4],[56,-4],[65,-4],[67,4],[72,4],[78,-4],[87,-2],[89,2],[90,2],[92,-2]],[[5,4],[15,2],[17,2],[18,-1],[19,2],[21,-2],[23,4],[25,-4],[27,-2],[29,1],[38,-2],[39,1],[48,-2],[51,-4],[54,-4],[55,-4],[65,-2],[67,2],[72,2],[78,-2],[87,-4],[89,4],[90,4],[92,-4]],[[5,1],[28,-1],[29,1],[48,-1],[51,-1],[52,-1],[56,-1]],[[4,1],[5,3],[15,1],[17,2],[18,-1],[19,2],[21,-2],[24,3],[26,-3],[27,-2],[29,1],[38,-1],[40,-1],[46,-1],[48,-2],[51,-3],[53,-3],[56,-3],[65,-2],[67,2],[72,2],[78,-2],[87,-3],[89,3],[90,3],[92,-3]],[[4,2],[5,2],[15,1],[16,-1],[17,1],[18,-1],[19,1],[21,-1],[23,2],[25,-1],[26,-1],[27,-2],[29,1],[38,-1],[40,-2],[44,-2],[45,-2],[46,-1],[48,-2],[51,-2],[54,-1],[55,-2],[56,-2],[65,-1],[67,1],[72,1],[78,-1],[87,-2],[88,1],[89,1],[90,1],[91,1],[92,-2]],[[4,2],[5,2],[15,1],[16,-1],[17,1],[20,1],[22,-1],[23,1],[26,-1],[27,-2],[29,1],[38,-1],[39,-1],[41,-2],[44,-1],[45,-2],[46,-2],[48,-1],[52,-2],[54,-1],[55,-1],[56,-2],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[88,1],[91,1],[92,-1]],[[4,1],[5,1],[17,1],[18,-1],[19,1],[21,-1],[23,1],[26,-1],[27,-1],[29,1],[38,-1],[41,-1],[44,-1],[45,-1],[48,-1],[51,-1],[54,-1],[56,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[88,1],[91,1],[92,-1]],[[5,4],[15,2],[17,2],[18,-1],[19,2],[21,-2],[24,4],[26,-4],[27,-2],[29,1],[38,-2],[39,1],[48,-2],[51,-4],[53,-4],[56,-4],[65,-2],[67,2],[72,2],[78,-2],[87,-4],[89,4],[90,4],[92,-4]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[21,-1],[23,1],[25,-1],[38,-2],[40,-1],[43,-1],[45,-1],[55,-1],[56,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[89,1],[90,1],[92,-1]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[20,1],[21,-1],[22,-1],[23,1],[26,-1],[38,-2],[41,-1],[44,-1],[45,-1],[46,-1],[51,-1],[54,-1],[56,-1],[65,-2],[67,2],[72,2],[78,-2],[87,-1],[88,1],[91,1],[92,-1]],[[4,1],[27,-1],[29,1],[39,-1],[41,-1],[44,-1],[45,-1]],[[4,4],[15,1],[16,-2],[18,-2],[20,2],[22,-2],[23,4],[25,-4],[27,-2],[28,1],[29,1],[38,-2],[41,-4],[42,-4],[44,-4],[48,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-4],[89,4],[90,4],[92,-4]],[[4,4],[15,1],[16,-2],[18,-2],[19,4],[21,-4],[27,-2],[28,1],[29,1],[38,-2],[40,-4],[43,-4],[45,-4],[48,-2],[65,-4],[67,4],[72,4],[78,-4]],[[4,1],[5,1],[17,1],[18,-1],[19,1],[21,-1],[24,1],[26,-1],[27,-1],[29,1],[38,-1],[41,-1],[45,-1],[46,-1],[48,-1],[51,-1],[53,-1],[56,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[89,1],[90,1],[92,-1]],[[4,2],[5,1],[15,1],[16,-1],[18,-1],[20,1],[22,-1],[23,2],[25,-2],[27,-2],[29,1],[41,-2],[42,-2],[44,-2],[48,-2],[51,-1],[54,-1],[55,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-2],[89,2],[90,2],[92,-2]],[[4,1],[5,1],[17,1],[18,-1],[23,1],[25,-1],[27,-1],[29,1],[38,-1],[41,-1],[44,-1],[45,-1],[48,-1],[52,-1],[54,-1],[55,-1],[87,-1],[89,1],[90,1],[92,-1]],[[4,1],[5,1],[17,1],[18,-1],[19,1],[21,-1],[23,1],[25,-1],[27,-1],[29,1],[38,-1],[41,-1],[44,-1],[45,-1],[48,-1],[51,-1],[54,-1],[55,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[89,1],[90,1],[92,-1]],[[5,3],[15,1],[16,1],[17,2],[18,-2],[19,2],[21,-2],[23,3],[25,-3],[27,-2],[29,1],[39,1],[48,-3],[51,-3],[54,-3],[55,-3],[65,-2],[67,2],[72,2],[78,-2],[87,-3],[89,3],[90,3],[92,-3]],[[5,3],[15,1],[16,1],[17,2],[18,-2],[19,2],[21,-2],[24,3],[26,-3],[27,-2],[29,1],[39,1],[48,-3],[51,-3],[53,-3],[56,-3],[65,-2],[67,2],[72,2],[78,-2],[87,-3],[89,3],[90,3],[92,-3]],[[5,3],[15,1],[16,1],[17,2],[18,-2],[19,3],[21,-3],[24,2],[26,-2],[27,-2],[29,1],[39,1],[48,-3],[51,-3],[53,-3],[56,-3],[65,-3],[67,3],[72,3],[78,-3],[87,-2],[89,2],[90,2],[92,-2]],[[4,1],[18,-1],[27,-1],[29,1],[40,-1],[44,-1],[45,-1],[48,-1]],[[4,2],[5,2],[15,1],[16,-1],[17,1],[18,-1],[19,1],[20,1],[21,-1],[22,-1],[23,2],[25,-1],[26,-1],[27,-2],[29,1],[38,-1],[41,-2],[44,-2],[45,-2],[46,-1],[48,-2],[51,-2],[54,-1],[55,-2],[56,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-2],[88,1],[89,1],[90,1],[91,1],[92,-2]],[[4,4],[15,1],[16,-2],[18,-2],[19,2],[21,-2],[24,4],[26,-4],[27,-2],[28,1],[29,1],[38,-2],[40,-4],[45,-4],[46,-4],[48,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-4],[89,4],[90,4],[92,-4]],[[4,4],[15,2],[16,-2],[17,-1],[19,2],[21,-2],[23,2],[25,-2],[27,-4],[28,1],[29,2],[39,-2],[40,-2],[41,-4],[44,-4],[48,-1],[65,-2],[67,2],[72,2],[78,-2],[87,-2],[89,2],[90,2],[92,-2]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[21,-1],[23,1],[25,-1],[38,-2],[40,-1],[43,-1],[44,-1],[51,-1],[54,-1],[55,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[89,1],[90,1],[92,-1]],[[7,1],[9,1],[19,-1],[21,1],[24,1],[26,-1],[30,-1],[42,-1],[57,-1],[66,-2],[69,-1],[82,-1],[87,-1],[89,1],[90,1],[92,-1]],[[4,4],[15,1],[16,-2],[18,-2],[19,2],[21,-2],[23,4],[25,-4],[27,-2],[28,1],[29,1],[38,-2],[40,-4],[44,-4],[47,-4],[48,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-4],[89,4],[90,4],[92,-4]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[20,1],[21,-1],[22,-1],[24,1],[25,-1],[38,-2],[40,-1],[45,-1],[47,-1],[52,-1],[53,-1],[55,-1],[56,-1],[65,-2],[67,2],[72,2],[78,-2],[87,-1],[88,1],[91,1],[92,-1]],[[4,2],[5,2],[16,-1],[17,1],[18,-1],[19,1],[21,-1],[24,1],[25,-1],[27,-1],[28,-1],[29,1],[38,-1],[41,-2],[44,-1],[45,-2],[47,-1],[48,-2],[51,-2],[53,-2],[55,-1],[56,-2],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[88,1],[91,1],[92,-1]],[[5,4],[15,2],[17,2],[18,-1],[19,4],[21,-4],[23,2],[25,-2],[27,-2],[29,1],[38,-2],[39,1],[48,-2],[51,-4],[55,-4],[56,-4],[65,-4],[67,4],[72,4],[78,-4],[87,-2],[89,2],[90,2],[92,-2]],[[4,4],[15,1],[16,-2],[18,-2],[23,4],[25,-4],[27,-2],[28,1],[29,1],[38,-2],[41,-4],[44,-4],[45,-4],[48,-2],[87,-4],[89,4],[90,4],[92,-4]],[[4,2],[5,2],[15,1],[16,-1],[17,1],[18,-1],[19,1],[20,1],[21,-1],[22,-1],[23,1],[24,1],[25,-2],[27,-2],[29,1],[38,-1],[40,-2],[44,-2],[45,-2],[47,-1],[48,-2],[52,-2],[53,-1],[55,-2],[56,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-2],[88,1],[89,1],[90,1],[91,1],[92,-2]],[[4,2],[5,2],[16,-1],[17,1],[18,-1],[20,1],[22,-1],[24,1],[25,-1],[27,-1],[28,-1],[29,1],[38,-1],[41,-2],[44,-1],[45,-2],[47,-1],[48,-2],[52,-2],[53,-2],[55,-1],[56,-2],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[88,1],[91,1],[92,-1]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[21,-1],[23,1],[26,-1],[38,-2],[40,-1],[44,-1],[45,-1],[46,-1],[51,-1],[54,-1],[56,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[88,1],[91,1],[92,-1]],[[5,4],[15,2],[17,2],[18,-1],[19,4],[21,-4],[23,4],[25,-4],[27,-2],[29,1],[38,-2],[39,1],[48,-2],[51,-4],[54,-4],[55,-4],[65,-4],[67,4],[72,4],[78,-4],[87,-4],[89,4],[90,4],[92,-4]],[[5,1],[28,-1],[29,1],[48,-1],[51,-1],[52,-1],[55,-1]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[21,-1],[24,1],[26,-1],[38,-2],[40,-1],[45,-1],[46,-1],[51,-1],[53,-1],[55,1],[56,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[89,1],[90,1],[92,-1]],[[4,3],[5,2],[17,2],[18,-3],[19,2],[21,-2],[23,3],[25,-1],[26,-2],[27,-3],[29,3],[38,-2],[41,-3],[44,-3],[45,-3],[48,-3],[51,-2],[54,-2],[56,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-3],[88,2],[89,1],[90,1],[91,2],[92,-3]],[[4,4],[15,1],[16,-2],[18,-2],[23,4],[25,-4],[27,-2],[28,1],[29,1],[38,-2],[41,-4],[44,-4],[47,-4],[48,-2],[87,-4],[89,4],[90,4],[92,-4]],[[4,3],[15,2],[16,-2],[17,-1],[18,-1],[19,2],[21,-2],[24,3],[26,-3],[27,-3],[28,1],[29,1],[40,-3],[45,-3],[46,-3],[48,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-3],[89,3],[90,3],[92,-3]],[[4,4],[15,1],[16,-2],[18,-2],[19,4],[21,-4],[23,4],[25,-4],[27,-2],[28,1],[29,1],[38,-2],[40,-4],[43,-4],[44,-4],[48,-2],[65,-4],[67,4],[72,4],[78,-4],[87,-4],[89,4],[90,4],[92,-4]],[[4,2],[5,2],[15,1],[16,-1],[17,1],[19,1],[21,-1],[23,1],[26,-1],[27,-2],[29,1],[38,-1],[39,-1],[40,-2],[44,-1],[45,-2],[46,-2],[48,-1],[52,-2],[54,-1],[55,-1],[56,-2],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[88,1],[91,1],[92,-1]],[[4,2],[5,2],[15,1],[16,-1],[17,1],[18,-1],[19,1],[21,-1],[23,1],[24,1],[25,-2],[27,-2],[29,1],[38,-1],[40,-2],[44,-2],[45,-2],[47,-1],[48,-2],[51,-2],[53,-1],[55,-2],[56,-2],[65,-1],[67,1],[72,1],[78,-1],[87,-2],[88,1],[89,1],[90,1],[91,1],[92,-2]],[[4,2],[5,1],[17,1],[18,-2],[23,2],[25,-1],[26,-1],[27,-2],[29,2],[38,-1],[41,-2],[44,-2],[45,-2],[48,-2],[54,-1],[55,-1],[56,-1],[87,-2],[88,1],[89,1],[90,1],[91,1],[92,-2]],[[4,3],[15,2],[16,-2],[17,-1],[18,-1],[20,2],[22,-2],[23,3],[25,-3],[27,-3],[28,1],[29,1],[41,-3],[42,-3],[44,-3],[48,-2],[65,-2],[67,2],[72,2],[78,-2],[87,-3],[89,3],[90,3],[92,-3]],[[4,1],[5,1],[16,-1],[17,1],[19,1],[21,-1],[24,1],[25,-1],[38,-2],[40,-1],[45,-1],[47,-1],[51,-1],[53,-1],[55,-1],[56,-1],[65,-1],[67,1],[72,1],[78,-1],[87,-1],[88,1],[91,1],[92,-1]]]
def verify(k):
 A,opts,rr=calc(k);f=strong(A,opts);p=prices(A,opts,PRICES)if k==6710937 else lambda o:False;c=Counter();q=Counter();st=time.time()
 for i,o in enumerate(rr):
  r=f(o);price=p(o);c[r]+=1;q[bool(r),price]+=1
  if i%10000==9999:print('progress',k,i+1,dict(c),round(time.time()-st,2),flush=True)
 print('VERIFIED',k,len(rr),dict(c),dict(q),flush=True)
 assert (len(rr),c[0])==({6710886:(7403,1048),6710937:(38316,3996)}[k])
 if k==6710937:assert q[True,True]+q[False,True]==24945
if __name__=='__main__':
 for k in map(int,sys.argv[1:]or [6710886,6710937]):verify(k)
