"""
# The e222, delta 1 first physical completion exclusion

Scope: in the exact named 18-site census (main d14cde4d0bc632d67126f26a1b92e7896c8bbc08), exactly one of the 176 rows has zero-based far index 7, key ((0,0,0),30654). The complete eight-object record (far graph and all exceptional edges/contacts, not just its hash) is embedded in the checker and equals that row. Eliminating it leaves at most 175 named cores belonging to at most 144 far graphs; this is not the exclusion of the whole A2 branch.

Use the `case0.py` source included by the previous census, sha256 674d17e40adf9b0620db4999c606a908335bbb188b65a09633ebb6cb6b765d8e. Run `CONWAY_CASE0=/path/to/case0.py OPENBLAS_NUM_THREADS=1 python3 verify.py`; NumPy and SciPy sparse are required, optimization is never called.

1. A stored integer price proves that no nonnegative integral solution to the previous row equations can put mass on any of the 297 discarded columns: opposing constraint sum(discarded multiplicities) >= 1; all 607 row prices nonnegative, right-hand side negative. Among the retained 310 columns each of the 18 named sites has a unique neighbor-count row. In each of the six signed private classes the five normal sites must reproduce the reciprocal counts from those 18 rows. Enumerate their multiset of allowable types, dropping pairs sharing more than one non-root named neighbor (they already share their root). Exactly 4 possible multisets per class are left.
2. For every pair of named sites u,v, the remaining number of common neighbors beyond the known named graph A is 2 - A_uv - (A^2)_uv. Subtract normal contributions; bound the balance in the 51 zero sites using their possible retained masks. Two zero vertices sharing more than two named neighbors are forbidden, and no three named sites have two common neighbors. After the known normal-to-named incidence F is installed, each normal selects its neighbors in the indicated normal classes, using its row's signed quotas and pair/codegree tests. Of 4096 class choices, 64 require the final test.
3. Let S consist of the 18 named sites and 30 normals, A_S the 48-by-48 adjacency matrix, V the 48-by-51 incidence from S to the zero sites. The SRG equality is V V^T = 12I+2J-A_S-A_S^2, with V1=14*1-A_S1. Choose X with rows consisting of named singleton indicators, indicators of the six signed classes, and singleton indicators for already fixed normal rows. M=X A_S is known exactly (the six class sums from the signed quotas). If m=X1 and d=14m-M1, the matrix G=51(12XX^T+2mm^T-MX^T-MM^T)-dd^T must be positive semidefinite: it is X V(51I-J)V^T X^T. Symmetrically compatible candidate normal rows b may separately extend X by their singleton. Their border is 51(12X e_i+2m-M e_i-M b^T)-d(14-|b|) and bottom entry (14-|b|)(51-14+|b|). Reject only if this bordered matrix is not PSD. The base G form is tested first; no one-verification branch in this data requires an actual search split.
4. Exact symmetric fraction-free elimination: on positive pivot p, replace remaining entries by (p h_ij-h_i0 h_0j)/p_previous. These are adjoining signed minors by the Desnanot–Jacobi identity, and the checker explicitly verifies all remainders are 0 with unbounded Python integers. A zero diagonal in a PSD matrix requires its entire cross row to vanish; remove a zero row without changing previous pivot. The same formula computes all single-column borders simultaneously. In this case 55 master Gram tests failed, the other 9 emptied an unresolved site's domain (102 total candidate rows excluded); 64 search roots, no subbranches.

Independent replay verified the embedded core as the unique index-7 record of the prior 176-core census, and verified every step: 4096 -> 64 -> 0, 55 Gram and 9 empty-domain rejections. No optimizer was used.
"""
import hashlib,os,pathlib
from scipy.sparse import vstack,csr_matrix
case0=pathlib.Path(os.getenv('CONWAY_CASE0','case0.py')).read_bytes()
assert hashlib.sha256(case0).hexdigest()=='674d17e40adf9b0620db4999c606a908335bbb188b65a09633ebb6cb6b765d8e'
src=case0.decode().split('if __name__')[0]
assert src.count('result=linprog(np.zeros(m),A_eq=V,b_eq=val,A_ub=U,b_ub=rhs,bounds=(0,None))')==1
exec(src.replace('result=linprog(np.zeros(m),A_eq=V,b_eq=val,A_ub=U,b_ub=rhs,bounds=(0,None))','result=None').replace('return result.status,m,V,val,U,rhs','return result,rid,C,ns,V,val,U,rhs'))
def msk0(z):return sum(int(k)<<j for j,k in enumerate(z))
def verifycoupon(R,v,U,u,coeff):
 Q=vstack([R,U],format='csr').astype('int64');rhs=np.r_[v,u].astype('int64')
 ny=[0]*len(rhs);seen=set()
 for k,val in coeff:
  assert type(k)is int and type(val)is int and 0<=k<len(rhs) and k not in seen
  ny[k]=val;seen.add(k)
 assert min(ny[len(v):],default=0)>=0
 a=max(map(abs,ny)); assert a*max(int(abs(Q).sum(axis=0).max()),sum(abs(int(i))for i in rhs))<2**63
 w=np.array(ny,dtype='int64');assert min(Q.T@w)>=0 and int(rhs@w)<0
 return int(rhs@w)
def choose_types(Y,tar,num,maxout=50000):
 # Exclude triangle roots from row masks: two different sites in the same private chamber already have one common root. The other singleton set may meet at most once.
 n=len(tar);ss=[tuple(np.flatnonzero(z[3:])+3)for z in Y];mask=[sum(1<<int(h)for h in z)for z in ss];T0=list(map(int,tar));T0[:3]=[0]*3;R=[]
 poss=[i for i in range(len(Y))if all(T0[k]>0 for k in ss[i]) and len(ss[i])<=num+14]
 def rec(lo,d,k,ans):
  if len(R)>=maxout:return
  if k==0:
   if not any(d):R.append(ans)
   return
  if any(z>k for z in d):return
  for h in range(lo,len(poss)):
   j=poss[h];sv=ss[j]
   if any(d[i]==0 for i in sv) or any(pc(mask[j]&mask[q])>1 for q in ans):continue
   for i in sv:d[i]-=1
   rec(h+int(len(sv)>=2),d,k-1,ans+(j,))
   for i in sv:d[i]+=1
 rec(0,T0,num,());return R
def mergephysical(poss,rt,C,ns,cap=50000):
 H=len(ns)-7;Z=ns[-1];m=len(ns)
 # The retained singleton masks and their exact Gram budget after exposing all roots, exceptions and nonzero far vertices.
 from itertools import product,combinations
 from scipy.sparse import csr_matrix,vstack
 for sel,sd,vec,sigby in poss:
  A=C[list(sel),:H].copy().astype(int);assert np.array_equal(A,A.T)
  pairs=list(combinations(range(H),2));t0=np.array([2-int(A[i,j])-(A[i]@A[j])for i,j in pairs]);f=[(1<<i)|(1<<j)for i,j in pairs]
  ZS=set(msk0(row[:H])for row in C[sd&(rt==m-1)])
  maxs=[]
  for x in f:
   O=[w for w in ZS if(w&x)==x];maxs.append(0 if not O else 2 if any(pc(v&w)<=2 for v in O for w in O)else 1)
  D=[];types=[];tot=list(range(6))
  for i in tot:
   V=vec[i];ls=sigby[i];item=[]
   for S in ls:
    cnt=V[list(S),:H].T@V[list(S),:H];g=np.array([cnt[i,j]for i,j in pairs])
    if (g>t0).any():continue
    masks=[msk0(V[k,:H])for k in S];trip={r for w in masks for r in combinations(nodes(H,w),3)}
    item.append((S,g,trip))
   D.append(item)
  cols=max(1,np.prod([len(x)for x in D],dtype=object));print('NORMAL-MERGE-BOX',list(map(len,D)),cols,flush=True)
  if cols>cap:yield 'budget',cols;continue
  P=[];counts=Counter()
  for tup in product(*D):
   counts['combo']+=1;g=sum((q[1]for q in tup));rem=t0-g
   if min(rem)<0 or any(rem>maxs):continue
   if any(tup[i][2]&tup[j][2]for i,j in combinations(tot,2)):continue
   rows=np.array([vec[i][j]for i,ww in enumerate(tup)for j in ww[0]],int);groups=np.array([i for i,ww in enumerate(tup)for j in ww[0]],int)
   F=rows[:,:H];AA=F@F.T;N=len(F);slots=[list(np.flatnonzero(row[H:H+6]))for row in rows]
   if any(AA[i,j]>2 for i,j in combinations(range(N),2)):continue
   # Each class at most one neighbor: rows must fit pairwise signed private quotas and general adjacency/common-neighbor axioms.
   Fcore=F@A
   pot=[[tuple(j for j in np.flatnonzero(groups==s)if j!=i and rows[j,H+groups[i]] and AA[i,j]<=1 and np.all(Fcore[i]+F[j]<=2-F[i])and np.all(Fcore[j]+F[i]<=2-F[j]))for s in slots[i]]for i in range(N)]
   if any(any(not y for y in v)for v in pot):counts['nofriend']+=1;continue
   dom=[]
   for i in range(N):
    L=[]
    for b in product(*pot[i]):
     if any(AA[j,k]>=2 for j,k in combinations(b,2)):continue
     if np.any(Fcore[i]+sum((F[j]for j in b),np.zeros(H,int))>2-F[i]):continue
     L.append(sum(1<<j for j in b))
    if not L:break
    dom.append(L)
   if len(dom)<N:counts['empty-dom']+=1;continue
   counts['to-csp']+=1;yield 'csp',(A,F,AA,dom,H,N,int(Z),[q[0]for q in tup],rows[:,H:H+6],groups)
  print('NORMAL-MERGED',counts,flush=True)
  for p in P:yield 'csp',p

def jointPSD(G,B,d):
 # Fraction-free symmetric Bareiss, with exact rank-deficient pivots allowed.
 G=np.asarray(G,dtype=object);B=np.asarray(B,dtype=object);d=np.asarray(d,dtype=object);ok=np.ones(len(d),bool);prev=1
 while len(G):
  p=G[0,0];c=G[1:,0].copy();br=B[0].copy()
  if p<0:return False,ok
  if p==0:
   if any(c):return False,ok
   ok&=(br==0);G=G[1:,1:];B=B[1:]
  else:
   Gn=p*G[1:,1:]-c[:,None]*c[None,:];Bn=p*B[1:]-c[:,None]*br[None,:];dn=p*d-br*br
   assert np.all(Gn%prev==0) and np.all(Bn%prev==0) and np.all(dn%prev==0)
   G,B,d=Gn//prev,Bn//prev,dn//prev
   prev=p
  if any(G[j,j]<0 for j in range(len(G))):return False,ok
 ok&=d>=0;return True,ok

def cusp(A,F,AA,dom,H,N,Z,trace,rows,groups,cap=550):
 from functools import lru_cache
 n=H+N;A=np.asarray(A,int);F=np.asarray(F,int);gg=np.asarray(groups,int)
 XX=np.zeros((H+6,n),int);XX[:H,:H]=np.eye(H,dtype=int);XX[H:,H:]=np.eye(6,dtype=int)[gg].T
 AX=np.zeros((H+6,n),int);AX[:H,:H]=A;AX[:H,H:]=F.T;AX[H:,:H]=XX[H:,H:]@F;AX[H:,H:]=rows.T
 if np.any(AX@XX.T != XX@AX.T):return False,Counter({'node':0,'asymmetric':1})
 AL=[];offset=[]
 for i,di in enumerate(dom):
  offset.append(len(AL))
  for d in di:AL.append(np.r_[F[i],[(d>>j)&1 for j in range(N)]])
 AL=np.array(AL,int);TBL={}
 for i,j in combinations(range(N),2):
  m=2-int(AA[i,j]);X0=dom[i];Y0=dom[j];k0=[0]*len(X0);k1=[0]*len(Y0)
  for x,a0 in enumerate(X0):
   xy=(a0>>j)&1
   for y,a1 in enumerate(Y0):
    if (a1>>i)&1!=xy or pc(a0&a1)+xy>m:continue
    k0[x]|=1<<y;k1[y]|=1<<x
  TBL[i,j]=k0;TBL[j,i]=k1
 sm=[]
 for i,j in combinations(range(N),2):
  if gg[i]!=gg[j] or not np.array_equal(F[i],F[j])or not np.array_equal(rows[i],rows[j]):continue
  sm.append((i,j))
 def ac(D,T):
  while T:
   i=T.pop();V=D[i]
   if not V:return False
   s=nodes(len(dom[i]),V)
   for j in range(N):
    if i==j:continue
    tb=TBL[i,j];x=D[j];w=0
    for h in s:
     w|=tb[h]
     if not x&~w:break
    else:
     a=x&w
     if not a:return False
     if x!=a:D[j]=a;T.add(j)
  return True
 cnt=Counter()
 def rankQ(B):
  q=(27*np.eye(len(B),dtype=int)-9*B+1)%7;r=0
  for j in range(len(q)):
   ix=np.flatnonzero(q[r:,j])
   if not len(ix):continue
   i=ix[0]+r;q[[i,r]]=q[[r,i]];z=q[r]*pow(int(q[r,j]),-1,7)%7
   q[r+1:]=(q[r+1:]-q[r+1:,j,None]*z)%7;r+=1
   if r>42:return False
  return True
 def filt(D):
  fixed=[i for i in range(N)if pc(D[i])==1];ids=[H+i for i in fixed];rs=[offset[i]+D[i].bit_length()-1 for i in fixed]
  X=np.vstack([XX,np.eye(n,dtype=int)[ids]]);M=np.vstack([AX,AL[rs]])
  if not np.array_equal(X@M.T,M@X.T):cnt['asymmetric']+=1;return None
  sm=X.sum(1);ds=14*sm-M.sum(1);G=Z*(12*(X@X.T)+2*np.outer(sm,sm)-M@X.T-M@M.T)-np.outer(ds,ds)
  if len(fixed)==N:
   if not jointPSD(G,np.zeros((len(G),0),int),np.zeros(0,int))[0]:cnt['partialPSD']+=1;return None
   I=[*range(H),*range(H+6,H+6+N)];B=M[I]
   if not rankQ(B):cnt['rank']+=1;return None
   return set()
  S=[];J=[];la=[]
  for j in range(N):
   if pc(D[j])==1:continue
   for h in nodes(len(dom[j]),D[j]):S.append(offset[j]+h);J.append(H+j);la.append(h)
  B=AL[S];dd=14-B.sum(1);C=Z*(12*X[:,J]+2*sm[:,None]-M[:,J]-M@B.T)-np.outer(ds,dd)
  good,mask=jointPSD(G,C,dd*(Z-dd))
  if not good:cnt['partialPSD']+=1;return None
  fl=set()
  for k in np.flatnonzero(~mask):
   j=J[k]-H;h=la[k];D[j]^=1<<h;fl.add(j);cnt['domainPSD']+=1
   if not D[j]:cnt['empty-domain']+=1;return None
  return fl
 def rec(D,T,sw):
  cnt['node']+=1
  if cnt['node']>cap:return 'limit'
  if not ac(D,T):return False
  while True:
   nf=sum(pc(r)==1 for r in D);U=filt(D)
   if U is None:return False
   if not U:break
   if not ac(D,U):return False
   if nf==sum(pc(h)==1 for h in D):break
  j=min(range(N),key=lambda i:(pc(D[i])if pc(D[i])>1 else 999999))
  if pc(D[j])==1:return 'core'
  swap=[(r,s)for r,s in sw if r!=j and s!=j];skip=set()
  for h in nodes(len(dom[j]),D[j]):
   b=dom[j][h]
   if b in skip:continue
   im={b};todo=[b]
   while todo:
    c=todo.pop()
    for r,s in swap:
     if ((c>>r)^(c>>s))&1:
      m=c^(1<<r)^(1<<s)
      if m not in im:im.add(m);todo.append(m)
   skip.update(im);K=D.copy();K[j]=1<<h;keep=[(r,s)for r,s in swap if ((b>>r)^(b>>s))&1==0]
   out=rec(K,{j},keep)
   if out:return out
  return False
 return rec([(1<<len(v))-1 for v in dom],set(range(N)),sm),cnt

e,d,ix,k,a,z,adj,ms=[[2,2,2],1,7,[[0,0,0],30654],[88,200,288,131,193,260,19,26,36],[[1,96,264],[1,257,132],[1,20,34]],[2,1,8,4,32,16],[96,264,257,132,20,34]]; e=tuple(e);b=[]
for i in range(3):
 for sign in (1,-1):
  num=(4-sum(e)//2+e[i]+sign*d)//2
  b.extend([tuple(0 if j==i else 2*sign if j==(i+1)%3 else -2*sign for j in range(3))]*num)
rr,rt,C,ns,R,v,U,u=structural(e,d,a,b,(adj,ms),z)
ki,y=[[0,1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,20,21,22,23,26,27,28,29,30,40,41,45,51,54,60,62,68,69,73,74,75,76,81,84,85,89,91,96,101,105,109,111,117,118,121,122,127,132,133,134,137,138,141,146,151,153,157,160,165,166,167,168,169,170,171,172,173,174,176,177,178,179,180,181,182,183,184,185,186,188,189,191,192,193,194,195,200,202,207,208,209,212,214,218,219,224,226,231,232,233,236,238,242,243,258,259,260,261,262,263,264,265,266,267,268,269,270,271,272,273,274,275,276,277,278,279,280,281,282,283,284,285,286,287,291,296,298,300,301,303,305,310,311,318,319,320,321,322,323,324,325,336,341,343,345,346,348,350,355,356,357,358,359,360,375,376,377,378,379,380,381,382,383,384,385,386,387,388,389,390,391,392,393,394,395,396,397,398,399,400,401,409,410,411,412,413,414,415,416,417,418,419,420,421,422,423,426,430,431,433,435,437,439,444,447,454,455,456,457,458,459,460,461,469,470,471,472,476,480,481,483,485,487,489,494,497,498,499,500,501,509,510,511,512,513,514,515,516,538,539,540,541,542,543,544,545,546,547,548,549,550,551,552,553,555,556,557,558,559,560,561,562,563,564,565,566,567,568,569,570,571,572,573,574,575,576,577,585,586,587,588,589,590,591,592,593,594,595,596,597,598,599],[[0,-454131],[2,-111278],[7,-55438],[9,-47111],[11,-91205],[25,54843],[27,-24325],[113,79828],[122,18389],[131,77422],[135,92360],[148,-11626],[163,124313],[170,37807],[172,65254],[177,90762],[185,-18700],[188,-4557],[199,-27077],[216,-49225],[221,135],[224,-34121],[232,-8692],[239,61417],[242,-19031],[244,-7897],[253,-12183],[260,102947],[261,-126161],[268,26577],[272,-16144],[273,-14979],[277,27372],[283,15410],[288,12750],[293,18281],[297,1444],[299,18981],[304,-24351],[307,-28218],[309,5293],[310,-10908],[314,-1690],[318,342],[321,692],[323,-4243],[324,-3846],[332,1703],[333,-22639],[334,8244],[336,16705],[337,-13113],[338,-24886],[339,10073],[340,-13389],[341,3003],[342,34767],[352,-1677],[353,48866],[357,-1776],[358,-34101],[359,-38071],[360,9301],[361,24451],[363,30770],[365,16393],[366,29012],[367,-7099],[375,52857],[376,35404],[378,71566],[381,12540],[382,4296],[383,-16357],[385,-24451],[386,38502],[387,22884],[388,39277],[389,67454],[393,22499],[399,1396],[400,-15139],[401,-11018],[402,4223],[403,-14458],[404,-14458],[405,14458],[406,-6791],[407,-452],[408,3245],[409,14910],[410,14910],[413,11076],[416,3440],[420,8551],[421,11286],[422,604],[423,12576],[425,-2137],[426,9511],[427,13381],[428,7041],[430,-7697],[431,-7697],[432,24104],[434,-881],[435,5098],[442,4060],[443,22834],[444,-13035],[445,-15172],[447,4776],[448,-1563],[449,1563],[450,-2465],[451,-2465],[452,2465],[455,-9228],[457,12832],[461,23318],[462,-21004],[463,10387],[464,12524],[465,-8455],[466,-23026],[467,-23026],[468,16929],[469,2752],[470,2752],[475,12803],[478,-1652],[481,11762],[482,11762],[483,-4388],[484,-10694],[485,-17033],[487,2479],[488,2479],[489,-2479],[490,2372],[498,-17121],[499,-19259],[501,-2130],[502,-2130],[503,7050],[504,8172],[505,8172],[506,-6045],[511,5165],[513,1064],[516,-24703],[517,10806],[519,-7295],[522,-26864],[524,2137],[527,2137],[531,-25925],[534,-6379],[535,29401],[537,-23811],[544,916],[546,-12784],[547,-10067],[549,-21273],[550,-23095],[552,7373],[555,7373],[561,-12911],[564,-31439],[568,3547],[569,6339],[571,-908],[573,-16533],[575,27937],[576,-22383],[580,-2793],[583,1809],[585,-20738],[586,-22559],[589,2793],[597,-5025],[598,16407],[606,-6846],[607,16407],[613,-1821],[616,16407],[621,-3454],[623,10910],[626,6031],[627,-850],[630,-1244],[631,6648],[633,647],[635,-4144],[636,-2566],[638,1925],[641,-2742],[642,-9160],[647,5411],[649,-203],[1144,6400]]]; K=np.zeros(len(C),bool);K[ki]=True
assert (len(C),int(K.sum()))==(607,310)
assert verifycoupon(R,v,vstack([U,csr_matrix(-(~K).astype(int)[None,:])]),np.r_[u,-1],y)<0
H=len(ns)-7; assert H==18
sets=[np.flatnonzero(K&(rt==j))for j in range(H)];assert all(len(r)==1 for r in sets)
sel=[r[0]for r in sets];V=[C[K&(rt==(H+i))]for i in range(6)]
opts=[choose_types(V[i][:,:H],C[sel,H+i],int(ns[H+i]))for i in range(6)];assert list(map(len,opts))==[4]*6
total=0;counts=Counter()
for kind,p in mergephysical([(sel,K,V,opts)],rt,C,ns,cap=4096):
 assert kind=='csp'
 ok,ct=cusp(*p,cap=1);assert ok is False and ct['node']<=1,(ok,ct)
 counts.update(ct);total+=1
assert total==64
print('VERIFIED 607 -> 310; 4096 -> 64 -> 0 (exact Bareiss)',counts,flush=True)
