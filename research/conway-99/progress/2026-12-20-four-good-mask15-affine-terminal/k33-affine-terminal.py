"""The affine terminal core of the four-good mask15 K3,3 search; Python3, NumPy; optional installed libz3 for direct replay."""
import numpy as np, itertools as it, math, sys
P=list(it.permutations(range(3)));I=P[0]
def inv(p):return tuple(p.index(j) for j in range(3))
def mul(a,b):return tuple(a[b[i]] for i in range(3))
ip=[P.index(inv(a)) for a in P];mm=np.array([[P.index(mul(a,b)) for b in P] for a in P])
def core(t):
 W=np.zeros((18,18),int);U=((0,0,0),(0,t[0],t[1]),(0,t[2],t[3]))
 def e(i,j):W[i,j]=W[j,i]=1
 for i in range(6):
  for a,b in it.combinations(range(3),2):e(3*i+a,3*i+b)
 for i in range(3):
  for j in range(3):
   for a in range(3):e(3*i+a,9+3*j+P[U[i][j]][a])
 K=12*np.eye(18,dtype=int)+2-W-W@W
 return W,K

MASK=15;goods=[(i,j) for i,j in it.product(range(3),repeat=2) if MASK>>(3*i+j)&1]
gi={g:6+i for i,g in enumerate(goods)};sz=3*(6+len(goods))
ect=[(i,j) for i in range(len(goods)) for j in range(i) if goods[i][0]!=goods[j][0] and goods[i][1]!=goods[j][1]]
absE=[frozenset(set(range(3))-{i}) for i in range(3)]+[frozenset(set(range(3,6))-{3+i}) for i in range(3)]+[frozenset((i,3+j))for i,j in goods]
grids=[p for p in it.combinations(range(6,len(absE)),3) if len(set().union(*(absE[i] for i in p)))==6]
def outer(t):
 U=((0,0,0),(0,t[0],t[1]),(0,t[2],t[3]))
 outs=[]
 for trans in (False,True):
  V=tuple(tuple(ip[U[j][i]] for j in range(3)) for i in range(3)) if trans else U
  for r,c in it.product(P,repeat=2):
   ff={(c[j],r[i]) if trans else (r[i],c[j]) for i,j in goods}
   if ff!=set(goods):continue
   a=tuple(mm[mm[mm[ip[V[r[0]][c[j]]],V[r[i]][c[j]]],ip[V[r[i]][c[0]]]],V[r[0]][c[0]]] for i,j in ((1,1),(1,2),(2,1),(2,2)))
   outs.append(min(tuple(mm[mm[h,x],ip[h]] for x in a) for h in range(6)))
 return min(outs)
fixbase=sorted({outer(t) for t in it.product(range(6),repeat=4) if core(t)[1].min()>=0})
def data(t):
 M=np.array(((0,0,0),(0,t[0],t[1]),(0,t[2],t[3])))
 base=np.zeros((sz,sz),dtype=np.uint8)
 def e(a,b):base[a,b]=base[b,a]=1
 for i in range(sz//3):
  for a,b in it.combinations(range(3),2):e(3*i+a,3*i+b)
 for i,j in it.product(range(3),repeat=2):
  for k,z in enumerate(P[M[i,j]]):
   e(3*i+k,9+3*j+z)
   if (i,j) in gi:
    g=3*gi[i,j]+k;e(3*i+k,g);e(9+3*j+z,g)
 Q=np.array(list(it.product(range(6),repeat=len(ect))))
 W=np.broadcast_to(base,(len(Q),sz,sz)).copy()
 for j,(i,k) in enumerate(ect):
  v=np.asarray(P)[Q[:,j]]
  for a in range(3):
   # unknown edge i to k
   x=18+3*i+a;y=18+3*k+v[:,a]
   W[np.arange(len(Q)),x,y]=1;W[np.arange(len(Q)),y,x]=1
 K=12*np.eye(sz,dtype=np.int8)+2-W.astype(np.int8)-(W@W).astype(np.int8)
 good=(K>=0).all(axis=(1,2))
 for fiber in grids:
  ix=[3*i+j for i in fiber for j in range(3)]
  V=W[:,ix][:,:,ix];good&=np.all((V@V+V)==(2+2*np.eye(9,dtype=np.uint8))[None,:,:],axis=(1,2))
 labels0=[p for p in it.combinations(range(18),2) if K[0,p[0],p[1]]>0]
 def groups(p):
  F={v//3 for v in p}
  return [gi[i,j] for i,j in goods if i not in F and j+3 not in F]
 groups0=[list(it.product(*(range(3*z,3*z+3) for z in groups(p)))) for p in labels0]
 return W,K,good,labels0,groups0

def columns(t):
 W,K,ok,lp,gr=data(t)
 words=[p+s for p,g in zip(lp,gr) for s in g]
 words=[w for w in words if all(sum(x//3 in l for x in w)==1 for l in grids)]
 C=np.zeros((len(words),sz),np.uint8)
 for i,w in enumerate(words):C[i,list(w)]=1
 pairs=[(i,i) for i in range(sz)]+list(it.combinations(range(sz),2))
 pid={p:i for i,p in enumerate(pairs)}
 target=K[:,[i for i,j in pairs],[j for i,j in pairs]]
 can=np.broadcast_to(ok[:,None],(len(W),len(words))).copy()
 for j,w in enumerate(words):
  idx=[pid[p] for p in it.combinations(w,2)]
  can[:,j]&=(target[:,idx]>0).all(axis=1)
 ids=np.where(ok)[0]
 for ix in range(0,len(ids),32):
  js=ids[ix:ix+32];can[js]&=(W[js]@C.T+C.T[None,:,:]<=2).all(axis=1)
 return K,ids,words,pairs,target,can

def opers(b):
 W=data(b)[0];Z=W[0,:18,:18];out=[]
 for r,c,h in it.product(P,P,P):
  if {(r[i],c[j])for i,j in goods}!=set(goods):continue
  pm=[0]*30
  for a in range(3):pm[a]=3*r[0]+h[a]
  for j in range(3):
   for a in range(3):
    z=np.where(Z[a,9+3*j:12+3*j])[0][0]
    zz=np.where(Z[pm[a],9+3*c[j]:12+3*c[j]])[0][0];pm[9+3*j+z]=9+3*c[j]+zz
  for i in range(1,3):
   for a in range(3):
    z=9+np.where(Z[3*i+a,9:12])[0][0]
    zz=np.where(Z[pm[z],3*r[i]:3*r[i]+3])[0][0]
    pm[3*i+a]=3*r[i]+zz
  if not np.array_equal(Z[np.ix_(pm[:18],pm[:18])],Z):continue
  for i,j in goods:
   for a in range(3):pm[3*gi[i,j]+a]=3*gi[r[i],c[j]]+pm[3*i+a]%3
  out.append(pm)
 return out

def emit(p,full=1):
 t=fixbase[39];W=data(t)[0][p].astype(int);K,ids,ws,ps,tar,can=columns(t);K=K[p]
 words=[w for j,w in enumerate(ws)if can[p,j]]
 lab=sorted(set(x[:2]for x in words))
 assert len(lab)==69 and all(K[a,b]==1 for a,b in lab)
 idx={q:i for i,q in enumerate(lab)};ct={}
 groups=[[j for j,w in enumerate(words)if w[:2]==q] for q in lab]
 out=[];sv=lambda x:out.append(x);node=lambda z:sv('(declare-const %s Bool)'%z)
 def ass(x):sv('(assert '+x+')')
 def card(args,k):
  args=list(args)
  if k<0 or k>len(args):ass('false')
  elif not args:pass
  elif k==0:
   for v in args:ass('(not '+v+')')
  elif k==len(args):
   for v in args:ass(v)
  else:ass('((_ pbeq %d %s) %s)'%(k,' '.join('1'for _ in args),' '.join(args)))
 x=['v'+str(j)for j in range(len(words))]
 for s in x:node(s)
 for g in groups:card((x[j] for j in g),1)
 for a,b in ps:
  s=[x[j]for j,w in enumerate(words)if a in w and b in w]
  card(s,int(K[a,b]))
 wordm=[sum(1<<z for z in w)for w in words]
 for j,w in enumerate(words):
  for k in range(j):
   if (wordm[j]&wordm[k]).bit_count()>=3 and words[k][:2]!=w[:2]:
    ass('(not (and %s %s))'%(x[j],x[k]))
 if not full:return '\n'.join(out)
 def OR(s):
  return s[0]if len(s)==1 else '(or '+ ' '.join(s)+')'
 hit={}
 for i,g in enumerate(groups):
  for c in range(18,30):
   inds=[j for j in g if c in words[j]]
   if not inds:continue
   u='h%d_%d'%(i,c);node(u);hit[i,c]=u
   ass('(= '+u+' '+OR([x[j]for j in inds])+')')
 n=len(lab); raw={}
 for i in range(n):
  for j in range(i):
   # feasibility of at least one word pair prior to F=1
   poss=False
   for a in groups[i]:
    A=words[a];ma=wordm[a]; zero=[q for q in range(30)if sum(W[q,v] for v in A)+(q in A)>=2]
    for b in groups[j]:
     if (ma&wordm[b]).bit_count()>=2 or any(v in zero for v in words[b]):continue
     if any(sum(W[q,v]for v in words[b])+(q in words[b])>=2 for q in A):continue
     poss=True;break
    if poss:break
   if not poss:continue
   u='e%d_%d'%(i,j);node(u);raw[i,j]=raw[j,i]=u
 for i,q in enumerate(lab):
  ee=[j for j in range(n)if (i,j)in raw]
  card([raw[i,j]for j in ee]+[u for (j,c),u in hit.items()if j==i],12)
  for c in range(30):
   aa=[]
   for j in ee:
    if c in lab[j]:aa.append(raw[i,j])
    elif (j,c)in hit:aa.append('(and %s %s)'%(raw[i,j],hit[j,c]))
   aa.extend(v for (j,b),v in hit.items()if j==i and (c==b or W[c,b]))
   card(aa,2-sum(W[c,a]+(c==a)for a in q))
 if full>1:
  for i in range(n):
   for j in range(i):
    args=([raw[i,j]]if (i,j)in raw else [])+['(and %s %s)'%(raw[i,v],raw[j,v])for v in range(n)if (i,v)in raw and (j,v)in raw]
    args+=['(and %s %s)'%(hit[i,c],hit[j,c])for c in range(18,30)if (i,c)in hit and (j,c)in hit]
    card(args,2-len(set(lab[i])&set(lab[j])))
 return '\n'.join(out)

def runz3(formula):
 import ctypes as ct
 z=ct.CDLL('libz3.so.4');z.Z3_mk_config.restype=ct.c_void_p;z.Z3_mk_context.argtypes=[ct.c_void_p];z.Z3_mk_context.restype=ct.c_void_p
 z.Z3_eval_smtlib2_string.argtypes=[ct.c_void_p,ct.c_char_p];z.Z3_eval_smtlib2_string.restype=ct.c_char_p
 z.Z3_del_context.argtypes=[ct.c_void_p];z.Z3_del_config.argtypes=[ct.c_void_p]
 cfg=z.Z3_mk_config();c=z.Z3_mk_context(cfg)
 try:return z.Z3_eval_smtlib2_string(c,formula.encode()).decode().strip()
 finally:z.Z3_del_context(c);z.Z3_del_config(cfg)
def main():
 import argparse,hashlib
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('--chart',type=int);p.add_argument('--split',type=int);p.add_argument('--emit',action='store_true');p.add_argument('--orbits',action='store_true');opt=p.parse_args()
 b=fixbase[39];W=data(b)[0];ids=columns(b)[1];aut=opers(b);B={W[q].tobytes():int(q) for q in ids}
 part={}
 for q in ids:
  a=min(B[W[q][np.ix_(t,t)].tobytes()]for t in aut);part.setdefault(a,[]).append(int(q))
 assert len(aut)==6 and sum(map(len,part.values()))==26 and sorted(part)==[3,4,8,9,10,11,21,22,27]
 if opt.orbits:print(tuple(map(int,b)),part);return
 charts=sorted(part)if opt.chart is None else [opt.chart]
 if opt.emit and (opt.chart is None or (opt.chart==27 and opt.split is None)):p.error('--emit requires one --chart and (when 27) --split')
 for a in charts:
  smt=emit(a);words=columns(b);wl=[w for j,w in enumerate(words[2])if words[5][a,j]]
  cases=[i for i,w in enumerate(wl)if w[:2]==(3,6)]if a==27 else [None]
  if a==27:assert cases==list(range(33,47))
  if opt.split is not None:
   assert opt.split in cases;cases=[opt.split]
  for c in cases:
   f=smt+('\n(assert v%d)'%c if c is not None else '')+'\n(check-sat)\n'
   if opt.emit:print(f,end='');continue
   r=runz3(f);print(a,c,hashlib.sha256(f.encode()).hexdigest(),r,flush=True)
   if r!='unsat':raise SystemExit('not an elimination')
if __name__=='__main__':main()
