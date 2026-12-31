"""All low-positive pole charts of a twelve-odd four-mother square; original integers only."""
import sys,itertools,collections,importlib.util,subprocess,tempfile,json
from pathlib import Path as P
import numpy as np
own=P(__file__).resolve().parent
def mod(k,file):
 s=importlib.util.spec_from_file_location(k,file);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def chart(t,C,f,y,d,p,delta):
 S=[];N=[]
 def add(x,n,h=0):
  assert n>=0
  if n:S.append(tuple(x+[h]));N.append(n)
 def role(c,b,n,h=0):add([-int(i==c)for i in range(4)]+[-(b>>i&1)for i in range(4)],n,h)
 for i in range(4):add([3 if i==j else -((i-j)%2)for j in range(4)]+[0 if i==j else -1 if(i-j)%4==2 else 1 for j in range(4)],1)
 for i in range(4):add([-int(j in(i,(i+1)%4))for j in range(4)]+[-1]*4,1)
 for i,(O,nt,a,single)in enumerate(C):
  for b,v in collections.Counter(O).items():
   h=p[i]if b==0 else 0;role(i,b,h,-1);role(i,b,v-h)
  for b,n in enumerate(single):
   h=2-p[i]if b==d else 0;role(i,1<<b,h,-1);role(i,1<<b,n-h)
  role(i,15^(1<<((i+2)%4)),a)
 for b,n in zip((3,5,9,6,10,12),f):role(-1,b,n)
 for j,n in enumerate(y):
  h=delta if j==d else 0;role(-1,1<<j,h,-1);role(-1,1<<j,n-h)
 role(-1,15^(1<<d),1,3);h=6-delta;role(-1,0,h,-1);role(-1,0,50-sum(f)-sum(y)-h)
 assert sum(N)==99 and len(set(S))==len(S);F=np.asarray(S,int);n=np.asarray(N,int);Q=np.array([1,1,1,1,2,2,2,2,1]);W=F[:,4:8].sum(1)-F[:,:4].sum(1)
 assert n[W==1].sum()==t and n[W%2==1].sum()==12 and n[W==-3].sum()==1
 G=(F.T*n)@F;assert np.array_equal(n@F,-11*Q)and np.array_equal(G.diagonal(),np.where(Q==1,23,26))
 return n,F,Q,G
def direct(n,F,Q,G,vec,deny):
 for q,g,V in zip(Q@vec,(vec*(G@vec)).sum(0),(F@vec).T):
  if deny(q,g)or any(deny(q+a,g+23+2*a*(7*w+2*q))for a in (-1,1)for w in set(V)):return True
 return False
def price(data,mask,entry):
 N,F,Q,G=data;L=len(N);E=np.zeros((L,L),int);E[np.tril_indices(L)]=list(map(int,mask));E+=np.tril(E,-1).T
 neg=F[:,4:8]<0;sees=(F[:,:4]<0).astype(int)@(F[:4,4:8]>0).astype(int)
 for i in range(L):
  for j in range(i+1):
   if any(neg[i]&neg[j]&((sees[i]==0)|(sees[j]==0))):E[i,j]&=1
   if not E[i,j] and(i!=j or N[i]>1):return 'direct'
 assert entry is not None
 gap,v=entry;F=F.tolist();N=N.tolist();Q=Q.tolist();y=[0]*(10*L)
 for i,z in v:assert 0<=i<len(y)and y[i]==0 and type(z)is int and z;y[i]=z
 r=sum(N[i]*(14*y[10*i]+sum((-4*F[i][k]-2*Q[k])*y[10*i+1+k]for k in range(9)))for i in range(L))
 for i in range(L):
  for j in range(i+1):
   m=int(E[i,j]);h=N[i]*N[j]if i!=j else N[i]*(N[i]-1)//2;lo=0 if m&1 else h;hi=h if m&2 else 0
   z=sum(a*b for a,b in zip(y[10*i:10*i+10],[1]+F[j]))+sum(a*b for a,b in zip(y[10*j:10*j+10],[1]+F[i]));r-=max(lo*z,hi*z)
 assert r==gap>0
 return 'price'
def main(t,six,eight,exe):
 h=mod('parent',six/'verify.py');a=mod('pole8',eight/'verify.py');D=json.loads((eight/'directions.json').read_text())[1]+[v+[0]for v in json.loads((six/'directions.json').read_text())];vec=np.asarray(D,int).T
 ys=json.loads((own/('five.json'if t==5 else 'four.json')).read_text());Y={(ix,tuple(p),delta):v for (ix,p,delta),v in ys};assert len(Y)==len(ys);used=set();cnt=collections.Counter();pi=[];dl=[]
 for ix,(C,f,y,zs)in enumerate(h.gen(t)):
  if len(zs)!=1:continue
  d=zs[0];cnt['base']+=1
  for p in itertools.product(range(3),repeat=4):
   delta=sum(p)-4
   if delta<0 or delta>1 or delta>y[d]or sum(p)>t or any(p[i]>w[1]or 2-p[i]>w[3][d]for i,w in enumerate(C)):continue
   cnt['refined']+=1;data=chart(t,C,f,y,d,p,delta);N,F,Q,G=data
   if direct(N,F,Q,G,vec,a.deny):cnt['direct8/9']+=1;continue
   dl.append(((ix,p,delta),data));pi.append(' '.join(map(str,[len(N),9,*G.ravel(),*np.c_[N,F].ravel()])))
 result=subprocess.run([exe],input='\n'.join(pi)+'\n',capture_output=True,text=True,check=True).stdout.splitlines();assert len(dl)==len(result)
 for (key,data),r in zip(dl,result):
  if r in('PAIR','FIELD'):cnt[r]+=1;continue
  L=len(data[0]);assert len(r)==L*(L+1)//2 and set(r)<=set('0123');k=price(data,r,Y.get(key));cnt[k]+=1
  if k=='price':used.add(key)
 assert used==set(Y)
 expected={4:(5781,1507,1231,208,66,0,2),5:(2854,2124,2007,87,16,0,14)}
 assert tuple(cnt[k] for k in ('base','refined','direct8/9','PAIR','FIELD','direct','price'))==expected[t]
 print(t,dict(cnt),'terms',sum(len(v[1]) for v in Y.values()),'min',min((v[0]for v in Y.values()),default=None),flush=True)
 assert cnt['refined']==sum(cnt[k]for k in ('direct8/9','PAIR','FIELD','direct','price'))
 print('PASS',t,flush=True)
if __name__=='__main__':
 si,ei=map(lambda s:P(s).resolve(),sys.argv[1:3])
 with tempfile.TemporaryDirectory()as td:
  exe=P(td)/'pair';subprocess.run(['g++','-O3','-std=c++17',str(own/'pole_pair.cc'),'-o',str(exe)],check=True)
  for t in (map(int,sys.argv[3:])if len(sys.argv)>3 else (4,5)):main(t,si,ei,exe)
