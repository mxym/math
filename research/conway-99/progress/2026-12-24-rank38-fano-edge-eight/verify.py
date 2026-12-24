import itertools
from collections import Counter
C=itertools.combinations
T=[(0,)+t for t in C(range(1,6),2)]
ALL=set(range(6))
MSETS=[(frozenset(t),frozenset(ALL-set(t)))for t in T]
def orient(bits):
 return [ts[(bits>>i)&1] for i,ts in enumerate(MSETS)]
def rank_mod7(arr):
 # Gram over F7, upper bound rank6
 b=[r[:]for r in arr];ra=0
 for c in range(len(b[0])):
  w=next((i for i in range(ra,len(b))if b[i][c]%7),None)
  if w is None:continue
  b[w],b[ra]=b[ra],b[w];v=b[ra];d=pow(v[c]%7,-1,7)
  for i in range(ra+1,len(b)):
   x=b[i][c]*d%7
   if x:b[i]=[ (a-x*j)%7 for a,j in zip(b[i],v)]
  ra+=1
 return ra
PERMS=list(itertools.permutations(range(6)))
def orbits():
 used=set();out=[]
 for b in range(1024):
  if b in used:continue
  rs=orient(b);obs=set()
  for p in PERMS:
   rr={frozenset(p[j]for j in t) for t in rs}
   v=sum((int(k[1] in rr))<<i for i,k in enumerate(MSETS));obs.add(v)
  used|=obs;out.append((b,len(obs)))
 return out
def allgroups(R,g):
 # α on each occurrence when at least one partner; representative fix bit0 zero (per-group terminal flip).
 # slots ordered group indices; for an unselected side choose different two bits.
 Pairs=[tuple(sorted(((t if g in t else ALL-t)-{g}))) for t in R]
 slots=[[(j,0 if g in R[j] or pp[0]==h else 1)for j,pp in enumerate(Pairs)if h in pp]for h in range(6)]
 groups=[]
 for z in range(0,1024,2):
  words=tuple(sum((((z>>j)&1)^s)<<k for k,(j,s)in enumerate(pp))for pp in slots)
  if not all(w.bit_count()==2 for h,w in enumerate(words) if g!=h):continue
  groups.append((z,tuple(min(w,w^15)if h!=g else 0 for h,w in enumerate(words))))
 return groups
def completions(R,dom):
 def rec(ass,D):
  if len(ass)==6: yield tuple(a[0]for a in ass);return
  g=len(ass)
  for z in D[g]:
   D2=D.copy();b=True
   for h in range(g+1,6):
    D2[h]=[a for a in D[h]if a[1][g]!=z[1][h]]
    if not D2[h]:b=False;break
   if b:yield from rec(ass+[z],D2)
 yield from rec([],dom)

def det(A):
 A=[list(r)for r in A];d=1
 for i in range(len(A)):
  u=next((k for k in range(i,len(A))if A[k][i]%7),None)
  if u is None:return 0
  if u!=i:A[i],A[u]=A[u],A[i];d=-d
  a=A[i][i]%7;d=d*a%7;v=pow(a,-1,7)
  for k in range(i+1,len(A)):
   q=A[k][i]*v%7;A[k]=[(z-q*w)%7 for z,w in zip(A[k],A[i])]
 return d%7
def disc(M):
 for I in C(range(len(M)),6):
  d=det([[M[i][j]for j in I]for i in I])
  if d:return 1 if d in (1,2,4)else -1
 return 0

def sheets():
 for b,_ in orbits():
  R=orient(b)
  if max(sum(g in t for t in R)for g in range(6))>6:continue
  D=[allgroups(R,g) for g in range(6)]
  memo={}
  for idx,z in enumerate(completions(R,D)):
   tri=[frozenset(2*g+((z[g]>>i)&1) for g in t)for i,t in enumerate(R)]
   G=[[0 if i==j else (2+2*len(tri[i]&tri[j])) for j in range(10)]for i in range(10)]
   for omit in range(10):
    mat=tuple(tuple(row[j]for j in range(10)if j!=omit)for i,row in enumerate(G)if i!=omit)
    if mat not in memo:
     rank=rank_mod7([list(t)for t in mat]);memo[mat]=(rank<6 or rank==6 and disc(mat)==1)
    if not memo[mat]:continue
    # X tail label sets: positive triangle and negative matching
    words=[]
    for j,t in enumerate(R):
     def val(g,u):
      a=int((z[g]>>j)&1)
      if g not in t:
       partners=sorted(ALL-t-{g})
       a^=(u==partners[1])
      return 2*g+a
     grp=lambda v:tuple(tuple(sorted((val(g,h),val(h,g))))for g,h in C(sorted(v),2))
     words.append((grp(t),grp(ALL-t)))
    rows=[tri[j]for j in range(10)if j!=omit]
    k=tuple(sorted(tuple(i for i,t in enumerate(rows)if g in t)for g in range(12)))
    yield b,idx,omit,mat,k,rows,tri[omit],words


from itertools import permutations,product
def aps(k0,k1):
 # k sorted tuple of tuples of row index. bijections pi: X row labels -> Y row labels.
 nb=lambda K:[tuple(sorted(Counter(len(t)for t in K if i in t).items()))for i in range(9)]
 U,V=nb(k0),nb(k1)
 if sorted(U)!=sorted(V):return []
 C0=[tuple(t for t in range(9)if U[i]==V[t])for i in range(9)]
 order=sorted(range(9),key=lambda i:len(C0[i]))
 ans=[]
 def rec(k,mp):
  if k==9:ans.append(tuple(mp[i]for i in range(9)));return
  i=order[k]
  for j in C0[i]:
   if j in mp.values():continue
   mp[i]=j
   # compare intersections of labeled columns on mapped coordinates
   if Counter(tuple(sorted(mp[u]for u in m if u in mp))for m in k0)==Counter(tuple(u for u in m if u in mp.values())for m in k1):rec(k+1,mp)
   del mp[i]
 rec(0,{})
 return ans
def pairs(X):
 rep={}
 for b,i,o,M,K,S,Q,W in X:rep.setdefault(K,[]).append((b,i,o,S,Q,W))
 for K,Xs in rep.items():
  for L,Ys in rep.items():
   for p in aps(K,L):
    for x in Xs:
     for y in Ys:
      b,i,o,S,Q,W=x;bb,ii,oo,U,QQ,WW=y
      XL=[tuple(sorted(p[j]for j,s in enumerate(S)if v in s))for v in range(12)];YL=[tuple(j for j,s in enumerate(U)if v in s)for v in range(12)]
      # Multiset columns are all different on the survivors; general symmetric fallback not assumed.
      assert len(set(XL))==len(set(YL))==12
      perm=[XL.index(y0)for y0 in YL] # y label -> x label
      def rew(V,cols):return tuple(tuple(tuple(sorted(cols[u]for u in e))for e in grp)for grp in V)
      XX=tuple(W[j]for j in range(10)if j!=o)+(W[o],)
      wy=[rew(WW[j],perm)for j in range(10)if j!=oo]+[rew(WW[oo],perm)]
      YY=tuple(wy[j]for j in p)+(wy[-1],)
      yield S,XX,YY,tuple(perm),x[:3],y[:3],p
def trans(S,X,Y,i):
 t=S[i];par=[]
 for xx,yy0 in ((X[i][0],Y[i][1]),(X[i][1],Y[i][0])):
  par.append([(xx,yy) for yy in permutations(yy0)])
 ans=[]
 for l,r in product(*par):
  px,py=l;nx,ny=r
  mate={next(iter(t-set(z))):k for k,z in enumerate(ny)}
  m=[mate[next(iter(t-set(z)))]for z in px]
  k2req={j for j in range(9)if i!=j and not (t&S[j])}
  bs=[]
  for j,u in enumerate(S):
   if j==i:bs.append(0);continue
   av=[k for k in range(3)if not (set(px[k])|set(py[k])|set(nx[m[k]])|set(ny[m[k]]))&u]
   bs.append(sum(1<<k for k in av))
  if any(bs[j]==0 for j in k2req):continue
  # 9 pencil implies at least two (4,0) partners, all others pay fixed two seats;
  # no constraints necessary yet; accept.
  ans.append((tuple(zip(px,py))+tuple(zip(nx,ny)),tuple(m),tuple(bs)))
 return ans


def xcanon(X):
 b,i,o,M,k,S,Q,W=X
 # increasing three-group mask determines canonical row order. Store omission explicitly.
 S2=list(S);S2.insert(o,Q)
 sub=[sum(1<<(j//2) for j in t)for t in S2];best=None
 for p in PERMS:
  gs=[sum(1<<p[j]for j in range(6)if m>>j&1)for m in sub]
  order=sorted(range(10),key=gs.__getitem__)
  pre=(tuple(sorted(gs)),gs[o])
  if best and pre>best[:2]:continue
  flip={x//2:x%2 for j in reversed(order)for x in S2[j]}
  assert len(flip)==6
  m=[2*p[v//2]+(v%2^flip[v//2])for v in range(12)]
  def code(v):return sum(1<<m[z]for z in v)
  rep=pre+(tuple((code(S2[j]),tuple(sorted(code(e)for e in W[j][1])))for j in order),)
  if best is None or rep<best:best=rep
 return best
def reduceX(L):
 kept={}
 for s in L:kept.setdefault(xcanon(s),s)
 return list(kept.values())


def packed(t):
 R,m,bs=t
 W=[(sum(1<<z for z in e),sum(1<<z for z in y))for e,y in R]
 return tuple(W),tuple(m),tuple(bs)
def choicesW(t,j,common):
 R,m,B=t
 T=[(1<<k)|(1<<(3+m[k])) for k in range(3)if (B[j]>>k)&1]
 return T+([0]if common else [])
def contact(A,B,i,j,Sm,strict=False):
 F,mi,_=A;G,mj,_=B; si,sj=Sm[i],Sm[j]; comm=bool(si&sj)
 AP=choicesW(A,j,comm);BP=choicesW(B,i,comm)
 for a in AP:
  for b in BP:
   if bool(a)!=bool(b):continue
   # 4 signed quadrants give matchings between corresponding wanted rows/columns.
   fine=True;graphs=[]
   for f in (0,1):
    for g in (0,1):
     # g=0 positive iff no selected positive Y-j hit (g==1 negative iff no X-j hit)
     rx=[k for k in range(3*f,3*f+3)if not((a>>k)&1) and not(F[k][1-g]&sj)]
     cy=[k for k in range(3*g,3*g+3)if not((b>>k)&1) and not(G[k][1-f]&si)]
     if len(rx)!=len(cy):fine=False;break
     opts=[]
     for perm in permutations(cy):
      if all((F[k][0]&G[l][0]).bit_count()+(F[k][1]&G[l][1]).bit_count()<=1 for k,l in zip(rx,perm)):opts.append(tuple(zip(rx,perm)))
     if not opts:fine=False;break
     graphs.append(opts)
    if not fine:break
   if not fine:continue
   if not strict:return True
   # Confirm exact near/remote pair capacities on the actual X+Y+12 named far sites of these two lines
   for ga in product(*graphs):
    edges=[0]*12
    for d,m in ((0,mi),(6,mj)):
     for k in range(3):
      for h in range(3):
       if m[k]!=h:
        u=d+k;v=d+h+3;edges[u]|=1<<v;edges[v]|=1<<u
    for mat in ga:
     for k,l in mat:edges[k]|=1<<(l+6);edges[6+l]|=1<<k
    good=True
    F2=F+G
    for u in range(12):
     for v in range(u):
      if (F2[u][0]&F2[v][0]).bit_count()+(F2[u][1]&F2[v][1]).bit_count()+(edges[u]&edges[v]).bit_count()+((edges[u]>>v)&1)>2:
       good=False;break
     if not good:break
    if good:return True
 return False
def solve_sources(S,X,Y,ym,strict=False):
 Xm=tuple(i^1 for i in range(12));Ym=[0]*12
 for x in range(12):Ym[ym[x]]=ym[x^1]
 Sm=[sum(1<<v for v in v0)for v0 in S]
 D=[[packed(t)for t in trans(S,X,Y,i)]for i in range(9)]
 for i in range(9):
  D[i]=[t for t in D[i]if all(not any((b>>Xm[u])&1 and Xm[u]==Ym[u]for u in range(12)if a>>u&1)for a,b in t[0])]
 if not all(D):return False
 # early mandatory pairs. no need check diagram up to relabeling within anonymous neighbors
 for i,j in sorted(C(range(9),2),key=lambda q:len(D[q[0]])*len(D[q[1]])):
  vv=[(a,b)for a in D[i]for b in D[j]if contact(a,b,i,j,Sm,strict)]
  if not vv:return False
  da={a for a,b in vv};db={b for a,b in vv};D[i]=[t for t in D[i]if t in da];D[j]=[t for t in D[j]if t in db]
 return tuple(map(len,D))

if __name__ == '__main__':
    assert sum(n for _,n in orbits()) == 1024
    raw = list(sheets()); assert len(raw)==64
    hist=Counter(disc(G) for G in {r[3] for r in raw}); assert hist==Counter({1:15,0:1})
    assert len({r[3]for r in raw}) == 16
    sides = reduceX(raw); assert len(sides) == 11
    joins = list(pairs(sides)); assert len(joins) == 202
    good=0
    for k,(S,X,Y,ym,xa,ya,p) in enumerate(joins):
        if solve_sources(S,X,Y,ym,True): good+=1
    assert good == 0, good
    print('64 modular survivors, 16 literal Grams, 11 sector shapes, 202 ordered joins, zero joint survivors: PASS')
