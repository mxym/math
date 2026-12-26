from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent))
from scalar import val,db,native,norms,inside,full,scverify
from plane import covered
import itertools as I,numpy as np
def data(board,aug=False,cond=None):
 if cond is None:cond={}
 V=np.array([[x,y]for x,y,n in board],dtype=np.int16);N=np.array([n for x,y,n in board],dtype=np.int16);k=len(N);u=sum(N);tot=int(np.prod(1+N.astype(np.int64)));x=np.arange(tot);Q=np.zeros((k,tot),dtype=np.int8)
 for j,n in enumerate(N):Q[j]=x%(n+1);x//=n+1
 qp=((V.T@Q)%7)*5%7 # 3^-1=5
 cc=qp[0]*7+qp[1];clist=[0]+[7*x+y for x,y,n in board];ci=np.full(49,-1,dtype=int);ci[clist]=np.arange(k+1)
 K=ci[cc];dd=Q.sum(0);ok0=(K>=0)&(dd<=14)
 for j,n in enumerate(N):ok0&=(K!=j+1)|(Q[j]<n)
 Q=Q[:,ok0];K=K[ok0];d=dd[ok0]
 masks=[K==a for a in range(1,k+1)];opp=[]
 for (v,w) in V:opp.append(ci[(-v%7)*7+(-w%7)]-1)
 for t in range(20):
  ds=[];sees=[]
  for a,mask in enumerate(masks):
   if not mask.any():return 'empty',[]
   ds.append(d[mask].min());sees.append(Q[:,mask].max(1)>0)
  m0=[sum(m)for m in masks]
  for a,mask in enumerate(masks):
   other=N[opp[a]]if opp[a]>=0 else 0
   idx=np.flatnonzero(mask);qq=Q[:,idx];dy=d[idx];ww=(np.array(ds)-1)@qq
   ok=(ww<=2*u-16)&(30-2*u-dy+ww<=2*other)
   if not all(row[a] for row in sees):ok&=np.all(qq[np.array([not row[a]for row in sees])]==0,axis=0)
   mask[idx[~ok]]=False
  if [sum(m)for m in masks]==m0:break
 j0=(K==0)

 keep=np.any(np.array([j0]+masks),axis=0);Q=Q[:,keep].copy().astype(np.int16);K=K[keep];d=d[keep]

 equals=[];conds=[];masks=None
 if aug:
  O=np.array([0,*[x*7+y for x,y,n in board]])
  masks=np.ones(len(K),dtype=bool);conds=[];equals=[]
  for tx,ty in [(1,j)for j in range(7)]+[(0,1)]:
   phi=(V[:,0]*tx+V[:,1]*ty)%7;n6=tuple(int(N[phi==i].sum())for i in range(1,7));R=inside(n6)
   if R is None:return 'empty',[]
   proj=np.array([int(32)**i for i in range(6)],np.int64)
   pix=np.array([proj[i-1] if i else 0 for i in phi],np.int64);pc=pix@Q
   centers=np.array([0,*map(int,phi)])[K]
   for i in range(6):
    if n6[i]:
     okcodes=np.array([proj@np.array(q) for q in R[i]],np.int64);masks &= (centers!=i+1)|np.isin(pc,okcodes)
   for scale0 in range(1,4):
    w=(phi*scale0+3)%7-3;ce=np.array([0,*map(int,w)])[K];a=int(w@N)//7;assert int(w@N)%7==0
    w2=int(w.astype(np.int64)**2@N); yy,zz=norms(a,w2%7);tot=w2+4*a*a
    near=(w.astype(np.int16)@Q+4*ce);assert np.all(near%7==0);z=(near//7).astype(np.int16);y=(ce-z).astype(np.int16)
    ylo=np.full(len(K),yy,np.int16);zlo=np.full(len(K),zz,np.int16)
    for t in [-2,-1,1,2]:
     yf,zf=norms(a-t,w2%7)
     ylo=np.maximum(ylo,yf+2*t*(7*y+2*a)-23*t*t)
     zlo=np.maximum(zlo,zf+2*t*(7*z+2*a)-30*t*t)
    yvs=range(yy,tot-zz+1,14)
    if not len(yvs):return 'empty',[]
    valid=np.any(np.array([(ylo<=i)&(zlo<=tot-i)for i in yvs]),axis=0)
    if (tx,ty,scale0) in cond:
     val=cond[tx,ty,scale0];assert val in yvs;valid&=(ylo<=val)&(zlo<=tot-val);equals.append((y*y,val))
    masks&=valid
    conds.append((y,yy,tot-zz))
  if not np.any(masks)or set(K[masks])!=set(range(k+1)):return 'empty',[]
  Q=Q[:,masks];K=K[masks];d=d[masks]

 E=[];r=[]
 def add(x,y):E.append(x.astype(np.int16));r.append(int(y))
 for a,n in enumerate([99-u,*N]):add(K==a,n)
 for j in range(k):add(Q[j],14*N[j])
 for i,j in I.combinations(range(k),2):add((K==i+1)*Q[j]-(K==j+1)*Q[i],0)
 for i in range(k):
  for j in range(i+1):
   if i==j:add(Q[i]*(Q[i]-1)+(K==i+1)*Q[i],2*N[i]*(N[i]-1))
   else:add(Q[i]*Q[j]+(K==i+1)*Q[j],2*N[i]*N[j])
 
 for yy,v in equals:add(yy[masks],v)
 meq=len(r)
 for y,lo,hi in conds:
  add(y[masks]**2,lo);add(-y[masks]**2,-hi)
 E=np.array(E);r=np.array(r);return E,r,K,d,meq

def maskproof(row,pr,aug=False,cond=None):
    d=data(row,aug,cond)
    if pr==0:assert len(d)==2 and d[0]=='empty';return
    assert len(d)==5
    E,r,K,degree,meq=d
    assert all(a>=0 for a in pr[meq:])
    val(E,r,pr)
def main():
    scverify();rec=db();boards=covered(rec['scalar'])
    nn=(0,3,7,7,3,0);rows,E,r=full(nn,inside(nn));valid=((80,26,34),(94,40,34))
    native(nn,rows,E,r,rec['p20'],set(valid))
    def branch(t,f,vs):
        sc=pow(f,-1,7)
        n=[0]*7
        for x,y,k in boards[45]:n[(t[0]*x+t[1]*y)%7]+=k
        assert tuple(n[j*f%7]for j in range(1,7))==nn
        return {(*t,min(k*sc%7,-k*sc%7)):v for k,v in enumerate(vs,1)}
    stats=[0,0,0,0]
    for i,row in enumerate(boards):
        if i in rec['basic']:
            maskproof(row,rec['basic'][i]);stats[0]+=1
        elif i in rec['extra']:
            maskproof(row,rec['extra'][i],True);stats[1]+=1
        elif i==45:
            for j,(a,b) in enumerate(I.product(valid,repeat=2)):
                c={**branch((1,3),1,a),**branch((1,5),2,b)}
                maskproof(row,rec['b45'][j],True,c)
            stats[2]+=1
        else:
            maskproof(row,0,True);stats[3]+=1
    assert stats==[282,0,1,9]
    print('covered by primary, extra-dual, four-way and empty:',stats)
    print('PASS rank-42 N412 radial price 156 excluded on all 292 orbits')
if __name__=='__main__':main()
