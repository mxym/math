"""Zhang, Yongxian. Exhaustive integer verification, standard library and C++17."""
import argparse,math,subprocess,sys,json,tempfile
from pathlib import Path
D=Path(__file__).resolve().parent;sys.path.insert(0,str(D))
from seventeen import params,cases,t
from shortrows import dfs,calc
from frames import gramframes
from prefix import matrix
load=lambda name: json.loads((D/name).read_text())
def dot(u,v):return sum(a*b for a,b in zip(u,v,strict=True))
def cuts():
 pp,table,poss=load('cuts17.json');tt={(l,k):ii for l,k,ii in table};assert len(tt)==len(table);surv=[]
 for l,k in params():
  a=list(cases(l,k))
  if (l,k)not in tt:
   assert a;surv.append([l,k,max(z[0]for z,row in a)]);continue
  v=pp[tt[l,k]];assert all(type(x)is int for x in v) and dot(v,t(l,k))<0 and all(dot(v,row)>=0 for z,row in a)
 assert sorted(set(tt)|set((l,k)for l,k,m in surv))==list(params());assert surv==poss and max(l for l,k,m in surv)==7 and max(m for l,k,m in surv)==8
 print('seventeen',len(tt),'excluded sign-cut parameters;',len(pp),'integer prices;',len(surv),'remaining; |L|<=7, load<=8',flush=True)
def short():
 data=load('short-prices.json');m=10**200;ncol=0;ns=0
 for i,(G,B,ids) in enumerate(dfs()):
  X,U,T,BT,C=calc(G,B,ids);j,v=data[i];assert j==i and all(type(x)is int for x in v)
  n=len(T);assert min(v[n:])>=0;gap=-dot(v,T+BT+[34]);assert gap>0
  for a,b,c in zip(X,U,C,strict=True):assert dot(v[:n],a)+dot(v[n:],list(b)+[c])>=0
  m=min(m,gap);ncol+=len(C);ns+=1
 assert ns==len(data)==321
 print('short residual signatures',ns,'price cases;',ncol,'columns; minimum gap',m,'=> at least 35 common triple sites',flush=True)
def cen(rank=0):
 W=(-5,-5,-3,3,-3,3,5);ct=ps=nr=0;ming=10**200
 with tempfile.TemporaryDirectory()as w:
  exe=Path(w)/'sites';subprocess.run(['c++','-O2','-std=c++17',str(D/'sites.cpp'),'-o',str(exe)],check=True)
  for r in range(1,10):
   if rank and rank!=r:continue
   F=gramframes(r);assert len(F)==(1,7,16,70,125,64,58,53,0)[r-1];data=load('prices-%d.json'%r)if r>=4 and r<9 else []
   for j,(P,tri,det)in enumerate(F):
    arg,G=matrix(P,tri);bb=(' '.join(map(str,arg))+'\n').encode()
    def read(small):
     o=subprocess.run([str(exe)]+(['small']if small else []),input=bb,capture_output=True,check=True).stdout
     return [tuple(map(int,row.split()))for row in o.splitlines()]
    cc=read(True);assert len(set(cc))==len(cc)
    if 5*len(cc)<35:
     if data:assert data[j]==[len(cc),0,'count']
     ct+=1;continue
    X=read(False);assert len(set(X))==len(X) and [q for q in X if q[0]==q[1]==3]==cc;tag,nn,ww,v=data[j];assert tag=='positive' and len(X)==nn and len(cc)==ww
    sg=[(-1 if i&1 else 1,-1 if i&2 else 1)for i in P];T=[99,288,272,900,816,0,0,0]+[22]*r+[108*a for a,b in sg]+[102*b for a,b in sg]
    pairs=[(i,h)for i in range(r)for h in range(i+1)]
    for i,h in pairs:
     a,b=sg[i];c,d=sg[h];z=25200*G[i][h]+15840000+216**2*900*a*c+225**2*816*b*d;assert z%3240000==0;T.append(z//3240000)
    UB=[3,3,7,7,1,7,1,-111,-35]+[5]*len(cc);assert all(type(x)is int for x in v)and min(v[len(T):])>=0;gap=-dot(v,T+UB);assert gap>0
    ix={x:i for i,x in enumerate(cc)};n=len(T)+9;pv=v[:n]
    for x in X:
     m,g,e,f,*zs=x;s=e*m;t=f*g;hs=[400+216*a*s+225*b*t-z for (a,b),z in zip(sg,zs,strict=True)];assert all(h%1800==0 for h in hs);hs=[h//1800 for h in hs]
     z=[1,m,g,m*m,g*g,s,t,s*t]+hs+[s*h for h in hs]+[t*h for h in hs]+[hs[i]*hs[h]for i,h in pairs]+[e,-e,f,-f,int(m==0),int(g==0),int(m==6),-W[m],-int(m==g==3)]
     assert dot(pv,z)+(v[n+ix[x]]if x in ix else 0)>=0
    ps+=1;nr+=len(X);ming=min(ming,gap)
   print('central dimension',r,'positive bases',len(F),'cumulative count / prices',ct,ps,flush=True)
 print('PASS central frames',ct+ps,'count / exact price',ct,ps,'priced columns',nr,'minimum gap',ming if ps else None,flush=True)
if __name__=='__main__':
 if not __debug__:raise RuntimeError('enable assertions')
 p=argparse.ArgumentParser();p.add_argument('--only',choices=('cuts','short','central'));p.add_argument('--rank',choices=range(1,10),type=int);a=p.parse_args()
 if not a.only or a.only=='cuts':cuts()
 if not a.only or a.only=='short':short()
 if not a.only or a.only=='central':cen(a.rank)
