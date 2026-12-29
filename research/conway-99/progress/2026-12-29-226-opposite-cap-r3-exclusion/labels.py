import itertools,numpy as np,os,time
from functools import lru_cache
from collections import Counter
@lru_cache(None)
def choices(l,u):
 if l<0:return ()
 if not u:return ((),) if l==0 else ()
 return tuple((i,)+p for i in range(max(0,l-sum(u[1:])),min(l,u[0])+1)for p in choices(l-i,u[1:]))
def option(a,gp,pp,bs,cs,bm,E,b,c):
 s,k,vec=a;z=gp[s][0];fb=bs[s];fc=cs[s];v=np.array(vec)
 nr0=4-4*fb+int(z<2);remain=14-v.sum()
 nd=[k-v@((b==-1)*(c==0)),k+4*(fb-fc)-v@((c==-1)*(b==0)),nr0-k-v@((b==-1)*(c==-1))]
 nd.append(remain-sum(nd));g=len(gp);rv=np.array([2-v[w]-v@E[w]for w in range(4)],int)
 ub=np.minimum(pp-(np.arange(g)==s),np.array(nd)[bm])
 for i,(zt,*_)in enumerate(gp):
  if zt==z and z<4:ub[i]=min(1,ub[i])
  if zt<4:ub[i]=min(ub[i],rv[zt])
 ord0=[[i for i in range(g)if bm[i]==f]for f in range(4)];order=sum(ord0,[]);inv=np.argsort(order)
 opts=[choices(int(nd[f]),tuple(int(ub[i])for i in ix))for f,ix in enumerate(ord0)]
 out=np.empty((0,g),int)
 if all(opts):
  from itertools import product
  d=np.array([sum(o,())for o in product(*opts)],dtype=np.int16)[:,inv]
  for w in range(4):
   f=np.array([zs==w for zs,*_ in gp]);d=d[d[:,f].sum(1)<=rv[w]]
  out=d
 return out
def setup(es,M,tar,cost,labels,gp,pop,E,b,c):
 n=17;g=len(gp);N=len(labels);n0=M.shape[1];bs=np.array([t[1]for t in gp]);cs=np.array([t[2]for t in gp]);AS=bs*(1-cs);BS=cs*(1-bs);RS=bs*cs; pp=np.array([pop[t]for t in gp]);bm=np.array([{0:3,1:0,2:1,3:2}[k]for k in AS+2*BS+3*RS])
 # flip p,q together, and optionally swap negative-cap names and the two corresponding mother fields (the latter flips A/B)
 li={v:i for i,v in enumerate(labels)};gi={v:i for i,v in enumerate(gp)};zz=[]
 for fl in itertools.product((0,1),repeat=2):
  f,sw=fl
  for h in itertools.permutations(range(3)):
   if frozenset((h[j],h[i])if f else(h[i],h[j])for i,j in es)!=frozenset(es):continue
   w=[f,1-f,2+sw,3-sw,*[4+2*(s^f)+(t^sw)for s in range(2)for t in range(2)],*[8+h[i]for i in range(3)],*[11+3*(s^f)+h[i]for s in range(2)for i in range(3)]]
   inv=np.argsort(w)
   ng=[gi[((s^f)if s<2 else (s^sw)if s<4 else 4,c if sw else b,b if sw else c)]for s,b,c in gp]
   z=[li[ng[t],k+4*sw*(bs[t]-cs[t]),tuple(v[j]for j in inv)]for t,k,v in labels]
   for k in range(6):z.extend([N+4*(w[11+k]-11)+j for j in range(4)])
   zz.append((z,ng))
 orig=np.min([z for z,ng in zz],0);reps=[i for i,a in enumerate(orig)if i==a]
 opt={i:option(labels[i],gp,pp,bs,cs,bm,E,b,c)for i in reps if i<N}
 print('STAR',es,'sym',len(zz),'reps',len(reps),'Orbits integer cols',sum(map(len,opt.values())),'hist',Counter(len(str(len(v)+1))-1for v in opt.values()),flush=True)
 from price import check
 return check(es,labels,gp,pop,M,tar,cost,E,zz,reps,opt)
