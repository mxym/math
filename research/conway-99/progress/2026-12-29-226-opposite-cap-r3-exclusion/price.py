import numpy as np,itertools,os,json
def check(es,labels,gp,pop,M,tar,cost,E,zz,reps,opt):
 g=len(gp);n=17;ns=len(labels);na=len(tar);pa=list(itertools.combinations(range(g),2));pi={q:i for i,q in enumerate(pa)}
 tar=np.r_[tar,np.tile([2*pop[t]for t in gp],17),np.zeros(len(pa),int),2]
 tot=na+n*g+len(pa)+1;mult=len(zz);dat=[]
 for i in reps:
  if i<ns and len(opt[i])==0:continue
  C=np.zeros(tot,dtype=int);Y=np.zeros((g,tot),dtype=int)
  for z,ng in zz:
   j=z[i];C[:na]+=M[:,j];C[-1]+=cost[j]
   if i>=ns:continue
   ss,k,vt=labels[j];vv=np.array(vt,int);C[na:na+n*g].reshape(n,g)[:,ss]+=(np.eye(n,dtype=int)+E)@vv
   for l in range(g):
    t=ng[l];Y[l,na:na+n*g].reshape(n,g)[:,t]+=vv
    if ss<t:Y[l,na+n*g+pi[ss,t]]+=1
    if t<ss:Y[l,na+n*g+pi[t,ss]]-=1
  m=C+opt[i]@Y if i<ns else C[None,:]
  assert np.abs(m).max()<32000
  dat.append(m.astype(np.int16))
 A=np.vstack(dat);del dat

 name='none'if not es else ''.join(str(x)+str(y)for x,y in es)
 n,v,expected=json.load(open('prices.json'))[name]
 w=np.zeros(n,dtype=np.int64)
 for i,m in v:w[i]=m
 assert w[-1]<=0 and np.abs(w).max()<100000000
 maxA=int(np.abs(A).max());maxt=int(np.abs(tar).max())
 assert max(maxA,maxt)*len(w)*max(1,int(np.abs(w).max()))<10**17
 rx=int((A@w).max());dy=int(w@tar)
 gap=mult*dy-88*max(0,rx)
 assert gap==expected and gap>0
 print('exact',name,len(A),'integer configurations, price',rx,dy,'strict gap',gap,flush=True)
 return len(A)
