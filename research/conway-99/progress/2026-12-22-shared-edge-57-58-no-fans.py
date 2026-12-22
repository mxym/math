r"""
# Excluding full 26-site representatives without choosing either star
In the terminal seven-type rank-38 pattern (no genuine 018, 026, 024, 228 or 230), consider the same-host-triangle, angle-two 121 pair with two common dark sites forming an actual edge xy. Here c,u,v are the old host triangle, c the shared main endpoint, and w is the cap of xy. Use public coordinate/phase coverage of commit 43d18faf248fa07824144e72ece13a39b8d5115f, and the field translations and isolated-edge proofs of commits 559a929171448721c2ce5aca0787e6e7f31ba8eb and 45b3b60d0d0f392d86f50e8895972d6ad6eb255c. Exactly two full original representatives are certified by this specific packet: #57 / #58 have (t,ii,phase)=(0,1591,15) and w=87 / 88 respectively. There is no restriction on the choice of N(x) or N(y).
Let S be the 26 stations N[c] plus the ten distinct old dark sites and w. The entire board generator from the earlier public note is embedded: codegrees, signed degree counts, roots and the chosen dark-cycle phases restrict the 16 potentially new edges between the four exclusive dark sites of the first center and the four of the second. All 16 are either explicitly impossible or binary-enumerated using monotone bounds. Each input has exactly four surviving full S boards. The old-field positive shores used for the incremental count d_−≤d_++4f+2q are fully contained in S: at an external z the centered values vanish except possibly a private root wing (one ±1 entry), on which D=−1, and new center or common dark sites themselves are in S.
For every remaining named z try all binary incidence columns on the 11 non-c-star sites of S. The first 15 bits are the literal fixed old-star ticket. Let H denote a proposed mask, s=H_x, t=H_y, and d_j=(3I−A)e_j. With doubled centers P,R oriented as usual, D=d_u+d_v, put W0=(D+P+R)/2−3e_x and V0=(D−P−R)/2−3e_y. Then for external z, W(z)=W0(z)+s and V(z)=V0(z)+t. On S itself the adjacency bits are known exactly from the board. Thus all of W,−W,V,−V, D−W, D−V, W+d_c+d_a and V+d_c+d_b are column observables; a,b are the unique negative active c-tips in W,V. Also include the four actual 121 signed fields and the two fields (D±(P−R))/2. Reject any column giving a nonunit value to a proven signed-unit field, violating local codegrees or field count bounds. For a unit charge q, norm m field f the positive population is (m−11q)/2 and negative population (m+11q)/2. When not normalized to units P,R are separately handled by the old dark-C6 equations. For each field set the known residual budget d_N−d_P=4f+2q and each positive/negative shore outside S count; this is a bound, not an assumption that different rows are independent. A positive 129 shore has at most one positive neighbor without 228. A basic translated 236 positive shore is a matching plus isolates (public explicit formula); a pivot 236 positive shore and either sign of 028 have positive degree at most two by the connected-four-site translation. A 121 has only its main positive edge, its negative stations have exactly two positive and zero negative neighbors, and a zero station has at most two positive neighbors. The probe need not assume any claim made for the entire graph.
For any actual completion choose its mask once at every named external z. The Gram sum ∑_{z∉S} H_z H_zᵀ must equal 12I+2J−G−G². Impose every entry, total charge populations, the signed neighbor equations at stations in S, old C6 incidence equations, and the mandatory isolated-positive-edge degree incidences just cited. This gives Aλ=b with each external name choosing a convex combination of its masks. For any integer multiplier y, yb must not exceed sum over the 73 names z of max over their mask options h of (yA)_{z,h}. The verifier checks violation by integer arithmetic. Core 57, four pairs (yb,upper) = (11266,29),(6818,16),(10978,5),(16084,16). Core 58: (8046,14),(7605,54),(7599,35),(15481,7). A pass excludes all physical extensions of both original representatives, not just particular fan pairs. The input key is checked by core enumeration. Different representatives still have feasible relaxations; this is not a proof of the whole shared-edge branch. Run OPENBLAS_NUM_THREADS=1 python verify.py. Requires NumPy and SciPy sparse only, with no optimizer invocation, files or downloads during replay.
Independent full no-optimizer replay exactly matched all eight strict certificate pairs, and the four complete boards per representative. This is a complete exclusion of those two representatives without fixing either fan; it does not exclude further representatives.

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
 key=str(num)+':'+str(ib);rx,LL,RR=PRICES[key];rbuf=zlib.decompress(base64.b64decode(rx));assert len(rbuf)==4*len(rhs)
 la=np.frombuffer(rbuf,dtype='<i4').astype(np.int64);A.sum_duplicates();Ai=A.astype(np.int64);rhs0=rhs.astype(np.int64)
 assert np.array_equal(A.data,Ai.data) and np.array_equal(rhs,rhs0)
 assert A.nnz<100000000 and max(abs(A.data))<128 and max(abs(la))<1000001
 vv=Ai.T@la;left=sum(int(x)*int(y)for x,y in zip(la,rhs0));right=sum(int(x)for x in np.maximum.reduceat(vv,starts))
 assert (left,right)==(LL,RR) and left>right
 print('EXACT',num,ib,left,right);return 'EXACT'

PRICES={"57:0":["eNqlVTFIXEEQ3X8pLNJJCovjuvRWgikuYJEicMIVNkKwsVG4wjRX28RKm6skClYisQgoSHKFgpVoSGMj2CbRdAnRgJi/63vuLn92//67Ih8es7szO/tmZ2f+9ROlxv4Zc10hJX5rK6WNh5zPZ8Wc34QxRg355oDdAXb09z/7u9g/5+Rqbu08x8PEWXfOhvJrVsRYFX+sf6EsOO6Lsy7z8G4bibi8bhbn9oyVTSH9edsiH70sxBvoFDAJfzM1pSiVk5ynchz7ePRrrA+518vnLs/1Wsh7rCKmHvzJWGRs1K9ru4/+ZGx9jN9nheT6FOQN5i0XywVw7zif4Y4bOs2L+l1TyBnox935bewhp0Vt9ftY+wifx7D5Bp8tHd7ZYcSrL/SeFzleuHPJz8dHfuS5gfFsHtaZ5Ec57nh6frQhx33nl7zIjzzJl/4+qPBNErcmhFwfAQ8vidFakbu603l5F/GVtTCoL3C8VyvGf3R53zB/KdDmXKftBvW2XybkX1XfVT5O8jTXWH7Jyr2UWDHVvbSjwlqXmBL99VPifX8GL5OX8yPnr3WZDzGqwz0T0R1919W56ajheZLyGL63fC0NyIOvtZjrjgm5/EDMa3hfB67HHiX4vMttrZzmYR78+CXOYY++dPplt74JLIg+/hb6n0A74klfSyInTYxfIV9dwUGp8v+iEb2RurOZjt6Xx1PWOGJ9hvW/xv7b4jtedTF0gCv21qjv34h+9QBqy9kA",11266,29],"57:1":["eNqNVTFIXEEQ3X8SgiGEhHASIkHSCDZXBCQEbL1CsLEVsUojFlp5hY1gkZAiYKEEUiSC7TUHNhYBu5DOQ87OQnJ8tIgJwUb/rvPcGXb+3q36YZid3dm3b2Z29ucDxry4ci5XWgS2iKFv1Ppx7Psh8/ap9XMjxn8bND/rnGvQfJcx5Ft3wYbPjPEY8Zp8WLsN4679C1f+DOHcVbGtsk8z2ie2jjmVK73+r/AxN2zw6Zdb0THXM+dxwHfXej2stOxruhADcthxQcs8xh8rxhywzyDJk0rgCrwJ9j8i/DkS0S8pjj2qYZu0zH+isx+RfqrieFsJNRL5Rfu0nBSe9yvy7dJ50Gsm2IL13nk8nesq+bWVnsr82bCrpuwLaXFOW4rXUBZyfuaCBtZ0EXjvu3LNagP+Pj3n3B2ourUjbjlzE05VU6675gSOO1HOwFFzg54uwnn7rhwnOIFbTd094Sj2NmFqwb7HVPP/NI6lTtw6fH9w18a4r8aiHviDepr+70bcIz+J/zsan/P8t0QPxBi5qkncZ8k9iR6dz+6/NzWXwpfxA953oxX3+Kx11ZvLpjcXHZeOGWJt7zrsSfUuLBbB59iWecyoO4e3ZZzXl9S5DbUHb/554t0D10Pby/UHyess/V7KeDGRp358c353MP7ivGBuhTGeqfi/2zLOJcmU7cWGXDCOYK5GPSk107ylH74mYvys/P9ST0G6vIY8v2GJ+cBGD+LdeMh8pc+21P/kd+Y5ITe6bpsqv8CouzI27ohgo9+vAeAf1lY=",6818,16],"57:2":["eNqFldGRgzAMRE3ymwJohwJSwBVwVV0BFEABbicF8JnAZQfesFHkxDMeG1uWV6u1uJ1L6e/rOuwj/fb8/lmPb/XybHXf65OROd/TsnXNr11pNtlcluOOrH3z8e3872O7A1v50pqwaoy2rGETufFY6fLLnvyra17tnNaiP2zp2BFvHDkvbPjN+IKPzA+YpwSz44Crv9O25qOfI88eZ/TFeism4vDcEAN7zqHry+ORnbRL/uK+25Ejco6+p+Xgo+5adj043ogNTNzFPpjY9xgdl/MELnQEDo016MzPOHfefF05ZHScMSbXE11n4HU2TSvG1pvxtcvSfkuf3pjbjCXfG8tnPxFTvJe5MCrOiLU1p17GvVhb+6QewLVrptV1T+TXa0+Ld9ea29Rg63U/44VYYy1xGzQxmH6otRnGDK/rjrNz936XcoTmauLT35D78/egOMbyem+mI/4LLV6dW/+veJ79/fCeyYNrwmPgHwmnw/nQJXqYu1euuSfWanz/Ayv3UtM=",10978,5],"57:3":["eNqNVT1LA0EQ3bu0AbETLIQ09wNErK0lYJfGTgg2IogINnZ2aY50KUUQGwlIwM7GLs21aQQJATsRJI13u+5jd9jZvT0TYZjLfLx9Ozsz7qVCbJVKfbbiOibwTSujSWB/Vc5WSKVulInvCSHa+rdo+EMM/NCrYpr86+RDg9tPYmzElX4TfqZ5D5U5b6jiNYC8MYx16sdjn4TLCbmCD8d4aDm+dE+Oj+99beeyY9/1Wpr643um9W3pfMh7VA4rVjOSO51zoG3I7Up3F8LJlH/HGBbuxe9C8W3p53Ef5DD1NclYx5wHteVYOG+i+/SE1YxjzbX09fco8kYD7cu1PmX1AdYqXsRnXPo8OL+JnR3MS4jRZ3WFjCzO3PrBJ7f8iBPH5sJreiacJj44n2aWbNBNPRbWl/dPrN+vUofJ7V/Cf9/YzHBfGEdnLmQ9NsS5SJpx+PvsVqb/oXu2B9+DOcxUve8vq/o52I3Tyq/FIPXPxlmbFq+Q9ftS3kbExnctr1e4a5r21rHlugw4dmS9v7fZ2wlRr+NzEq/tr8YqpMNG3yykzytTzf9flrav0SsQ9P93aTBpFjqR98/+2deU07V7/ohxwRy9pH7NsDf4XgvxgHUv3f3Ql5DYDuP5H2yPoPfwxjmbQdofM+FmLNzHsT4mX27rRtjw/QFrZZf4",16084,16],"58:0":["eNqNVTFIAzEUzZ1DwaGzg6BQUOjm5uYgCA4FB6GCW6GCcwsOgoOgIDi4CRU62UHo5CIIBQuChYJuBYduDoKgiw6F3n3fNwmXpLmrB4+f/Ly8+//fz+WViObGRK+wnZjofUYIDfabEHj6it93+MNYrvMaz/VY27qY/mh+2to0jQpl79fg+FiLofPM0tWctUAIhqnD+FB1cOvVMXhmDX11NZ+bUIgWchkBlyTzLsfS8vxZ7TunRP8usNEAfxPIY88K9ErKz5bnblyMbmyDfS94R0/NS8A+9NgWKcl/PpRxD4zcFvEeEwfYswxej3MTif8skHOtlcO4oOLLBdJXxN6rMLG8NlT2C/zdiOiB+0Px3zA/AQ7ByYV2jqdYb1JiK0bMtbGctyOZ2zb0VoFD+Nbgu/XULE2PbU1xrg29Py1YjncD/paw+ykf+PN9C2WeX4r/ZOR7BP8Q4FyPFb9p9K2u7XdgI82v8d+z5I617o9zTvR/Ro8/nTWTa/qz1n3nrkC2rsvx7fWdUZ+Gm2NWDUzeReiPW49nyN5TJH+802qyij5g/NUhsuPkHm6TXStf/lnwxT6C7ihK/vtubcdYm40nv7WIJfjuuAenG2XH4ft3rqs+3owmv6tbI+6LTsr3cjGA3o5xn+yRv1erTo074D2S/zzoM1kX9vdcAGcLWCG7xguG9hLG3+ruKQNV595I68GG0ijE6WeWdX8Bz4S7DA==",8046,14],"58:1":["eNqNVT1IXEEQfu8CcogBFUmicDFFGn8KGwlcJXYpLAykEQIpbARTXCBoLyJXnAYCKWKhCJLKWgJaCZIDISJeLATB5k5CujQpfLv5xp3hzdu3j/jgY3ZnZ2bnd990Yu3AgyiaBn1ya+0N1hrE+2ncmUD4v5X8Z5vXp32ddTtR8UcyIl8k8z8bpD8R3f/rMMTX0HdsnT86lrrKRcvLFeGPSXMwHzu9hSSNjzAGPC+l+zbkNHpx75BJ+SXINpm22aa29w68QehoXMTOB6pdFTE0E8eX/ReOaw90lm36fhjoTEHmg3VnTeVLO05jrqoaiW9ncRa/OAePoH8QpXzZi24Dd83FWVvfTJYecl1GsF9U9egrOX+oL0mmAplnsPUD+2vPX01Jd4f7/0jVrwwe6dPXBXsfQV8n2Tn4ZFL6kGW3bX5eCOTPPMs0ee7ofFnJSb8JrSGmv9wrk549ygfVs6Z66SXu3khSGeoDDeL1GNcfBMqZUEJF9X+VUfFqq+db09Da19O+lb25ELlN4JbrOhmwoXWK7vT5vr8vEOuWst8qiMOfNd9+kVzIr2GT1ad5XOfaNXhuWzb/Bksdia4FarGTZH3zfXgM3f0oHEOoVnLm95u2WeH3MfS/IDqD83Gb9+lrnL3rxITzq982WX9Hri7VjOteqptw3q4hc84+vQLtT/L1ozmSt2UpzsZB+zFev0E89Cau2HDf+vsr4JRl9b/maaBX7/4d3AvvOa61QM1WEwc6f6vO+1UPdIM/6s3WLsci99Gs/wMM4JcP",7605,54],"58:2":["eNqNVDFIHUEQvT0tgiBEEPObL2L3o2AVi18FUoWYJsRGsAsEJL8wIFoLFiJiIFWqhF+lDQREQ0AICB8LRYiCnQhqgnax826dx85kZ/fu1IXHzM7Ovp3Z2Z3zriS5uLb2XElgI3d6jWzPrbU1XsOALjKG7Jf5cu7kWVI94KN5y8ZdHPfZr+MDFyDzeGxbzyX7ZI/memT8+mOlA+PEMc53d8D3+Scv3hn2acCvkTv7Ee1/kbpzRXazz4qK44T8NB5aZ5c89JrOqa7y2Sdejb+ZtTOJn/8gfSD1Uuo8RWurNszplGwaOXHtkU9K+zpsm7POr2M8F2JrqvjEJjWCnFVnP4nqeqDeEvzWsvBtfsy97DXh2/hiQ643xt1PJ3Oc+AcLah1oJqHE/l9c43bmfYeI6wHNn6k3Nalik/8mEuMbv6d3ZGswp2G+nxQL/uuQ8TXsJ/sH0nfV3R3SuobEA70v9XboAEad0WTo96L/t+iLpP9m2zTFtdMV1g/4xLl2myJHLK+ieQzJtVbip2sd9yWRqMO09baRW3iqYi476z6xLGWhX5vv5TNh1ZbnG/P3mjC+TZp/rcj1th4t6/OK72VSzKEsH/SVelIeZ9U9/u8znDP+VTsL49R6yxT3j5H/Fp0LoO/0cAzSV2V/i2v2muzHfN4w4RXhbep8xrIw1lm2f0/La4AzLqP+qeUE8z3lOuI89DzgLLqrwShn9MIF8pnnuN9n7n7+0Xw9cX1N8mpx32rk1TWFHLXFNyH8+Os3oZSUXQ==",7599,35],"58:3":["eNqNVauSgzAUDTBThULt70RVrVpVVbWK7+EDUFVVqCp+p2pVVWchyxlyhkO4MMvMnST3xbmv5Fk49/EbwlNWJfBI3RjCK3NOiTaf2dYe53Kcbb/c/gcd0O1A5z8+juyB5x4WfOd8putkB7pMsscQAnSxJx88xl/JHlTHeL+HxS9lae7gU/OjMv6LxLze3LKCgPch/1Kf6dfEfzBO2GG9hHWtdUV+lcADFmDyxcx7T9TFM+z6aA+/tcS+5+sdz7CnX/gjBuKrE1z0qf11HZcc4uyLJb6ffJ0vzZOuaS0YVyM59lGHvUA79eUNX4q1EXxaw73YtDeUD3vEhfiISfGkM8MeaLOZsE/1lXfO7Tkmrxq2fWzpeZGxDjy3O3cF1le29Zmu1bCeL8sPZeW4tfcGbujBr84Hc2j9i7XvRhsDqY9+VIaakpfW1xfr+uzdyb1xz+g8KKV9yzoi19hbco33CAdzoHm23hPebdqzFtZ0fqwYGL/1ZmnfW36o18b3i/GnsbE+kGHWTsHGx/qV4/ptsXph7/5Q3LgfOQN8Y/ER4z1s7wSrZtA7SS//AQvQccA=",15481,7]}
rep={'0,1591':[(15,87),(15,88)]}
low=57;high=59;num=56;PROBE=False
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
  if num<low or num>=high:continue
  oa,ob=phases[ph]
  L=ne[:];dark0=set(D)
  for b,c,sg in oa+ob:
   if sg:L[b]|=1<<c;L[c]|=1<<b
  for b in hh:
   b=int(b);L[b]|=1<<w;L[w]|=1<<b
  stats=co.Counter()
  for ib,srow in enumerate(cores(w)):
   ret=d27(w,srow);stats[ret]+=1
   print('BOARD',num,ib,ret,flush=True)
   if ret not in('EXACT','empty','forced','interval','row'):break
  assert stats=={'EXACT':4};print('PASS',num,dict(stats),flush=True)