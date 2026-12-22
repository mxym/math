r"""
# Shared dark edge at angle two: the two basic 236 receipts cannot both have three positive edges

This is a conditional statement in the same final seven-selected-marking palette and same-host-triangle angle-two setting as the public shared-edge 26-station filter (43d18faf248fa07824144e72ece13a39b8d5115f). Not a nonexistence theorem for two marked edges in general. The definitions of the two basic genuine charge-2, cost-36 fields g=D−W and g′=D−V are in the four-image proof 559a929171448721c2ce5aca0787e6e7f31ba8eb. Each has exactly seven positive stations, all named in the 26-station board; they induce either 2K2+3 isolates or 3K2+one isolate. The two always present edges are the opposite primary edge uv and the common actual dark edge xy, with known negative caps. The only possible third edge in each case connects its two cycle-antipodes. These facts and the marked inverse are at 57c4c8c54b46df7f77472a0c93503fa3bf275b26 and 6b5e8257e508e6e55460e0bce1e07972a7f95edb.

Starting from the 677 stabilizer orbits after the 431 elementary rejections, the attached verifier generates all 26-site boards from the forced graph and all subsets of the remaining 4-by-4 entries. At each leaf, it tests both edge counts by summing the actual adjacency on the known seven positives, not by assuming any cell alignment. Exactly 49 representatives retain a (3,3) board and each has four: 196 in total. For every outside physical station name the verifier enumerates every admissible adjacency column; the 73 choices, one column per name, obey the common-neighbor and signed-field equations. Unlike a guessed fan, its x and y entries are variables and determine W,V at that station. These necessary rows are the same as the independently replayed #57/#58 proof 5fb78c784e2592dda98cd4ad708329f091aaed70. For 147 boards one equation lies outside its sum of attainable extrema, and for 49 the verifier checks a strict integer linear combination, comparing its exact RHS to the sum of per-station maxima. No LP optimization, and no choice of external-set ordering can manufacture a gap. The four residue shards return (representatives, nonempty, strict, single-row) = (170,15,15,45), (169,12,12,36), (169,11,11,33), (169,11,11,33). Full run requires Python 3 with numpy and scipy.sparse (the numbering module is embedded; no checkout is needed); run OPENBLAS_NUM_THREADS=1 python verify.py, optionally pass 0,1,2,3 individually instead. The verifier with all 49 prices embedded is the sibling -verify.py; the separately regenerated catalog binding is in 43d18faf. A relaxed feasible column assignment would not be a graph; in this conditional branch no such assignment survives.

Thus each physical source J directs at least one of its two injectively marked basic receipts into the true two-edge positive-shore substock. At most two distinguished negative-capped positive edges can be charged to each such field, giving J ≤ 2·U236[2K2+3 isolates; both positive edges negative-capped], stronger than using all 236s. This does not prove either individual output always has only two edges.
Independent complete replay of all four residue shards matched (170,15,15,45), (169,12,12,36), (169,11,11,33), (169,11,11,33), with no optimizer. Hence 677 original representatives were covered, exactly 49 with possible double-three 26-board types, all 196 candidate boards rejected by 49 integer prices and 147 direct one-row contradictions.

"""
import sys,time,itertools as it,numpy as np,collections as co
import types,base64,zlib,hashlib,json
C=types.ModuleType('numbering');exec("import numpy as np\nimport itertools as it,collections,sys\nU=range(14);S=[(a,b)for a,b in it.combinations(U,2)if a//2!=b//2];PI={e:i+15 for i,e in enumerate(S)}\ndef match(t):\n if not t:yield ();return\n for j in range(1,len(t)):\n  for p in match(t[1:j]+t[j+1:]):yield((t[0],t[j]),)+p\ndef make(u,flags,m,n):\n # flags[h]=sign at tip 2h. Zero on active axis.\n H=u//2;J=[h for h in range(7)if h!=H];c=[0]*99;T=[2*h for h in J];s=[0]*14\n for h in J:s[2*h]=flags[h];s[2*h+1]=-flags[h]\n c[1:15]=s\n pin=lambda a,b:PI[min(a,b),max(a,b)]\n for t in U:\n  if t//2!=H:c[pin(u,t)]=-s[t]\n for k,M in ((1,m),(-1,n)):\n  for a,b in M:\n   ta=2*a+int(flags[a]!=k);tb=2*b+int(flags[b]!=k)\n   c[pin(ta,tb)]=-2*k\n return tuple(c)\ndef fields(u):\n J=[h for h in range(7)if h!=u//2];mats=list(match(J));assert len(mats)==15\n for sgn in it.product((1,-1),repeat=5):\n  flags=[0]*7\n  for h,s in zip(J,(1,)+sgn):flags[h]=s\n  for m,n in it.product(mats,repeat=2):yield make(u,flags,m,n),(u,tuple(flags),m,n)\ndef first(t):\n flags=(0,1,1,1,1,1,1);m=((1,2),(3,4),(5,6));n=[m,((1,2),(3,5),(4,6)),((1,3),(2,5),(4,6))][t]\n return make(0,flags,m,n),(0,flags,m,n)\ndef gram(c,d):return sum(a*b for a,b in zip(c,d))\nTT=np.array(S)\ndef to(x): return np.array(x,dtype=np.int16)\ndef delta(t):\n a=np.zeros(99,dtype=np.int16);a[t+1]=3;a[0]=-1;a[1+(t^1)]=-1\n a[15:]=-((TT[:,0]==t)|(TT[:,1]==t)).astype(np.int16)\n return a\ndc=np.array([3]+[-1]*14+[0]*84,dtype=np.int16);du=[delta(t)for t in U]\ndef forcedDark(X,Y):\n n=99\n # Known star edges and nonedges; outside unspecified. Packed mandated edges among first 15 and others.\n ne=[0]*99;fixed=[0]*99\n for i in range(15):\n  nb=([j+1 for j in U] if i==0 else [0,1+((i-1)^1)]+[PI[e]for e in S if i-1 in e])\n  for j in nb:ne[i]|=1<<j;ne[j]|=1<<i\n  fixed[i]=(1<<99)-1\n for i in range(15,99):fixed[i]=(1<<15)-1\n def msk(x):return sum(1<<int(i)for i in np.flatnonzero(x))\n def opt(x):\n  a=list(map(int,np.flatnonzero(x==2)));b=list(map(int,np.flatnonzero(x==-2)))\n  out=[]\n  for p in it.permutations(b):\n   out.append([(i,j,int(j!=p[k]))for k,i in enumerate(a)for j in b]+[(i,j,0)for c in(a,b)for i,j in it.combinations(c,2)])\n  return out\n return ne,fixed,opt(X),opt(Y)\n\n",C.__dict__)
from scipy.sparse import coo_matrix, hstack, eye
def cores(w,ret=0):
 A=list(range(15))+D+[w];nc=len(A);I={a:j for j,a in enumerate(A)};kx=I[xp];ky=I[yn];kw=I[w];h=[sum((ne[e]>>j&1)<<I[j]for j in A)for e in A]
 def add(a,b):
  h[a]|=1<<b;h[b]|=1<<a
 for a,b,k in oa+ob:
  if k:add(I[a],I[b])
 for a in hh:add(I[int(a)],kw)
 T=[np.array([int(d[a]+s*(P[a]+R[a]))//2-3*int(a==k)+(h[I[a]]>>I[k]&1)for a in A])for s,k in ((1,xp),(-1,yn))]
 Q2=[d[A]-tt for tt in T];Q1=[(d[A]+sg*(P[A]-R[A]))//2 for sg in(1,-1)]
 def mask(a):return sum((1<<j)for j,k in enumerate(a)if k)
 F=list(zip(ff,[1]*4));F=[(f[A],q)for f,q in F]+[(q,2)for q in Q2]+[(q,1)for q in Q1]
 M=[(mask(f>0),mask(f<0),q,f)for f,q in F];NW=[(mask(s==1),mask(s==-1))for s in T]
 def check(a):
  n=h[a]
  for b in range(nc):
   if a!=b and (h[b]&n).bit_count()>2-(n>>b&1):return 0
  for im,(ps,ns,q,f)in enumerate(M):
   p=(n&ps).bit_count();nn=(n&ns).bit_count();fa=int(f[a])
   if im<4:
    if (fa<0 and (p>2 or nn)) or (fa>0 and p>(1 if A[a]in(0,1,2)else 0)) or (fa==0 and p>2):return 0
   elif nn>p+4*fa+2*q or (fa>0 and p>1):return 0
  for ps,ns in NW:
   for sg in(ps,ns):
    if sg>>a&1:
     if (n&sg).bit_count()>2:return 0
     for b in range(nc):
      if (sg&n)>>b&1 and (h[b]&sg&~(1<<a)) and (n&sg&~(1<<b)):return 0
  return 1
 # Caution on partial edge pruning: p in nn<=p+... is not yet fixed until all free edges are specified. At leaves only.
 p0=[I[j]for j in D if abs(P[j])==2 and not R[j]];r0=[I[j]for j in D if abs(R[j])==2 and not P[j]]
 ixp=[(a,b)for a,b in it.product(p0,r0)if all(k==a or k==b or (h[a]&h[k]).bit_count()+(h[k]>>b&1)<=2-(h[a]>>k&1) and (h[b]&h[k]).bit_count()+(h[k]>>a&1)<=2-(h[b]>>k&1) for k in range(nc))and (h[a]&h[b]).bit_count()<=1]
 def walk(i,bits):
  if i==len(ixp):
   if all(check(a)for a in range(nc)):yield tuple(h)
   return
  a,b=ixp[i];yield from walk(i+1,bits)
  if (h[a]&h[b]).bit_count()>1:return
  if any(k!=a and k!=b and ((h[a]&h[k]).bit_count()+(h[k]>>b&1)>2-(h[a]>>k&1) or (h[b]&h[k]).bit_count()+(h[k]>>a&1)>2-(h[b]>>k&1))for k in range(nc)):return
  add(a,b);yield from walk(i+1,bits|(1<<i));h[a]^=1<<b;h[b]^=1<<a
 yield from walk(0,0)
def fans(w,x,y):
 axesx=set(C.S[x-15]);axesy=set(C.S[y-15])
 grade=tuple(1 if i in axesx or (i^1) in axesx else 2 for i in range(14))
 Dlab=set(D)
 rem=sorted({int(a)if b==x else int(b)for a,b,k in oa+ob if k and x in(a,b)}|{w})
 assert len(rem)==4 and y in rem
 grade=list(grade)
 for a in rem:
  for i in C.S[a-15]:grade[i]-=1
 if min(grade)<0:return
 sig=int(P[x])//2
 I=[i for i in range(15,99)if i not in Dlab and i!=w and (d[i]!=-1 or P[i]==-sig or R[i]==-sig)]
 # private far sites adjacent old root u or v: must have opposite sign of corresponding centered 121.
 L=[[]for k in range(14)]
 for i in I:
  a,b=C.S[i-15];L[a].append((b,i));L[b].append((a,i))
 def go(g,sel):
  if sum(g)==0:
   cand=tuple(sorted(sel+rem));assert len(cand)==12
   yield cand;return
  k=next(i for i in range(14)if g[i]);lst=[o for o in L[k]if g[o[0]]>0 and o[0]!=k and o[1]not in sel]
  v=g[k];g[k]=0
  for line in it.combinations(lst,v):
   for h,j in line:g[h]-=1
   if min(g)>=0:yield from go(g,sel+[j for h,j in line])
   for h,j in line:g[h]+=1
  g[k]=v
 yield from go(grade,[])
def fcore(neigh,seenroots):
 # Check known c-root incidences and all mandatory original cycle edges. Other c labels not in N(x) do not belong in this calculation.
 A=set(neigh)|set(k+1 for k in seenroots)
 le={a:{b for b in A if ne[a]>>b&1}for a in A}
 for a,b,k in oa+ob:
  if k and a in A and b in A:le[a].add(b);le[b].add(a)
 return all(len(v)<=1 for v in le.values())


def sites(a):
 while a:
  b=a&-a;yield b.bit_length()-1;a-=b
allbits=(1<<99)-1
def pm(a):return sum(1<<int(i)for i in np.flatnonzero(a))


def d27(w,srow,extra=None,evec=None,probe=False):
 B=list(range(15))+D+[w];cs=len(B);S=B+([] if extra is None else [extra]);u=len(S);ss={j:i for i,j in enumerate(S)}
 G=np.array([[(v>>i)&1 for i in range(cs)]for v in srow],np.int16)
 if extra is not None:G=np.block([[G,evec[:,None]],[evec[None,:],np.array([[0]])]])
 O=[j for j in range(99)if j not in ss];rhs=12*np.eye(u,dtype=int)+2-G@G-G
 if rhs.min()<0:return 'forced'
 rv=np.array([[(v>>i)&1 for i in range(u-15)]for v in range(1<<(u-15))],np.int8)
 def di(e):return 3*(np.arange(99)==e)-np.array([ne[e]>>t&1 for t in range(99)],int)
 w0=(d+P+R)//2-3*(np.arange(99)==xp);v0=(d-P-R)//2-3*(np.arange(99)==yn);W=w0[S]+G[ss[xp]];V=v0[S]+G[ss[yn]];a=next(i for i in range(3,15)if W[i]<0);b=next(i for i in range(3,15)if V[i]<0)
 F=[(f,{},1,'121')for f in ff]+[((d+j*(P-R))//2,{},1,'129')for j in(-1,1)]
 F.extend([(w0,{xp:1},0,'028'),(-w0,{xp:-1},0,'028'),(v0,{yn:1},0,'028'),(-v0,{yn:-1},0,'028'),(d-w0,{xp:-1},2,'236'),(d-v0,{yn:-1},2,'236'),(w0+di(0)+di(a),{xp:1},2,'pivot'),(v0+di(0)+di(b),{yn:1},2,'pivot')])
 fc=[f[S]+sum((v*G[ss[s]]for s,v in ds.items()),start=0) for f,ds,q,tag in F]
 if any(np.max(abs(c))>1 for c in fc):return 'forced'
 Hs=[];As=[];group=[]; cstar=np.array(S[:15]);full=[j for j in range(15,u)if int(G[j].sum())==14]
 for ind,j in enumerate(O):
  hh0=np.array([int(ne[j]>>int(a)&1)for a in cstar]);H=np.column_stack((np.tile(hh0,(len(rv),1)),rv)).astype('int8')
  ok=(H@G+H<=2).all(1)
  for k in range(15,u):
   zz=np.flatnonzero(rhs[k,:k]==0)
   if len(zz):ok&=(H[:,k]==0)|(H[:,zz].sum(1)==0)
  if full:ok&=H[:,full].sum(1)==0
  # if extra is any original 84, its first 15 adjacencies come from its two c-ticket parents
  for f in (P,R):
   fp=(H[:,f[S]==2]).sum(1);fn=(H[:,f[S]==-2]).sum(1);v=f[j]
   if v:ok&=(fp+fn==abs(v))&((fp if v>0 else fn)==0)
   else:
    ok&=(fp<=2)&(fn<=2)
    if j>=15 and not d[j]:ok&=fp+fn<=2
  for fi,(f,ds,q,tag) in enumerate(F):
   CC=fc[fi];v=f[j]+sum((s*H[:,ss[k]]for k,s in ds.items()),start=0);np0=H[:,CC==1].sum(1);nn=H[:,CC==-1].sum(1)
   ptotal=(int((q,tag)==(1,'121'))*5 if tag=='121' else {'129':9,'028':14,'236':7,'pivot':7}[tag]);ntotal=ptotal+11*q
   ok&=(abs(v)<=1)&(nn<=np0+ptotal-int((CC==1).sum())+4*v+2*q)&(np0<=nn+ntotal-int((CC==-1).sum())-4*v-2*q)
   if tag=='121':
    ok&=(v>=0)|((nn==0)&(np0==2));ok&=(v!=0)|(np0<=2);ok&=(v<=0)|(np0==int(j<3))
   elif tag in('129','236'):ok&=(v<=0)|(np0<=1)
   else:ok&=(v<=0)|(np0<=2)
  vv=H[ok]
  if len(vv)==0:return 'empty'
  Hs.append(vv);group.extend([ind]*len(vv))
 group=np.array(group);site=np.array(O)[group];H=np.vstack(Hs);n=len(H);starts=np.r_[0,np.cumsum([len(a)for a in Hs])[:-1]]
 def viable_price(f,c,lo,hi):return
 from scipy.sparse import csr_matrix,vstack,eye,hstack
 Z=[];rr=[]
 def add(v,q):
  mi=np.minimum.reduceat(v,starts);mx=np.maximum.reduceat(v,starts);lo=int(mi.sum());hi=int(mx.sum())
  if q<lo or q>hi:raise ValueError('interval')
  if lo!=hi:Z.append(v);rr.append(int(q))
 try:
  for i in range(u):
   for j in range(i+1):add(H[:,i]*H[:,j],rhs[i,j])
  for val in(P,R):
   s=val[S];r=val[site]
   for i in range(u):
    add(H[:,i]*r, -4*s[i]-G[i]@s)
    if s[i]:
     for sg in (2,-2):add(H[:,i]*(r==sg),int(abs(s[i])*(sg*s[i]<0))-G[i]@(s==sg))
  for fi,(f,ds,q,tag)in enumerate(F):
   Cc=fc[fi];vv=f[site]+sum((s*H[:,ss[k]]for k,s in ds.items()),start=0);pp=(vv==1);nn=(vv==-1)
   add(pp,({'121':5,'129':9,'028':14,'236':7,'pivot':7}[tag])-int((Cc==1).sum()))
   for i,j in enumerate(S):
    add(H[:,i]*vv,-4*Cc[i]-2*q-G[i]@Cc)
    if tag=='121'and Cc[i]:add(H[:,i]*pp,int(2 if Cc[i]<0 else j<3)-G[i]@(Cc==1))
    if tag=='028'and Cc[i]==1 and j in(1,2,xp,yn):add(H[:,i]*pp,1-G[i]@(Cc==1))
    if tag=='236'and j in(1,2,xp,yn):add(H[:,i]*pp,1-G[i]@(Cc==1))
    if tag=='pivot'and Cc[i]==1 and j in(0,a,b):add(H[:,i]*pp,1-G[i]@(Cc==1))
 except ValueError:return 'interval'
 A=vstack([coo_matrix((np.ones(n),(group,np.arange(n))),shape=(len(O),n)),csr_matrix(np.array(Z,dtype=np.int16))]).tocsr();rhs=np.r_[np.ones(len(O)),rr]
 if probe:
  print('masks',sorted((len(aa),j)for j,aa in zip(O,Hs))[:25],flush=True)
  return Hs,O


 import base64,zlib
 rx,LL,RR=PRICES[str(num)+':'+str(ib)];a=zlib.decompress(base64.b64decode(rx));nr=len(rhs)-len(O);assert len(a)==4*nr
 la=np.frombuffer(a,dtype='<i4').astype(np.int64);A=A[len(O):].tocsr();rhs=rhs[len(O):];A.sum_duplicates();Ai=A.astype(np.int64);bb=rhs.astype(np.int64)
 assert np.array_equal(A.data,Ai.data) and np.array_equal(rhs,bb) and Ai.nnz<10000000 and np.max(abs(Ai.data))<128 and np.max(abs(la))<1000000
 v=Ai.T@la;lo=sum(int(a)*int(b)for a,b in zip(la,bb));hi=sum(int(z)for z in np.maximum.reduceat(v,starts))
 assert (lo,hi)==(LL,RR) and lo>hi;SEEN.add(str(num)+':'+str(ib));return 'EXACT'

rep={"0,1591":[[0,76],[0,79],[0,87],[0,88],[0,90],[1,76],[1,77],[1,79],[1,80],[1,81],[1,84],[1,85],[1,86],[1,87],[1,88],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,76],[3,77],[3,79],[3,80],[3,87],[3,88],[3,90],[3,96],[5,76],[5,79],[5,87],[5,88],[5,90],[5,91],[5,93],[6,76],[6,77],[6,79],[6,80],[6,87],[6,88],[6,90],[6,92],[6,93],[7,76],[7,77],[7,79],[7,80],[7,87],[7,88],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[15,87],[15,88],[15,90]],"0,1592":[[0,76],[0,77],[0,79],[0,80],[0,88],[0,89],[0,90],[0,96],[0,97],[1,76],[1,77],[1,79],[1,80],[1,81],[1,83],[1,84],[1,86],[1,88],[1,89],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,76],[3,77],[3,79],[3,80],[3,88],[3,89],[3,90],[3,96],[3,97],[4,76],[4,77],[4,79],[4,80],[4,81],[4,83],[4,84],[4,86],[4,88],[4,89],[4,90],[4,91],[4,92],[4,93],[4,96],[4,97],[5,76],[5,77],[5,79],[5,80],[5,88],[5,89],[5,90],[5,91],[5,92],[5,93],[5,96],[5,97],[6,76],[6,77],[6,79],[6,80],[6,81],[6,83],[6,84],[6,86],[6,88],[6,89],[6,90],[6,91],[6,92],[6,93],[6,96],[6,97],[7,76],[7,77],[7,79],[7,80],[7,88],[7,89],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[12,76],[12,77],[12,79],[12,80],[12,88],[12,89],[12,90],[12,96],[12,97],[13,76],[13,77],[13,79],[13,80],[13,88],[13,89],[13,90],[13,91],[13,92],[13,93],[13,96],[13,97],[15,88],[15,89],[15,90],[15,96],[15,97]],"1,1576":[[0,77],[0,79],[0,87],[0,88],[0,90],[1,77],[1,78],[1,79],[1,80],[1,81],[1,82],[1,85],[1,86],[1,87],[1,88],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,77],[3,78],[3,79],[3,80],[3,87],[3,88],[3,90],[3,91],[3,93],[5,77],[5,79],[5,87],[5,88],[5,90],[5,96],[6,77],[6,78],[6,79],[6,80],[6,87],[6,88],[6,90],[6,92],[6,93],[7,77],[7,78],[7,79],[7,80],[7,87],[7,88],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[15,87],[15,88],[15,90]],"1,1577":[[0,77],[0,78],[0,81],[0,83],[0,88],[0,89],[0,90],[0,96],[0,97],[1,77],[1,78],[1,79],[1,80],[1,81],[1,82],[1,83],[1,86],[1,88],[1,89],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[2,77],[2,78],[2,79],[2,80],[2,81],[2,82],[2,83],[2,86],[2,88],[2,89],[2,90],[2,91],[2,92],[2,93],[2,96],[2,97],[3,77],[3,78],[3,79],[3,80],[3,81],[3,82],[3,83],[3,86],[3,88],[3,89],[3,90],[3,91],[3,92],[3,93],[3,96],[3,97],[5,77],[5,78],[5,88],[5,89],[5,90],[5,96],[5,97],[6,77],[6,78],[6,79],[6,80],[6,81],[6,82],[6,83],[6,86],[6,88],[6,89],[6,90],[6,91],[6,92],[6,93],[6,96],[6,97],[7,77],[7,78],[7,79],[7,80],[7,88],[7,89],[7,90],[7,91],[7,92],[7,93],[7,96],[7,97],[10,81],[10,83],[10,88],[10,89],[10,90],[10,96],[10,97],[11,81],[11,82],[11,83],[11,86],[11,88],[11,89],[11,90],[11,91],[11,92],[11,93],[11,96],[11,97],[15,88],[15,89],[15,90],[15,96],[15,97]],"1,1607":[[0,76],[0,77],[0,78],[0,79],[0,88],[0,89],[0,90],[0,91],[0,93],[1,76],[1,77],[1,78],[1,79],[1,81],[1,82],[1,83],[1,86],[1,88],[1,89],[1,90],[1,91],[1,93],[1,96],[1,97],[1,98],[3,76],[3,77],[3,78],[3,79],[3,88],[3,89],[3,90],[3,91],[3,93],[4,76],[4,77],[4,78],[4,79],[4,81],[4,82],[4,83],[4,86],[4,88],[4,89],[4,90],[4,91],[4,93],[4,96],[4,97],[4,98],[5,76],[5,77],[5,78],[5,79],[5,88],[5,89],[5,90],[5,91],[5,93],[5,96],[5,97],[5,98],[6,76],[6,77],[6,78],[6,79],[6,81],[6,82],[6,83],[6,86],[6,88],[6,89],[6,90],[6,91],[6,93],[6,96],[6,97],[6,98],[7,76],[7,77],[7,78],[7,79],[7,88],[7,89],[7,90],[7,91],[7,93],[7,96],[7,97],[7,98],[12,76],[12,77],[12,78],[12,79],[12,88],[12,89],[12,90],[12,91],[12,93],[13,76],[13,77],[13,78],[13,79],[13,88],[13,89],[13,90],[13,91],[13,93],[13,96],[13,97],[13,98],[15,88],[15,89],[15,90],[15,91],[15,93]],"1,1638":[[0,40],[0,43],[0,59],[0,60],[0,61],[0,88],[1,40],[1,42],[1,46],[1,49],[1,51],[1,56],[1,59],[1,60],[1,67],[1,68],[1,72],[1,78],[3,40],[3,42],[3,59],[3,60],[6,40],[6,49],[6,59],[6,60],[6,68]],"1,1641":[[0,40],[0,42],[0,46],[0,49],[0,51],[0,52],[0,56],[0,59],[0,60],[0,67],[0,72],[0,78],[1,40],[1,42],[1,43],[1,46],[1,49],[1,51],[1,52],[1,56],[1,78],[1,88],[2,40],[2,42],[2,49],[2,51],[2,52],[5,40],[5,42],[5,46],[5,49],[5,51],[5,52],[5,56],[5,59],[5,60],[5,67],[5,72],[5,78],[7,40],[7,42],[7,49],[7,51],[7,52],[7,59],[7,60],[7,67],[13,40],[13,42],[13,49],[13,51],[13,52]],"2,1579":[[0,67],[0,69],[0,73],[0,87],[0,88],[0,90],[1,77],[1,78],[1,79],[1,80],[1,87],[1,88],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[3,87],[3,88],[3,90],[3,91],[3,93],[6,87],[6,88],[6,90],[6,92],[6,93]],"2,1580":[[0,67],[0,69],[0,71],[0,77],[0,78],[0,88],[0,89],[0,90],[0,96],[0,97],[1,77],[1,78],[1,79],[1,80],[1,88],[1,89],[1,90],[1,91],[1,92],[1,93],[1,96],[1,97],[2,69],[2,70],[2,71],[2,74],[2,88],[2,89],[2,90],[2,91],[2,92],[2,93],[2,96],[2,97],[3,88],[3,89],[3,90],[3,91],[3,92],[3,93],[3,96],[3,97],[6,88],[6,89],[6,90],[6,91],[6,92],[6,93],[6,96],[6,97]],"2,1610":[[0,67],[0,69],[0,70],[0,71],[0,74],[0,88],[0,89],[0,90],[0,91],[0,93],[1,76],[1,77],[1,78],[1,79],[1,88],[1,89],[1,90],[1,91],[1,93],[1,96],[1,97],[1,98],[3,88],[3,89],[3,90],[3,91],[3,93],[4,76],[4,77],[4,78],[4,79],[4,88],[4,89],[4,90],[4,91],[4,93],[4,96],[4,97],[4,98],[6,88],[6,89],[6,90],[6,91],[6,93],[6,96],[6,97],[6,98],[12,88],[12,89],[12,90],[12,91],[12,93]]}
PRICES={"0:62":["eNpjYBgFo2AUjALqAEYoHgXDG/wHgqHqdgDzbAP/",2,0],"2:62":["eNpjYBgFo2AUjIKRCRiheBQMDPgPBLQyGwBzNQP/",2,0],"4:62":["eNpjYBiagHGY2jUKRsEoGM3Hwwn8BwJamAsAbN0EAA==",3,0],"60:34":["eNpjYBgFpADG0SAYBaMAa74YzRvDH/wHgqHqdgD5IAQA",3,0],"62:34":["eNpjYBj6gHGY2jUKRsFo/hsFgwX8B4Kh6nYA/JwEAA==",3,0],"64:34":["eNpjYBi6gHGY2jUKRsEoGM3Pwxn8BwJamAsAbRkEAA==",3,0],"66:34":["eNpjYBgcgHGQ28PIMApGwSgYzQ/DD/wHgqHmZgDiFAQB",4,0],"68:34":["eNpjYBjagHGY2jUKRsFovhsFAwH+A8FQdDcA7FAEAA==",3,0],"352:34":["eNpjYBh5gJFhFIyCUUCNfDSal4Yn+A8EQ9HdAOkUBAA=",3,0],"354:34":["eNpjYBhcgHGY2TMKRsFIAKP5afiD/0AwVN0OAP0EBAA=",3,0],"356:34":["eNpjYBg8gHGY2TMKRsFwBqP5aHiC/0AwFN0NAOy4BAA=",3,0],"358:34":["eNpjYBgcgHGY2TMKRsEoGNxgtCwYOPAfCGhhLgBtgQQA",3,0],"360:34":["eNpjYBh4wEgnPfR03ygYBaNgcIDR/Dsw4D8Q0MpsAIL5BAE=",4,0],"468:5":["eNpjYBgFo2Dkgf9AAKIZoWxGHOoY0dQji6OLjQLy42HUzaOA3gAA9/IX7Q==",-8,-12],"470:5":["eNpjYBgFo2Dkgv9AAKIZoWxGHOoY0dQji6OLjQLy42EUjIbzQAMAqYsX7Q==",4,0],"472:5":["eNpjYBgFo2Dkgv9AAKIZoWxGHOoY0dQji6OLjYKRlXZGwfAJCwAdyxft",4,0],"508:7":["eNpjYBgFo2BgASMO9igYBaNg5IH/QEDLMgUAiIkEAQ==",2,0],"510:7":["eNpjYBgFo2BgASMO9igYBaNg5IH/QECr8gQAeI0EAQ==",2,0],"512:7":["eNpjYBgFo2Dkgf9AAKIZoWxGHOoY0dQji6OLjYJRMBTS/GA3c6AAAKAqF+0=",16,12],"514:7":["eNpjYBgFo2Dkgf9AAKIZoWxGHOoY0dQji6OLjYJRMBTS/GA3cyAAAEB2F+0=",16,12],"516:7":["eNpjYBgFo2Dkgf9AAKIZoWxGHOoY0dQji6OLjQLy42HU3aNgoAAAp3kX7Q==",-8,-12],"626:42":["eNpjYBgFo2Dkgv9AAKIZoWxGItShizOOBiNV4mAUjIbhQAEAaYMX7Q==",4,0],"628:42":["eNpjYBh8gJHO+kbBKBgFtMnHjFQ2bxSMAkoAABrYAAY=",2,0],"630:42":["eNpjYBgFo2Dkgv9AAKIZoWxGItShizOOBuMoGARpeKiaP1gAAF9NF+0=",16,12],"632:42":["eNpjYBgFo2Dkgv9AAKIZoWxGItShizOOBuMoGCTpeKiZPZgAAE9dF+0=",16,12],"634:42":["eNpjYBjZgHGA9I6CUTAKRsEowAT/gYCSMplQuQwAi3kEAQ==",2,0],"1:62":["eNpjYBjagHGY2jUKRsFo/hsFAwn+A8FQdDcA7GgEAA==",3,0],"3:62":["eNpjYBgFo2AUjIKRCxiheBQMDPgPBLQwFwBjPQP/",2,0],"61:34":["eNpjYBgFxALG0SAYBaMAJT+M5onhCf4DwVB0NwDo3AQA",3,0],"63:34":["eNpjYBg8gHGQ28PIMApGwSgYzRPDH/wHgqHobgDyaAQB",4,0],"65:34":["eNpjYBi6gJFhFIyCUTAKSC83RsuOgQP/gYBWZgMAeT0EAA==",3,0],"67:34":["eNpjYBhYwDiI9YyCUTAKhiYYze/0A/+BgBbmAgByzQQB",4,0],"353:34":["eNpjYBjagJFOeijRNwpGwXAEo/lh+IL/QDAU3Q0A8jgEAQ==",4,0],"355:34":["eNpjYBiZgJFhFIyCUUDN/DSap4Y/+A8EQ9XtAPlYBAA=",3,0],"357:34":["eNpjYBh5gJFhFIyCUUCNfDSal4Yn+A8EQ9HdAOkUBAA=",3,0],"359:34":["eNpjYBhYwEgnPfR03ygYBaNgaJUpo4B88B8IaGEuAHKZBAE=",4,0],"469:5":["eNpjYBgFo2Dkgf9AAKIZoWxGHOoY0dQji6OLjYJRMBjT+FAxl54AADEnF+0=",16,12],"471:5":["eNpjYBgFo2Dkgv9AAKIZoWxGHOoY0dQji6OLjQLy4mAUjIbzYAAAyWsX7Q==",4,0],"473:5":["eNpjYBgFo2Dkgv9AAKIZoWxGHOoY0dQji6OLjYKRl35Gw2HohwMArhgX7Q==",4,0],"507:7":["eNpjYBgFo4A0wIiDPQpGAT3TxmjaGwX4AAAXTAAG",2,0],"509:7":["eNpjYBgFo2BgASMO9igYBcM5LY6mdfoDABTkAAY=",2,0],"511:7":["eNpjYBgFo2Dkgf9AAKIZoWxGHOoY0dQji6OLjYKRl35Gw2H4hAMAbYcX7Q==",4,0],"513:7":["eNpjYBgFo2Dkgf9AAKIZoWxGHOoY0dQji6OLjQLy42HU3aNgoAEAZvAX7Q==",-8,-12],"515:7":["eNpjYBgFo2Dkgf9AAKIZoWxGHOoY0dQji6OLjQLK4mLU3aNgoAAA500X7Q==",-8,-12],"625:42":["eNpjYBgFo2Dkgv9AAKIZoWxGItShizOOBiPF4T/q7lEwUAAAV50X7Q==",-8,-12],"627:42":["eNpjYBjZgHGA9I6CUTAKRsEowAT/gYDc8phQmQwAe30EAQ==",2,0],"629:42":["eNpjYBgFo2Dkgv9AAKIZoWxGItShizOOBiNV4mDU3aNgoAAAl3EX7Q==",-8,-12],"631:42":["eNpjYBgFo2Dkgv9AAKIZoWxGItShizOOBiPF4T/q7lEw0AAAFxQX7Q==",-8,-12],"633:42":["eNpjYBi5gHGA9I6CUTAKRsEoYGD4DwTklr+EymAAe0kEAQ==",2,0]}
num=-1;FINAL={};SEEN=set();SHARD=int(sys.argv[1]) if len(sys.argv)>1 else -1;assert SHARD in(-1,0,1,2,3)
for key,L in rep.items():
 t,ii=map(int,key.split(','))
 ph=L[0][0]
 P=C.to(C.first(t)[0]);R=C.to(next(y for j,(y,m)in enumerate(C.fields(1))if j==ii));R*=int(np.sign(P@R));assert int(P@R)==8
 hh=np.flatnonzero((abs(P)==2)&(abs(R)==2));xp=int(next(a for a in hh if P[a]==2));yn=int(next(a for a in hh if P[a]==-2));D=sorted(np.flatnonzero((abs(P)==2)|(abs(R)==2)).tolist())
 d=C.du[0]+C.du[1];ff=[(C.dc+C.du[0]+k*P)//2 for k in (1,-1)]+[(C.dc+C.du[1]+k*R)//2 for k in(1,-1)]
 ne,fx,op,orr=C.forcedDark(P,R)
 phases=[(o,z)for o,z in it.product(op,orr) if all(k for a,b,k in o+z if {a,b}=={xp,yn})];assert len(phases)==16
 oa,ob=phases[ph]
 parents={j for i in hh for j in C.S[i-15]}
 ws=[i for i,(a,b) in enumerate(C.S,15) if a>=2 and b>=2 and a not in parents and b not in parents and i not in D]
 for ph,w in L:
  num+=1
  if SHARD>=0 and num%4!=SHARD:continue
  oa,ob=phases[ph]
  L=ne[:];dark0=set(D)
  for b,c,sg in oa+ob:
   if sg:L[b]|=1<<c;L[c]|=1<<b
  for b in hh:
   b=int(b);L[b]|=1<<w;L[w]|=1<<b

  stats=co.Counter();S0=list(range(15))+D+[w];iS={a:i for i,a in enumerate(S0)}
  for ib,srow in enumerate(cores(w)):
   G=np.array([[(v>>a)&1 for a in range(26)]for v in srow],np.int16);vs0=[]
   for sg,k in[(1,xp),(-1,yn)]:
    W=(d[S0]+sg*(P[S0]+R[S0]))//2-3*(np.array(S0)==k)+G[iS[k]]
    f=d[S0]-W;pp=f==1;assert pp.sum()==7
    vs0.append(int(G[pp][:,pp].sum())//2)
   if vs0!=[3,3]:continue
   ret=d27(w,srow);stats[ret]+=1
   print('S33',num,ib,ret,flush=True)
   assert ret in('EXACT','interval')
  assert not stats or stats=={'EXACT':1,'interval':3};FINAL[num]=dict(stats)
print('TOTAL',len(FINAL),sum(bool(v)for v in FINAL.values()),sum(v.get('EXACT',0)for v in FINAL.values()),sum(v.get('interval',0)for v in FINAL.values()))
if SHARD<0:
 assert len(FINAL)==677 and len(SEEN)==49 and SEEN==set(PRICES) and sum(bool(v)for v in FINAL.values())==49;print('PASS: both true 236 cannot have three positive edges.')
else:assert SEEN=={key for key in PRICES if int(key.split(':')[0])%4==SHARD};print('PASS shard',SHARD)
