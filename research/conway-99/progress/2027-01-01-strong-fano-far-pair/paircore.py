"""Second-end populations and independently checked obstructions. Read with the one-ticket chart source."""
from core import *
import time
from scipy.sparse import hstack,vstack,coo_matrix,csc_matrix
from pysat.solvers import Solver
@lru_cache(None)
def cell(l):
 o=[]
 for t in product(range(3),repeat=4):
  if any(x<y for x,y in zip(t,l)):continue
  a,b,c,d=t;j=a+d-b-c
  if j not in [-4,-2,-1,0,1,2,4]:continue
  if max(a,d)==2 and (a!=d or b!=c or b>1):continue
  if max(b,c)==2 and (b!=c or a!=d or a>1):continue
  o.append(j)
 return set(o)

def dot(a,b):return (a[0]&b[0]).bit_count()+(a[1]&b[1]).bit_count()-(a[0]&b[1]).bit_count()-(a[1]&b[0]).bit_count()

def prodSet(a,b,g):
 a,b,c,d=a[0]&b[0],a[0]&b[1],a[1]&b[0],a[1]&b[1]
 if any(z.bit_count()>2 for z in (a,b,c,d)):return set()
 def match(a,b):
  if max(a.bit_count(),b.bit_count())<2:return True
  return all(not ((b if a>>i&1 else a)&~g[i]) for i in range(24) if (a|b)>>i&1)
 if not match(a,d) or not match(b,c):return set()
 return cell(tuple(z.bit_count()for z in (a,b,c,d)))

def simplemap(h,B):
 mats=[];lookup=[{t:i for i,t in enumerate(b)} for b in B]
 for mp in maps(h):
  ex=mp[2];M=[[lookup[z^ex][tr(t,mp,z)] for t in b]for z,b in enumerate(B)]
  mats.append((ex,M))
 return mats

@lru_cache(None)
def pack(h,z,t):
 F,x=signed_layout(t,h,z);a,b,c,d,mask=rows(h,F,x)
 return F,x,np.vstack(a),b,np.vstack(c),d,mask

def joined(h,t,u):
 F,x,a,b,c,d,mask=pack(h,0,t);f1,x1,a1,b1,c1,d1,mask1=pack(h,1,u)
 X,Y=t[:2],t[2:4];XX,YY=u[:2],u[2:4];p,q=t[5],t[7];r,s=u[5],u[7]
 rs=[7*(val(v,r)-val(v,s))-dot(v,uv(1)) for v in (X,Y)]
 cs=[7*(val(v,p)-val(v,q))-dot(v,uv(0)) for v in (XX,YY)]
 assert sum(rs)==sum(cs)
 E=[prodSet(v,w,G[h])for v,w in product((X,Y),(XX,YY))]
 sig=[(j,rs[0]-j,cs[0]-j,rs[1]-cs[0]+j)for j in sorted(E[0])]
 sig=[k for k in sig if all(j in e for e,j in zip(E,k))]
 if not sig:return []
 M,A,dr=feat(h);v=~(mask|mask1);a=np.vstack([A,a,a1]);b=np.r_[dr,b,b1];c=np.vstack((c,c1));d=np.r_[d,d1];F=np.vstack((F,f1));x=x+x1
 out=[];sm=[]
 for i,j in zip((0,0,1,1),(2,3,2,3)):
  out.append(x[i]*x[j]);sm.append(int(F[i]@F[j]))
 out=np.vstack((a,out)); res=[]
 for k in sig:
  l=[];r=[]
  for (i,j),g in zip(((0,2),(0,3),(1,2),(1,3)),k):
   for s0,s1 in product((-1,1),repeat=2):
    ub=2 if abs(g) in (2,4) and s0*s1*g>0 else (abs(g)<4)
    l.append((x[i]==s0)&(x[j]==s1));r.append(ub-int(np.sum((F[i]==s0)&(F[j]==s1))))
  Q=np.asarray(np.vstack((out,c,l))[:,v],dtype=np.int64);r=np.asarray(np.r_[b,np.array(k)-sm,d,r],dtype=np.int64)
  res.append((k,Q,r,len(out)))
 return res

def packed(h,z,u,v,k):
 F,x,a,b,c,d,mask=pack(h,0,u);F1,x1,a1,b1,c1,d1,mask1=pack(h,1,v);m=feat(h)[0][~(mask|mask1)]
 res=next((q for q in joined(h,u,v)if tuple(q[0])==tuple(k)))
 _,Q,R,e=res
 from itertools import combinations
 tr={}
 for j,v0 in enumerate(map(int,m)):
  for p in combinations([i for i in range(24)if v0>>i&1],3):tr.setdefault(p,[]).append(j)
 xtra=[]
 for k0,v0 in tr.items():
  if len(v0)>=2:
   arr=np.zeros(len(m),np.int64);arr[v0]=1;xtra.append(arr)
 Q=np.vstack([Q,np.vstack(xtra)])if xtra else Q;R=np.r_[R,np.ones(len(xtra))]
 cap=[min([2]+[14-G[h][i].bit_count() for i in range(24)if v>>i&1]+[2-((G[h][i]>>j)&1)-(G[h][i]&G[h][j]).bit_count() for i,j in combinations([j for j in range(24)if v>>j&1],2)]) if int(v).bit_count()==2 else (1 if v else 15) for v in map(int,m)]
 return m,Q.astype(int),R.astype(int),e,np.array(cap)

def allfields(h,t,u):
 F,y=signed_layout(t,h,0);F1,y1=signed_layout(u,h,1)
 return np.vstack((F,F1)),np.array(y+y1)

def sqrows(h,t,u,k):
 # acute orientations of an ordinary pair sharing four agreements form an induced square.
 F,Y=allfields(h,t,u);M=feat(h)[0];R=[];b=[]
 for (a,v),jj in zip(product((0,1),(2,3)),k):
  if abs(jj) not in (2,4):continue
  sg=1 if jj>0 else -1
  C={};K={}
  for i,j in product((1,-1),repeat=2):
   C[i,j]=((Y[a]==i)&(Y[v]==j*sg)).astype(int);K[i,j]=np.flatnonzero((F[a]==i)&(F[v]==j*sg)).tolist()
  def eq(c,r):R.extend([c,-c]);b.extend([r,-r])
  for cat in (((1,1),(-1,-1)),((1,-1),(-1,1))):
   p,q=cat;eq(C[p]-C[q],len(K[q])-len(K[p]))
  # for +4 the product fixes all four agreements; for +2 counts L in {0,1} of each opposition.
  # Since every ordinary axis already has its unique far partner inside either receipt, the crossed
  # light case must have an actual edge between the two opposed sites.
  p,vv=(1,-1),(-1,1)
  op=C[p];known=len(K[p]);bad=np.zeros(len(M),bool);force=False
  for ca,cb,always in (((1,1),(-1,-1),abs(jj)==4),(p,vv,True)):
   for x,z in ((ca,cb),(cb,ca)):
    cs=K[z];ys=K[x]
    for j in cs:
     if any(not(G[h][j]>>i&1)for i in ys):force=True
     fbad=(C[x]>0)&(((M>>j)&1)==0)
     if always:
      if any(fbad):R.append(fbad.astype(int));b.append(0)
     else:bad|=fbad
  if force:
   if abs(jj)==4:R.append(np.zeros(len(M),int));b.append(-1)
   else:R.append(op);b.append(-known)
  if abs(jj)==2 and any(bad):
   # Once L=0 there are only two agreements, so at most two exterior violations;
   # when L=1 all agreements always see each named opposite agreement.
   R.append(bad.astype(int)+2*op);b.append(2-2*known)
 return np.array(R,int).reshape((-1,len(M))),b

@lru_cache(None)
def poc(h,z,i):
 pp=f'port-{h}-{z}-{i}.raw';bag=catalogue(h)[z];old=f'profile-{h}-{z}-{i}.raw'
 
 if not os.path.exists(pp):
  out=subprocess.run(['./profilefast',TD+'/t0.dat',TD+'/single.dat','strong34','maps168',str(h),str(z),str(i),'wide.raw'],capture_output=True,check=True)
  open(pp,'wb').write(out.stdout)
 rows=[list(map(int,j.split()))for j in open(pp)];assert all(len(j)==75 for j in rows)
 counts=[2-(((j//7+1)&(j%7+1)).bit_count()%2) for j in range(49)]+[15]
 for r in range(24):
  if not (sum(uv(z))>>r&1):counts[label(h,z,r)]-=1
 assert min(counts)>=0 and sum(counts)==75
 out=[];k=0
 for c in counts:
  out.append([Counter(p[k:k+c])for p in rows]);k+=c
 return out,len(rows)

def portsys(h,zs,id,idx):
 # Returns sparse connection block for m-column populations on two presentations of the same 75 physical vertices.
 std=len(idx);I=[];J=[];V=[];R=[];dim=std;labels=[]
 def add(d,b):
  qr=len(R)
  for i,t in d.items():
   if t:I.append(qr);J.append(int(i));V.append(int(t))
  R.append(b)
 for z in zs:
  p,npf=poc(h,z,id[z]);gl=np.arange(dim,dim+npf);dim+=npf;add(dict.fromkeys(gl,1),1)
  s=patterns(h,z)[idx];v=patterns(h,1-z)[idx]
  vals=[{}for j in range(std)]
  for a,patts in enumerate(p):
   bset=np.flatnonzero(s==a)
   if not len(bset):continue
   masks=set(y for pp in patts for y in pp)
   for mask0 in sorted(masks):
    dr={j:-pr.get(mask0,0)for j,pr in zip(gl,patts)}
    for j in bset:
     if mask0>>int(v[j])&1:dr[dim]=1;vals[j][dim]=1;dim+=1
    add(dr,0)
  for j,d0 in enumerate(vals):d0[j]=-1;add(d0,0)
 return coo_matrix((V,(I,J)),shape=(len(R),dim),dtype=np.int64).tocsc(),R

def chart(h,t,u,m,idx):
 F,Y=allfields(h,t,u);Y=Y[:,idx];rb=np.array([[(int(w)>>i)&1 for w in m]for i in range(24)],int);gn=np.array([[(int(v)>>j)&1 for j in range(24)]for v in G[h]],int)
 rq=2-rb-gn@rb;cols=len(m);el=np.ones((cols,cols),bool)
 for i in range(24):el&=~((rq[i]==0)[:,None] & (rb[i]>0)[None,:])
 for a in range(4):
  cn=np.stack((F[a]==1,F[a]==-1)).astype(int)@rb
  for s in (1,-1):el&=~(((Y[a]==s)|((Y[a]==0)&(cn[int(s<0)]>=2)))[:,None]&(Y[a]==s)[None,:])
 el&=(rb.T@rb<=1)
 for z,a in enumerate((t,u)):
  sl=patterns(h,z)[idx];lo,hi=fastrel(tuple(a[8:]));el&=hi[sl[:,None],sl[None,:]]
 el&=el.T.copy()
 beta=np.vstack((14-rb.sum(axis=0),rq,-4*Y-F@rb));K=np.vstack((np.ones(cols,int),rb,Y));return el,beta,K

def cz(Q,b,e,cert,cap=None):
 p=np.zeros(len(b),dtype=object); seen=set()
 if cap is not None:cert,claimed=cert
 for j,v in cert:
  assert j not in seen and 0<=j<len(b) and isinstance(v,int) and (j<e or v>=0)
  seen.add(j);p[j]=v
 # Avoid object sparse arithmetic; every accumulation is mathematically bounded or done with Python ints.
 if 'toarray' in dir(Q):
  y=np.zeros(Q.shape[1],dtype=object);q=Q.tocsr()
  for j in seen:
   f=q.getrow(j)
   for c,v in zip(f.indices,f.data):y[c]+=p[j]*int(v)
 else:
  y=np.zeros(Q.shape[1],dtype=object)
  for j in seen:y+=np.asarray(Q[j],dtype=object)*p[j]
 x=-sum(int(b[j])*p[j] for j in seen)
 if cap is None:assert min(y)>=0 and x>0
 else:assert x+sum(min(0,c)*int(k)for c,k in zip(y,cap))==claimed>0

def pstage(h,i,j,k,t,u,mode,cert):
 O=feat(h)[0];LU={int(v):x for x,v in enumerate(O)};f=info(h,0,t)[0]|info(h,1,u)[0]
 m,Q,r,e,cap=packed(h,0,t,u,k);idx=np.array([LU[int(v)]for v in m]);vis=~f[idx];idx=idx[vis];CC,CR=sqrows(h,t,u,k);A,ar=addinc(h,0,t);B,br=addinc(h,1,u)
 Q=np.vstack((Q[:,vis],A[:,idx],B[:,idx],CC[:,idx]));r=np.r_[r,ar,br,CR].astype(int);cap=cap[vis]
 if mode=='square':return cz(Q,r,e,cert,cap)
 P,T=portsys(h,(0,1),(i,j),idx);d=P.shape[1]-len(cap)
 H=hstack((csc_matrix(Q),csc_matrix((len(r),d),dtype=np.int64))).tocsc()
 H=vstack((H[:e],P,H[e:])).tocsr()
 cz(H,np.r_[r[:e],T,r[e:]],e+P.shape[0],cert,np.r_[cap,np.full(d,15)])

def inp(h,i,j,k,needproof=False,budget=50000,fromcuts=None,proofdir=None):
 B=catalogue(h);n=len(B[1]);t,u=B[0][i],B[1][j];AA,AR=addinc(h,0,t);BA,BR=addinc(h,1,u);f=info(h,0,t)[0]|info(h,1,u)[0];O=feat(h)[0];LU={int(v):x for x,v in enumerate(O)}
 m,Q,r,e,cap=packed(h,i*n+j,t,u,k);idx=np.array([LU[int(v)]for v in m]);vis=~f[idx];idx=idx[vis];CC,CR=sqrows(h,t,u,k);m=m[vis];cap=cap[vis];Q=np.vstack((Q[:,vis],AA[:,idx],BA[:,idx],CC[:,idx]));r=np.r_[r,AR,BR,CR].astype(int)
 F=Formula();used=[[]for a in m];zc=np.flatnonzero(m==0);assert len(zc)==1;z0=zc[0]
 # Both blind exactly five for a heavy pair; other two-cell multiplicities remain integral.
 for a,c in enumerate(cap):
  if a==z0:continue
  used[a]=[F.var()for j0 in range(c)]
  for j0 in range(1,len(used[a])):F.cl.append([-used[a][j0],used[a][j0-1]])
 easy=set()
 def cr(row,l,h):
  jj=np.flatnonzero(row);vs=[];sh=int(row[z0])*5
  for j0 in jj:
   if j0==z0:continue
   x=int(row[j0]);v=used[j0]
   if x<0:sh+=x*len(v);v=[-y for y in v]
   vs.extend(v*abs(x))
  h-=sh
  if l is not None:l-=sh
  key=(tuple(vs),l,h)
  if key in easy:return
  easy.add(key);F.le(vs,h)
  if l is not None:F.ge(vs,l)
 for j0,(row,w) in enumerate(zip(Q,r)):
  if j0<24 or j0==300:continue # per-slot populations recomputed below imply all degrees and total
  cr(row,int(w)if j0<e else None,int(w))
 for z in (0,1):
  p,ct=poc(h,z,(i,j)[z]);sel=[F.var()for _ in range(ct)];F.condsum(sel,1,1)
  sa=patterns(h,z)[idx];v=patterns(h,1-z)[idx];seen=set()
  for a,pp in enumerate(p):
   S=np.flatnonzero(sa==a);row=(sa==a).astype(int);assert len(set(sum(s.values())for s in pp))<=1
   if not pp:continue
   c=sum(pp[0].values());cr(row,c,c)
   # Selector constraints normalized by the profile row sorted within a slot. The 13 anonymous rows are equal.
   for l,cur in enumerate(pp):
    if c==0:continue
    opt=list(cur.elements());un=0
    for vv in opt:un|=vv
    for sg,tol in [(un,0)]+([(x,1)for x in opt]if c==2 else []):
     js=[j0 for j0 in S if not(sg>>int(v[j0])&1)]
     if not js:continue
     by=[t for j0 in js for t in used[j0]];n0=5 if z0 in js else 0
     F.le(by,tol-n0,sel[l])
 ch=chart(h,t,u,m,idx);learned=[];seen=set();prior=0
 if fromcuts is not None:
  lu={int(v):a for a,v in enumerate(m)}
  for mask,p in fromcuts:
   assert len(p)==29 and all(isinstance(x,int) for x in p)
   addcut(F,used,m,z0,ch,lu[mask],p);learned.append((mask,p))
 assert fromcuts is not None
 nvar=F.ids.top
 with Solver(name='g4',with_proof=True,bootstrap_with=F.cl)as sol:
  res=sol.solve()
  if res is not False:raise RuntimeError(('unproved leaf',h,i,j,k,len(learned)))
  proof=sol.get_proof()or[]
  if '0'not in proof:proof.append('0')
 with tempfile.TemporaryDirectory()as td:
  pth=Path(td);f0=pth/'c';bl=('p cnf %d %d\n'%(nvar,len(F.cl))+''.join(' '.join(map(str,c))+' 0\n'for c in F.cl)).encode();f0.write_bytes(bl)
  x=subprocess.run(['./rupcheck',str(f0)],input='\n'.join(proof)+'\n',text=True,capture_output=True,check=True)
  if proofdir:
   import gzip
   proofdir=Path(proofdir);proofdir.mkdir(exist_ok=True);qid=str((h,i,j,k)).replace(' ','')
   (proofdir/(qid+'.rup.gz')).write_bytes(gzip.compress(('\n'.join(proof)+'\n').encode(),mtime=0))
   (proofdir/(qid+'.cuts')).write_text(json.dumps(learned,separators=(',',':')))
  return 'RUP',(len(proof),hashlib.sha256(bl).hexdigest(),x.stdout.strip())

