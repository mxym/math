"""Exact replay for the adjacent one-opposition/one-opposition payment roots."""
from itertools import combinations, product, permutations
from collections import Counter
import time
P=range(4)
F=((1,1,-1,0),(1,1,0,-1),(-1,0,1,1),(0,-1,1,1))
M=((16,2,-1,-2),(2,16,-2,-1),(-1,-2,16,2),(-2,-1,2,16))
rows=(53,77,83,106,154,166,169,212)
nn=[r<<8 for r in rows]+[sum((r>>i&1)<<j for j,r in enumerate(rows)) for i in range(8)]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def automorphisms():
    idx={d:i for i,d in enumerate(nn[8:])}
    for p in permutations(range(8)):
        rr=[sum((rows[i]>>j&1)<<p[i] for i in range(8)) for j in range(8)]
        if all(r in idx for r in rr):yield p+tuple(8+idx[r] for r in rr)
auts=list(automorphisms());assert len(auts)==8
word=[]
for k in range(3):
 for a,b in product(combinations(range(8),k),combinations(range(8,16),k)):
  h=sum(1<<v for v in a+b)
  if any((nn[v]&h).bit_count()>2-(h>>v&1) for v in range(16)):continue
  if any((nn[v]&nn[t]).bit_count()>1-(nn[v]>>t&1) for v,t in combinations(a+b,2)):continue
  word.append(h)
assert len(word)==113
def fourtypes():
 for n in product((0,1),repeat=4):
  for u in product((-1,0,1),repeat=4):
   if any(n[p] and u[i]*F[i][p]==1 for i,p in product(P,repeat=2)):continue
   w=-n[0]-n[1]-u[0]-u[1]
   if w not in (0,-1) or w!=-n[2]-n[3]-u[2]-u[3]:continue
   if abs(n[2]-n[0]-u[0]+u[2])>1 or abs(n[2]-n[1]-u[0]+u[3])>1:continue
   yield n,u,w
C=list(fourtypes())
PS=[c for c in C if c[1][0]==c[1][2]!=0];QS=[c for c in C if c[1][1]==c[1][3]!=0]
assert len(PS)==len(QS)==4 and not any(c in QS for c in PS)
# Test vectors. Only positivity/charge mass debits and the charge-one floor are used.
PRICES={"10":"same","11":[[1,1,0,0,1,0,0,-1,1,0],[0,0,1,1,0,1,0,1,-1,0],[0,0,1,0,1,0,1,0,0,0],[0,0,0,1,0,1,0,1,0,0],[1,0,0,0,1,0,0,-1,1,0],[1,0,-1,-1,0,-1,0,-1,1,0],[1,1,0,0,0,0,0,-1,0,0],[1,1,0,0,0,0,-1,0,0,0],[0,0,1,0,0,0,0,0,-1,1],[1,1,-1,0,0,0,-1,-1,1,1]],"12":[[1,1,0,0,1,0,0,-1,1,0],[0,0,1,1,0,1,0,1,-1,0],[0,0,1,0,1,0,1,0,0,0],[1,0,-1,-1,0,-1,-1,-1,1,0],[1,0,0,0,1,0,0,-1,1,0],[0,0,0,1,0,1,0,1,-1,0],[1,1,0,0,0,0,-1,0,0,0],[1,1,0,0,0,0,-1,-1,1,0]],"13":[0,0,-1,0,-1,0,-1,0,0],"20":"same","21":[[1,1,0,0,1,0,0,-1,1,0],[0,0,1,1,0,1,0,1,-1,0],[1,0,0,0,1,0,0,0,1,0],[0,0,0,1,0,1,0,1,0,0],[1,1,0,-1,1,0,0,-1,1,0],[1,0,-1,-1,0,-1,0,-1,1,0],[1,1,0,0,0,0,0,-1,0,0],[0,0,1,1,0,0,0,0,-1,0]],"22":[[1,1,0,0,1,0,0,-1,1,0],[0,0,1,1,0,1,0,1,-1,0],[1,0,0,0,1,0,0,0,1,0],[1,0,-1,-1,0,-1,-1,-1,1,0],[0,0,0,1,0,1,0,1,-1,0],[1,1,0,-1,1,0,0,-1,1,0],[1,0,0,0,0,0,-1,0,0,1],[0,1,0,0,0,0,0,-1,0,1],[0,0,1,1,0,0,0,0,-1,0],[1,1,0,0,0,0,-1,-1,1,0]],"23":[-1,0,0,0,-1,0,0,0,-1],"30":[[1,1,0,0,1,1,0,-1,1,0],[1,1,0,0,0,1,-1,-1,0,0],[0,0,0,1,0,0,0,1,0,1],[1,0,-1,-1,0,0,-1,-1,1,-1],[0,1,0,0,0,1,0,-1,0,0],[0,1,0,0,0,1,0,-1,0,1],[1,1,-1,0,0,1,-1,-1,1,0],[1,1,-1,0,0,1,-1,-1,1,1]],"31":[0,0,0,-1,0,-1,0,-1,0],"32":[-1,0,1,1,0,1,1,1,-1],"33":[[1,0,0,0,1,0,0,0,1,0],[0,0,1,0,1,0,1,0,0,0],[0,0,0,1,0,1,0,1,0,1],[0,0,1,0,1,0,1,0,0,1],[1,0,-1,-1,0,-1,-1,-1,1,0],[0,0,0,1,0,1,0,1,0,0],[1,0,0,0,1,0,0,0,1,1],[1,0,-1,-1,0,-1,-1,-1,1,-1]],"00":[1,1,0,0,1,0,-1,-1,0],"01":"same","02":"same","03":[[0,0,1,1,1,1,0,1,-1,0],[1,1,0,0,1,0,-1,-1,0,0],[1,0,0,0,0,0,0,0,1,1],[0,0,1,0,0,0,1,0,0,1],[1,0,0,0,1,0,-1,0,0,0],[0,0,1,0,1,0,0,0,-1,0],[1,0,0,0,1,0,-1,0,0,1],[0,0,1,0,1,0,0,0,-1,1]]}
def dead(X,N,U,n=None,u=None):
    # X=(coefficients of d_a,...,d_q; f,g,h; optionally d_external)
    a=list(X[:6]); b=list(X[6:9]); k=0 if len(X)==9 else X[-1]
    if n is not None:
        a.append(k);NN=[list(r)+[s] for r,s in zip(N,n)]+[list(n)+[0]]
        UU=[list(v)+[t] for v,t in zip(U,u)]
    else:NN=N;UU=U
    S=range(len(a));q=sum(a);z=[3*a[j]-sum(a[i]*NN[i][j] for i in S)+sum(b[i]*UU[i][j] for i in range(3)) for j in S]
    cost=2*q*q+21*sum(i*i for i in a)-7*sum(a[i]*a[j]*NN[i][j] for i,j in product(S,repeat=2))+14*sum(b[i]*dot(a,UU[i]) for i in range(3))+sum(b[i]*b[j]*M[i][j] for i,j in product(range(3),repeat=2))
    if not q:return (cost<=24 and max(map(abs,z))>=2) or cost<0
    sg=1 if q>0 else -1
    return cost<11*abs(q)+sum(v*(v+sg) for v in z)
def eligible(i,j):
    p,q=PS[i],QS[j];N=[[0]*4+[p[0][l],q[0][l]] for l in P]+[[*p[0],0,1],[*q[0],1,0]]
    U=[[*F[h],p[1][h],q[1][h]] for h in P]
    cert=PRICES[str(i)+str(j)]
    if cert=='same':
        assert any(p[1][h]*q[1][h]==1 for h in P);return None
    if isinstance(cert[0],int):
        assert dead(cert,N,U);return None
    Y=[[3*(a==4)-N[4][a]-p[1][0]*(U[0][a]+U[2][a]) for a in range(6)],[3*(a==5)-N[5][a]-q[1][1]*(U[1][a]+U[3][a]) for a in range(6)]]
    cats=[]
    for n4,z,w in C:
        if z[0]*z[2] or z[1]*z[3]:continue
        for e,t in product((0,1),repeat=2):
            n=n4+(e,t)
            if any(n[v] and z[h]*U[h][v]==1 for h,v in product(P,range(6))):continue
            if any(dot(n,row)>2-n[l] for l,row in enumerate(N)):continue
            y=(-e-p[1][0]*(z[0]+z[2]),-t-q[1][1]*(z[1]+z[3]))
            if max(map(abs,y))>1 or any(y[h]==1 and n[4+h] for h in (0,1)):continue
            if any(y[h] and sum(n[l] for l in range(6) if Y[h][l]==y[h])>(2 if y[h]<0 else 1) for h in (0,1)):continue
            if any(sum(n[l] for l in range(6) if U[h][l]==v)>2 for h in P if not z[h] for v in (1,-1)):continue
            if any(dead(X,N,U,n,z) for X in cert):continue
            cats.append((n,z,w,y))
    return N,U,cats
def domains(h,cats,N,U):
    rr=[i for i in range(6) if U[h][i]]; ext=[i for i in range(6) if not U[h][i]];used={};out=set()
    catt={(u[h],sum(v<<k for k,v in enumerate(n))) for n,u,w,y in cats if u[h]}
    def finish():
        a=tuple(used[i] for i in rr)
        if a!=min(tuple(g[v] for v in a) for g in auts):return
        words=[[w for w in word if all((w>>y&1)==N[a][v] for v,y in used.items())] for a in ext]
        for ws in product(*words):
            if any((wi&wj).bit_count()>2-N[ext[i]][ext[j]] or (wi.bit_count()==wj.bit_count()==4 and N[ext[i]][ext[j]]) for (i,wi),(j,wj) in combinations(enumerate(ws),2)):continue
            if all((1 if y<8 else -1,sum((nn[y]>>v&1)<<j for j,v in used.items())+sum((t>>y&1)<<j for j,t in zip(ext,ws))) in catt for y in range(16) if y not in used.values()):
                out.add(tuple([used.get(i,-1) for i in range(6)]+list(ws)))
    def rec(k):
        if k==len(rr):finish();return
        a=rr[k]
        for y in (range(8) if U[h][a]>0 else range(8,16)):
            if y not in used.values() and all((nn[y]>>v&1)==N[a][j] for j,v in used.items()):
                used[a]=y;rec(k+1);del used[a]
    rec(0);return sorted(out)
def explore(i,j,e,no228=False):
    assert e==1;r=eligible(i,j)
    if r is None:print('anchor excluded',i,j);return ()
    N,U,cats=r;dd=[domains(h,cats,N,U) for h in P]
    print('boards',i,j,len(cats),tuple(map(len,dd)),flush=True)
    if not all(dd):return ()
    return cats,N,U,dd
import collections,itertools,time
class Board:
 def __init__(self,rootflags,h,decl,Us):
  self.h=h;self.loc=[];self.sig=[];self.n6=[];self.anchor={}
  for i,a in enumerate(decl[:6]):
   if a>=0:self.anchor[i]=a
  ext=dict(zip((i for i in range(6) if i not in self.anchor),decl[6:]))
  inv={a:i for i,a in self.anchor.items()};self.tag=[]
  for v in range(16):
   if v in inv:self.tag.append(inv[v]);continue
   m=sum((nn[v]>>self.anchor[i]&1 if i in self.anchor else ext[i]>>v&1)<<i for i in range(6))
   self.n6.append(m);self.sig.append(1 if v<8 else -1);self.loc.append(v);self.tag.append(-len(self.loc))
def run(ip,iq,E,no228=True,step=1000000):
 ret=explore(ip,iq,E,no228=no228)
 if len(ret)!=4:return
 cs,N,Us,Dh=ret;cmasks={tuple([sum(int(v)<<j for j,v in enumerate(c[0])),*c[1]]) for c in cs}
 Ds=[[Board(None,i,b,Us) for b in sorted(Dh[i])] for i in range(4)]
 # Orders 0=f,2=h and 1=g,3=k.
 def side(h1,h2):
  sid=[]
  for L,R in itertools.product(Ds[h1],Ds[h2]):
   # validate mutual named neighborhoods; each private vertex has complete six-anchor bits.
   bds=(L,R);n6=L.n6+R.n6;sig=L.sig+R.sig;src=[h1]*len(L.sig)+[h2]*len(R.sig)
   cnt=6+len(n6); adj=[0]*cnt;ac=[0]*cnt
   for i in range(6):adj[i]=sum(int(N[i][j])<<j for j in range(6))
   for b,off in zip(bds,(6,6+len(L.n6))):
    for j,m in enumerate(b.n6):
     for i in range(6):
      if m>>i&1:adj[i]|=1<<(off+j);adj[off+j]|=1<<i
    gmap=[v if v>=0 else off-1-v for v in b.tag]
    for j,v in enumerate(gmap):
     adj[v]|=sum(1<<gmap[k] for k in range(16) if nn[j]>>k&1)
   if any(x.bit_count()>14 for x in adj):continue
   if any((r&s).bit_count()>2-(r>>j&1) for i,r in enumerate(adj) for j,s in enumerate(adj[:i])):continue
   sid.append((bds,n6,sig,src))
  return sid
 SA=side(0,2);SB=side(1,3)
 print('sides',len(SA),len(SB),flush=True)
 stats=collections.Counter(); hashes=set(); examples=[]
 def test(A,B,match):
  stats['glues']+=1
  bd=A[0]+B[0]; # global labelling 0..5(anchors) and A privates; each B private may merge with one A's.
  al=list(range(6,6+len(A[1])));nextid=6+len(al);bl=[]
  for m in match:
   if m<0:bl.append(nextid);nextid+=1
   else:bl.append(al[m])
  adj=[0]*nextid
  for i in range(6):adj[i]=sum(int(v)<<j for j,v in enumerate(N[i]))
  for m,id in list(zip(A[1],al))+list(zip(B[1],bl)):
   adj[id]|=m
   for i in range(6):
    if m>>i&1:adj[i]|=1<<id
  names=[];ms=[];basis=[]
  for sd,m in ((A,al),(B,bl)):
   h=0
   for b in sd[0]:
    gids=[v if v>=0 else m[h-1-v] for v in b.tag] # -1 maps position h
    h+=len(b.loc); names.append(gids);ms.append(sum(1<<a for a in gids))
    local=[sum(1<<gids[k] for k in range(16) if nn[j]>>k&1) for j in range(16)];basis.append(local)
    for j,a in enumerate(gids):adj[a]|=local[j]
  if any(adj[a]&mask !=loc[j] for loc,gids,mask in zip(basis,names,ms) for j,a in enumerate(gids)):return
  stats['fixed']+=1
  if any(x.bit_count()>14 for x in adj):return
  if any((r&s).bit_count()>2-(r>>j&1) for i,r in enumerate(adj) for j,s in enumerate(adj[:i])):return
  stats['mu']+=1
  # Matching board rows to physical exterior words. Whole named-anchor status and every common deck gives determined adjacency/nonadjacency.
  fixed=[(1<<nextid)-1 if i<6 else 63 for i in range(nextid)]
  for mask,gids in zip(ms,names):
   for a in gids:fixed[a]|=mask
  for gi,mask in zip(names,ms):
   for a,row in enumerate(adj):
    if mask>>a&1:continue
    ones=sum(1<<i for i,v in enumerate(gi) if row>>v&1)
    known=sum(1<<i for i,v in enumerate(gi) if fixed[a]>>v&1)
    if not any(w&known==ones for w in word):return
  stats['unary']+=1
  raise AssertionError(('not excluded',ip,iq,E,names,adj))
 def process(A,B):
  stats['sidepairs']+=1
  ca=zip(A[1],A[3],A[2]);cb=list(zip(B[1],B[3],B[2]))
  def allowed(m,h,s,k=-1,r=0):
   D=[0]*4;D[h]=s
   if k!=-1:D[k]=r
   return tuple([m,*D]) in cmasks
  opts=[]
  for i,(m,h,s) in enumerate(ca):
   v=[j for j,(n,k,r) in enumerate(cb) if m==n and allowed(m,h,s,k,r)]
   if allowed(m,h,s):v.append(-1)
   if not v:return
   opts.append((i,v))
  optb=[allowed(m,k,r) for m,k,r in cb]
  if any(not free and not any(j in v for i,v in opts) for j,free in enumerate(optb)):return
  opts.sort(key=lambda row:len(row[1]));match=[-1]*len(cb);want=[int(M[h][k]-dot(Us[h],Us[k])) for h,k in ((0,1),(0,3),(2,1),(2,3))];score=[0]*4
  stats['options']+=1
  def rec(t):
   if t==len(opts):
    if score!=want or any(not free and match[j]<0 for j,free in enumerate(optb)):return
    test(A,B,match);return
   i,ps=opts[t]
   for j in ps:
    if j<0:rec(t+1);continue
    if match[j]>=0:continue
    idx=(A[3][i]//2)*2+B[3][j]//2
    ds=A[2][i]*B[2][j]; score[idx]+=ds;match[j]=i;rec(t+1);match[j]=-1;score[idx]-=ds
  rec(0)
 for i,A in enumerate(SA):
  for B in SB:process(A,B)
  if i and i%step==0:print('track',i,stats,flush=True)
 print('final',ip,iq,E,stats,'sample retained',len(examples),flush=True)
 return stats,examples
if __name__=='__main__':

 for i,j in product(range(4),repeat=2):run(i,j,1,False)
 print('PASS: the two one-opposition payment roots cannot be adjacent')
