#!/usr/bin/env python3
"""Pure integer replay; stdlib and C++17. Optional argument: worker count (default 1)."""
import base64,collections,concurrent.futures,gzip,itertools,json,pathlib,subprocess,sys,tempfile,os
from parents4 import parents
here=pathlib.Path(__file__).resolve().parent
D=json.loads(gzip.decompress(base64.b64decode(''.join(f.read_text().strip()for f in sorted(here.glob('price-*.b64'))))))
qs=(1,1,1,1,2,2,2,2)
def board(r):
 c=r[:20:2];neg=r[1:20:2];R=collections.Counter()
 def add(a,b=1):
  if b:R[tuple(a)]+=b
 for i in range(4):add([3 if i==j else -((i-j)%2)for j in range(4)]+[0 if i==j else -1 if (i-j)%4==2 else 1 for j in range(4)])
 for i in range(4):add([-int(j in(i,(i+1)%4))for j in range(4)]+[-1]*4)
 def role(i,m):return [-int(i==j)for j in range(4)]+[-(m>>j&1)for j in range(4)]
 for i,m in zip(c,neg):add(role(i,m))
 for i in range(4):
  for g in range(5):add(role(i,15^(1<<((2+i)%4))if g==0 else 1<<(g-1)),r[20+5*i+g])
 for m,n in zip((3,5,9,6,10,12),r[40:46]):add(role(-1,m),n)
 add(role(-1,0),51-sum(i<0 for i in c)-sum(r[40:46]))
 S=list(R);N=list(R.values());assert sum(N)==99 and min(N)>0
 G=[[sum(n*s[i]*s[j]for s,n in zip(S,N))for j in range(8)]for i in range(8)]
 for i in range(8):assert G[i][i]==(23 if i<4 else 26)
 return S,N,G
def price(y,S,n,E):
 L=len(S);F=[(1,*s)for s in S];v=[0]*(9*L)
 for j,z in y[1]:
  assert v[j]==0;v[j]=z
 b=sum(v[i*9]*14*n[i]+sum(v[i*9+1+h]*n[i]*(-4*S[i][h]-2*qs[h])for h in range(8))for i in range(L))
 gap=b;it=iter(E)
 for i in range(L):
  for k in range(i+1):
   mask=int(next(it));cap=n[i]*n[k]if i!=k else n[i]*(n[i]-1)//2
   if not cap:continue
   lo=cap if not(mask&1)else 0;hi=cap if mask&2 else 0
   t=sum(v[i*9+a]*F[k][a]+v[k*9+a]*F[i][a]for a in range(9));gap-=max(t*lo,t*hi)
 assert next(it,None)is None and gap==y[0]>0
def forbidden(q,n):
 q=abs(q);return n<11*q or q==0 and(0<n<14 or n in(16,24,26))or q==1 and n<=21 or q==2 and(n<=24 or n==28)
def replay(j,b,exe):
 S,N,G=b;ids=[str(len(S)),*(str(x)for row in G for x in row),*(str(x)for n,s in zip(N,S)for x in (n,*s))]
 out=subprocess.run([exe],input=' '.join(ids)+'\n',text=True,check=True,capture_output=True).stdout.split()
 if out==['NONE']:return 'pair'
 if out[0]=='EMPTY':assert len(out)==2 and int(out[1])>0;return 'triple'
 assert out[0]=='LIVE'and len(out)==3;assert len(out[2])==len(S)*(len(S)+1)//2
 if j in D['open']:return 'retained'
 price(D['prices'][str(j)],S,N,out[2]);return 'price'
def main():
 m=int(sys.argv[1])if len(sys.argv)>1 else 1
 assert 1<=m<=32
 raws=list(parents());assert len(raws)==3605
 cheap=set(D['cheap_ids']);v=D['direct'];bank={};bs=[]
 for j,r in enumerate(raws):
  s,n,G=board(r)
  if j not in cheap:bs.append((j,(s,n,G)));continue
  key=tuple(sum(G,[]))
  if key not in bank:bank[key]=any(forbidden(sum(a*b for a,b in zip(f,qs)),sum(a*b*G[i][k]for i,a in enumerate(f)for k,b in enumerate(f)))for f in v)
  assert bank[key],j
 assert len(cheap)==2147 and len(bs)==1458
 print('POPULATION',len(raws),'direct',len(cheap),'remaining',len(bs),flush=True)
 with tempfile.TemporaryDirectory()as td:
  exe=os.path.join(td,'filter');subprocess.run(['c++','-std=c++17','-O3',str(here/'all4.cc'),'-o',exe],check=True);c=collections.Counter()
  with concurrent.futures.ThreadPoolExecutor(m)as pool:
   futures={pool.submit(replay,j,b,exe):j for j,b in bs}
   for i,o in enumerate(concurrent.futures.as_completed(futures),1):
    j=futures[o];r=o.result();c[r]+=1
    if i%200==0:print('checked',i,dict(c),flush=True)
  assert [c[k]for k in ('pair','triple','price','retained')]==D['counts']
 assert len(set(D['open']))==45 and not set(D['open'])&cheap
 assert len(D['prices'])==80
 print('PASS',c,'retained',D['open'],flush=True)
if __name__=='__main__':main()
