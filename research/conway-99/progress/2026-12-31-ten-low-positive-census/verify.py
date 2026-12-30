import base64,collections,concurrent.futures,gzip,itertools,json,pathlib,subprocess,sys,tempfile
from parents import parents
from population import board
here=pathlib.Path(__file__).resolve().parent
bank=json.loads(gzip.decompress(base64.b64decode(''.join(p.read_text().strip()for p in sorted(here.glob('prices-*.b64'))))))
q=(1,1,1,1,2,2,2,2);w=(-1,)*4+(1,)*4
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def topologies():
 def cyc(s,n):return [(s+i,s+(i+1)%n)for i in range(n)]
 a=[[],cyc(0,4),cyc(0,8),cyc(0,3)+cyc(3,5),cyc(0,4)+cyc(4,4)]
 for ar in [(2,3,4,5,6,7,8,9),(2,3,4,6,5,7,8,9),(2,6,3,7,4,8,5,9)]:a.append([(int(i>=6),i)for i in range(2,10)]+list(zip(ar[::2],ar[1::2])))
 return a
def profiles(t):
 a=set()
 for E in topologies():
  for P in itertools.combinations(range(10),t):
   ep=sum(i in P and j in P for i,j in E);c=sum((i in P)!=(j in P)for i,j in E);e=len(E);k2=4*t-10+e//2-c
   if k2%2==0 and 0<=k2//2<=(0 if t==2 else 2):a.add((e,ep,c,k2//2))
 return sorted(a)
prof={t:profiles(t)for t in(2,3)}
def moments(t,F,N,G):
 W=[dot(f,w)for f in F];O=[z%2 for z in W];s=[sum(n*o*f[i]for n,o,f in zip(N,O,F))for i in range(8)];p=[sum(n*o*z*f[i]for n,o,z,f in zip(N,O,W,F))for i in range(8)]
 WW=[dot(row,w)for row in G];X=[v-7*p[i]-2*q[i]*(2*t-10)for i,v in enumerate(WW)];Y=[7*s[i]+20*q[i]-v for i,v in enumerate(WW)];assert all(v%2==0 for v in X+Y)
 return W,[v//2 for v in X],[v//2 for v in Y]
def forbid(q,n):
 q=abs(q);return n<11*q or q==0 and(0<n<14 or n in(16,24,26)) or q==1 and n<=21 or q==2 and(n<=24 or n in(28,30))
def direct(t,W,X,Y,G,ids):
 assert len(ids)==len(prof[t])
 for (e,ep,a,k),d in zip(prof[t],ids):
  assert 0<=d<6561*25;u,l=divmod(d,5);u,h=divmod(u,5);l-=2;h-=2;v=[]
  for i in range(8):u,r=divmod(u,3);v.append(r-1)
  assert u==0;nx=57+t+2*t*t-14*k;ny=117-6*t-7*e//2;z=2*83-28*t+7*(2*ep+a-e);assert z%2==0
  nn=sum(a*dot(b,v)for a,b in zip(v,G))+2*h*dot(v,X)+2*l*dot(v,Y)+h*h*nx+l*l*ny+h*l*z;qq=dot(v,q)+(7-t)*h+3*l
  assert forbid(qq,nn)
def price(t,F,N,G,E,y):
 W,X,Y=moments(t,F,N,G);L=len(N);O=[int(x%2!=0)for x in W];P=[int(x==1)for x in W];M=[int(x==-1)for x in W];I=[int(x==-2)for x in W];v=[(1,*f,o,p,i)for f,o,p,i in zip(F,O,P,I)];B=[]
 def add(x):i=len(B);B.append(int(x));return i
 ix=[[add(a)for a in [14*n,*[n*(-4*a-2*b)for a,b in zip(f,q)],0,0,0]]for n,f in zip(N,F)]
 cnt=[add(n)for n in N];R=add(20);xx=[add(a)for a in X];yy=[add(a)for a in Y];rn=[add(a)for a in [-11*(7-t),-33,57+t+2*t*t,2*(117-6*t),2*(83-14*t)]]
 dual=[0]*len(B)
 for j,z in y[1]:assert 0<=j<len(B)and not dual[j];dual[j]=z
 pay=0
 for i in range(L):
  for k in range(3):
   for h in range(min(t,2*k)+1):
    d=4+2*W[i]+h-k
    if not 0<=d<=sum(n*t0 for n,t0 in zip(N,I))or h>t-P[i]or 2*k-h>10-t-M[i]:continue
    if I[i]and(d>t-2 or d and(k,h)!=(1,2)):continue
    if 4<=i<8 and k:continue
    if i<4:
     ps=[j for j in range(L)if F[j][i]==-1 and O[j]]
     if 2*k!=sum(N[j]for j in ps)or h!=sum(N[j]*P[j]for j in ps):continue
    x=(W[i]-3*O[i]*W[i]+2*h-2*k)//2;s=(3*O[i]-2*k-W[i])//2
    val=dual[cnt[i]]-2*k*dual[ix[i][-3]]-h*dual[ix[i][-2]]-d*dual[ix[i][-1]]+dual[R]*(4*(k==2)+O[i]*k)
    val+=dot([dual[r]for r in rn],[x,s,x*x+7*I[i]*d,2*s*s+7*O[i]*k,2*x*s+7*O[i]*(k-h)])
    val+=dot(F[i],[dual[r]for r in xx])*x+dot(F[i],[dual[r]for r in yy])*s;pay+=max(0,val)*N[i]
 id=0
 for i in range(L):
  for j in range(i+1):
   m=int(E[id]);id+=1;cap=N[i]*N[j]if i!=j else N[i]*(N[i]-1)//2
   if not cap:continue
   if t==2 and I[i]and I[j]:m&=1
   if min(i,j)>=8 and any(F[i][4+k]<0 and F[j][4+k]<0 and (not any(F[i][:4])or not any(F[j][:4])or F[i][k]<0 or F[j][k]<0)for k in range(4)):m&=1
   assert m;u=dot([dual[r]for r in ix[i]],v[j])+dot([dual[r]for r in ix[j]],v[i]);pay+=cap*(u if m==2 else max(u,0)if m==3 else 0)
 assert dot(dual,B)-pay==y[0]>0
def replay(t,j,r,file):
 F,N,G=board(r);b=bank[str(t)];jj=str(j)
 if jj in b['direct']:
  W,X,Y=moments(t,F,N,G);direct(t,W,X,Y,G,b['direct'][jj]);return'direct'
 line=' '.join(map(str,[len(F),8,*(z for row in G for z in row),*(v for n,row in zip(N,F)for v in(n,*row))]))
 out=subprocess.run([file],input=line+'\n',text=True,capture_output=True,check=True).stdout.strip()
 if out in ('FIELD','PAIR'):return out
 assert out.isdigit()and len(out)==len(N)*(len(N)+1)//2
 if jj in b['pay']:price(t,F,N,G,out,b['pay'][jj]);return'price'
 assert j in b['open'];return'open'
def main():
 jobs=int(sys.argv[1])if len(sys.argv)>1 else 1;assert 1<=jobs<=16;sel=[int(s)for s in sys.argv[2:]]or[2,3]
 with tempfile.TemporaryDirectory()as tmp:
  exe=str(pathlib.Path(tmp)/'stars');subprocess.run(['c++','-std=c++17','-O2',str(here/'extstage.cc'),'-o',exe],check=True)
  with concurrent.futures.ThreadPoolExecutor(jobs)as ex:
   for t in sel:
    b=bank[str(t)];rs=list(parents(t));assert len(rs)==(10662 if t==2 else 6768);tot=collections.Counter();kept=[]
    for j,k in enumerate(ex.map(lambda jr:replay(t,*jr,exe),enumerate(rs))):
     tot[k]+=1
     if k=='open':kept.append(j)
     if j%1000==999:print('checked',t,j+1,dict(tot),flush=True)
    assert sorted(kept)==b['open'] and {k:n for k,n in tot.items()if k!='direct'}==b['counts'] and tot['direct']==len(b['direct']);print('PASS',t,dict(tot),kept,flush=True)
if __name__=='__main__':main()
