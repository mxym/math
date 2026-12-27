from itertools import combinations,combinations_with_replacement as cwr,permutations,product
from collections import Counter
def p2cases():
 # U endpoint values -1/0/+1, C3=3, C4=4. Exactly 3 U-U pairs and two C3/two C4 in U-C pairs.
 for w in cwr(tuple(cwr((-1,0,1),2)),3):
  for c3,c4 in product(cwr((-1,0,1),2),repeat=2):
   pairs=w+tuple((u,3)for u in c3)+tuple((u,4)for u in c4);ends=tuple(a for e in pairs for a in e)
   if ends.count(1)!=3 or ends.count(-1)!=1 or (1,1)in pairs:continue
   L3=tuple(i for i,j in enumerate(ends)if j==3);L4=tuple(i for i,j in enumerate(ends)if j==4);z=L4;Ls=[]
   for pair in combinations(range(14),2):
    if pair[0]^1==pair[1]or not all(ends[x]in(1,3)for x in pair)or not any(x in L3 for x in pair):continue
    Ls.append(pair)
   # labeled 2-by-2 C3/F3 must be symmetric under f. Avoid duplicate ordered cells by equivalent automorphisms of the p local matching preserving types.
   seen={}
   for A1,A2 in permutations(Ls,2):
    if (L3[0]in A2)!=(L3[1]in A1):continue
    if (not any(ends[x]==1 for x in A1))and(not any(ends[x]==1 for x in A2)):continue
    # Graph automorphism of colored matched pairs also permits exchanging the two named f-pairs.
    keys=[]
    for sw in (0,1):
     AA=(A2,A1) if sw else(A1,A2);ll=L3[::-1]if sw else L3;spec=[]
     for i in range(0,14,2):
      val=lambda x:(ends[x],int(x==ll[0]),int(x==ll[1]),int(x in AA[0]),int(x in AA[1]))
      spec.append(tuple(sorted((val(i),val(i+1)))))
     keys.append(tuple(sorted(spec)))
    key=min(keys);seen.setdefault(key,(ends,L3,L4,(A1,A2)))
   yield from seen.values()
from itertools import product,combinations,permutations
def foursets(case):
 ends,L3,L4,FF=case
 assert all(ends[j^1]==0 for j in L3+L4)
 U=[j^1 for j in L3];pos=[next(x for x in k if ends[x]==1)for k in FF]
 assert len(set(U+pos))==4
 opts=[];a=[]
 for bits in product((0,1),repeat=4):
  local=tuple(sorted([x for b,x in zip(bits,U+pos)if not b]))
  if len(local)not in(1,2):continue
  choices=[(local,())]if len(local)==2 else [(tuple(sorted(local+(k,))),(j,))for j,k in enumerate(L4)]
  for slot,at in choices:
   if slot in FF or slot==L4 or slot[0]^1==slot[1]:continue
   a.append((bits,slot,at))
 for x,y in permutations(a,2):
  if sum(i!=j for i,j in zip(x[0],y[0]))!=2:continue
  if x[1]==y[1] or ((1 in x[2])!=(0 in y[2])):continue
  # The two distinct F4 have already exhausted their two common neighbors in X; common p-anchor C4 would be an additional ordinary common neighbor.
  if set(x[2])&set(y[2]):continue
  opts.append((x,y))
 return opts
from itertools import combinations,product
from collections import Counter
import numpy as np
from scipy.sparse import coo_matrix,vstack,csr_matrix
def motif(case,bs,hh,theta):
 sig,C3,C4,FF=case;U=[x^1 for x in C3];U4=[x^1 for x in C4];b=[next(j for j in ff if sig[j]==1)for ff in FF];r=[16,17];dv=[18,19];v=[20,21];z=15;p=14;f3=[23,24];f4=[25,26];C=C3+C4;F=tuple(f3+f4);N=27
 ei=next(j for j in range(2)if not bs[0][0][j]);er=1-ei;hb=next(j for j in range(2)if not bs[hh][0][j+2]);vb=1-hb
 if tuple(sorted((C3[er],b[hb])))in FF:return
 X=set(range(N))-set(C)-set(F);cS=[{p,U[j],r[j]}for j in range(2)]+[{p,U4[j],z,dv[j]}for j in range(2)];fS=[{z,v[j],b[j]}for j in range(2)]+[{U[ei],r[er],*(v[j]if bs[k][0][j+2]else b[j]for j in range(2))}for k in range(2)]
 parents={z:C4,r[er]:(C3[er],b[hb]),**dict(zip(f3,FF)),**dict(zip(f4,[w[1]for w in bs]))}
 def e(i,j):return(min(i,j),max(i,j))
 known={}
 def declare(i,j,w):
  ed=e(i,j);assert ed not in known or known[ed]==int(w),(ed,w,known.get(ed));known[ed]=int(w)
 for i in range(N):declare(i,i,0)
 for i in range(14):declare(p,i,1)
 for i in range(15,N):declare(p,i,0)
 for i,j in combinations(range(14),2):declare(i,j,(i^1)==j)
 for k,a in parents.items():
  for j in range(14):declare(k,j,j in a)
 for x,s0 in zip((*C,*F),cS+fS):
  for j in X:declare(x,j,j in s0)
 for a0,b0 in combinations(F,2):declare(a0,b0,0)
 sign=[(0 if j>=3 else j)for j in sig]+[-1,0,0,0,-1,-1,1,1,1,-1,-1,-1,-1]
 plus=[j for j,vv in enumerate(sign)if vv==1];minus=[j for j,vv in enumerate(sign)if vv==-1];q=sign.index(-1)
 for i,j in combinations(plus,2):declare(i,j,0)
 for i,j in combinations(minus,2):declare(i,j,{i,j}=={p,q})
 for j in range(2):
  declare(r[er],v[j],j==hb and theta);declare(U[ei],v[j],j==vb or not theta)
 declare(dv[hh],22,1)
 for j in range(2):declare(dv[hh],v[j],0)
 declare(dv[hh],z,1);declare(dv[1-hh],z,0)
 declare(v[0],z,1);declare(v[1],z,1);declare(22,z,0)
 return 0,0,0,0,0,locals()
def lifted_core(case,bs,hh,theta,capmode=1):
 W=motif(case,bs,hh,theta)
 if W is None:return
 _,_,_,_,_,vv=W
 loc=vv;C3,C4,U,U4,bp,r,dv,V,z,p,F3,F4,core,F8,X,cS,fS,known,sg,ei,er,hb,vb=[loc[k]for k in ('C3','C4','U','U4','b','r','dv','v','z','p','f3','f4','C','F','X','cS','fS','known','sign','ei','er','hb','vb')]
 N=27;X=sorted(X);q=sg.index(-1);P=[j for j in range(27)if sg[j]==1];Q=[j for j in range(27)if sg[j]==-1]
 def mask(S):return sum(1<<j for j in S)
 Xm=mask(X);Pm=mask(P);Qm=mask(Q);locm=(1<<14)-1;cM=list(map(mask,cS));fM=list(map(mask,fS))
 cp=[0]*N;zero=[0]*N
 for (i,j),a in known.items():
  if a:cp[i]|=1<<j;cp[j]|=1<<i
  else:zero[i]|=1<<j;zero[j]|=1<<i
 vals=[]
 def emit(i,m,s,ddlim,extra):
  pcnt=(m&Pm).bit_count();ncnt=(m&Qm).bit_count();xh=(m&Xm).bit_count()
  if s==1 and pcnt or s==0 and pcnt>2 or s==-1 and pcnt!=(3 if i in(p,q)else 2):return
  neg=4*s+2+pcnt-ncnt
  if neg<0 or neg>9:return
  if i==-1:
   if s==-1 and neg:return
   if any((m&cp[j]).bit_count()>2-((m>>j)&1)for j in range(N)):return
   if any((m&a).bit_count()>2 for a in cM+fM):return
  else:
   if any((m&cp[j]).bit_count()>2-((m>>j)&1)for j in range(N)if i!=j):return
  if i==-2:
   if m.bit_count()+neg>14:return
   if any((m&cp[j]).bit_count()>2-((m>>j)&1)for j in range(N)):return
   if any((m&a).bit_count()>2-((m>>j)&1)for j,a in zip((*core,*F8),cM+fM)):return
   vals.append((i,m,s,0,neg,xh,extra));return
  lo=neg
  hi=min(ddlim,14-m.bit_count(),neg+8)
  if i==-1 and s==-1:hi=min(hi,8)
  for dp in range(lo,hi+1):vals.append((i,m,s,dp,neg,xh,extra))
 for i in range(N):
  if i<15:lc=[cp[i]&locm]
  else:lc=[mask(j) for j in combinations(range(14),2)if not(mask(j)&zero[i])and(cp[i]&locm)&~mask(j)==0]
  tail=[j for j in range(14,N)if not((cp[i]|zero[i])>>j)&1]
  ts=[mask(j for k,j in enumerate(tail)if s>>k&1)for s in range(1<<len(tail))]
  for lc0 in lc:
   for tt in ts:
    m=(cp[i]&~locm)|lc0|tt
    if i==dv[hh]and sum((m>>j)&1 for j in P if j<14)!=1:continue
    emit(i,m,sg[i],0 if i in (*core,*F8) or i==p else 14,0)
 for lpair in combinations([x for x in X if x<14],2):
  if lpair[0]^1==lpair[1]:continue
  if lpair in [tuple(sorted(u[1]))for u in bs]:continue
  ml=mask(lpair)
  for tt in range(1<<8):
   m=ml+(tt<<15)
   for s in [-1,0]:
    emit(-1,m,s,14,0)
 usedslot={cp[k]&locm for k in range(15,N)if(cp[k]&locm).bit_count()==2}
 for lpair in combinations(range(14),2):
  if lpair[0]^1==lpair[1]:continue
  ml=mask(lpair)
  if ml in usedslot:continue
  for tt in range(1<<12):emit(-2,ml+(tt<<15),0,0,0)
 # f commutes ordinary adjacency, preserves B B^t, and interchanges the 4 C/F pairs.
 def key(m):
  c=tuple((m>>x)&1 for x in core)+tuple((m&a).bit_count()for a in cM)
  f=tuple((m>>x)&1 for x in F8)+tuple((m&a).bit_count()for a in fM)
  return c,f
 ordinary={*core,*F8,-2};keylist={key(m)for i,m,*_ in vals if i in ordinary}
 vals=[x for x in vals if x[0]not in ordinary or key(x[1])[::-1]in keylist]
 dat=np.array(vals,np.int64);ii,mm,ss,dp,ng,baseh,extra=dat.T;n=len(ii);gg=[(ii==i).astype(np.int32)for i in range(N)];nn=ii==-1;ac=[((mm>>i)&1).astype(np.int32)for i in range(N)];A=np.asarray(ac,np.int32);XX=(nn|np.isin(ii,X)).astype(np.int32);h=(baseh+dp).astype(np.int32);R=[];rs=[];L=[];ds=[]
 def eq(a,b):R.append(csr_matrix(np.asarray(a,np.int32)[None,:]));rs.append(b)
 def le(a,b):L.append(csr_matrix(np.asarray(a,np.int32)[None,:]));ds.append(b)
 for i in range(N):eq(gg[i],1)
 oo=ii==-2
 eq(oo,55)
 for i in range(N):eq(ac[i],14)
 for u,v in combinations(range(14),2):
  if (u^1)!=v:eq((nn|oo|(ii>=15))*ac[u]*ac[v],1)
 # whole ordinary graph f swaps eight-site adjacency AND the eight X-contact counts
 sk={};ar=[];cl=[];wt=[]
 for ix in np.flatnonzero(oo|np.isin(ii,[*core,*F8])):
  c,f=key(int(mm[ix]))
  if c==f:continue
  kv=min((c,f),(f,c));rid=sk.setdefault(kv,len(sk));ar.append(rid);cl.append(ix);wt.append(1 if c<f else -1)
 if ar:R.append(coo_matrix((np.asarray(wt,np.int32),(ar,cl)),shape=(len(sk),n)).tocsr());rs.extend([0]*len(sk))
 eq(nn&(ss==-1),9);eq(nn&(ss==0),8)
 # unknown positive sites were all included; all remaining negatives are precisely nine H sites
 for j in range(N):
  if j in X:
   eq(gg[j]*dp-nn*ac[j],0);eq(gg[j]*ng-(nn&(ss==-1))*ac[j],0)
  else:assert all(v==0 for v in dp[ii==j])
 eq(nn*((ss==-1)*dp-(ss==0)*ng),0)
 for i,j in combinations(range(N),2):
  if (i,j)not in known:eq(gg[i]*ac[j]-gg[j]*ac[i],0)
  co=ac[i]*ac[j]+gg[i]*ac[j]
  eq(co,2)
 eq(XX*h,240);le(XX*np.maximum(h-7,0),18)
 for j in range(4):
  for i in range(j+1):
   def foot(B):return np.isin(ii,list(B)).astype(np.int32)
   def deg(B):return A[list(B)].sum(0,dtype=np.int32)
   bl,dlo=foot(cS[i]),deg(cS[i]);br,dro=foot(fS[i]),deg(fS[i]);ch,fh=deg(cS[j]),deg(fS[j])
   eq(bl*ch-br*fh,0);eq(XX*(dlo*ch-dro*fh),0)
   if i!=j:
    eq(bl*fh-br*ch,0);eq(XX*(dlo*fh-dro*ch),0)
 return vstack(R,format='csr'),np.array(rs,np.int32),vstack(L,format='csr'),np.array(ds,np.int32)

def run():
 import json,base64,zlib
 from pathlib import Path
 cells=list(p2cases());assert len(cells)==274
 data={}
 for j in (139,141,144,146):data.update(json.loads((Path(__file__).parent/f'prices-{j}.json').read_text()))
 metrics=[];cover=set();dup=[];each=Counter()
 for i in (139,141,144,146):
  opts=[a for a in foursets(cells[i])if len(a[0][2])==0 and a[0][0][:2]==a[1][0][:2]];assert len(opts)==4
  for j,bs in enumerate(opts):
   for t in (0,1):
    key=f'{i}/{j}/{t}';W=lifted_core(cells[i],bs,0,t)
    if W is None:dup.append(key);continue
    E,b,L,d=W;M=vstack([E,-L],format='csr',dtype=np.int64);bc=np.r_[b,-np.asarray(d,np.int64)]
    entries=json.loads(zlib.decompress(base64.b64decode(data[key])));y=np.zeros(len(bc),np.int64)
    assert len(entries)==len(set(k for k,x in entries))
    for k,x in entries:assert 0<=k<len(bc) and isinstance(x,int);y[k]=x
    assert (len(bc)*max(map(abs,map(int,y)))*max(int(abs(M).max()),int(abs(bc).max()))) < 2**62
    assert np.min(y[len(b):],initial=0)>=0 and max(y@M)<=0 and int(y@bc)>0
    metrics.append((M.shape[1],int(y@bc)));cover.add(key);each[i]+=1
 assert len(dup)==16 and set(data)==cover and list(each.values())==[4]*4
 print('PASS all 4 neutral roots, 32 directed cells = 16 duplicate p-slots + 16 strict full-graph prices; total columns and minimum positive integer margin:',sum(n for n,_ in metrics),min(v for _,v in metrics))
if __name__=='__main__':run()
