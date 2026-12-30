"""Exact standard-library replay on a fixed native-intersection graph. No numerical optimization."""
from pathlib import Path
from itertools import combinations
from fractions import Fraction
import json,sys,tempfile,subprocess,os,runpy
P=Path(__file__).resolve().parent;g=2210617764355476688976758491773592559616
def getrecords(stem):
 files=sorted(P.glob(stem+'-*.json'));assert files;return [t for p in files for t in json.loads(p.read_bytes())]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def compilefile(src,cc):subprocess.run([os.environ.get('CXX','c++'),'-O2','-std=c++17',str(src),'-o',str(cc)],check=True)
def build(basic,deep,signed,five):
 with tempfile.TemporaryDirectory() as tt:
  wd=Path(tt);compilefile(basic/'station.cpp',wd/'station');compilefile(signed/'paired.cpp',wd/'paired')
  marks=subprocess.run([wd/'station','1'],input=f'{g>>128} {(g>>64)%(1<<64)} {g%(1<<64)}\n'.encode(),capture_output=True,check=True).stdout.decode().strip();assert len(marks.split())==735
  prop=runpy.run_path(str(deep/'projection.py'))['props'];short=runpy.run_path(str(signed/'short.py'))['short'];fields=json.loads((P/'translations.json').read_bytes())
  keep,H,B,Y,V,Er,D,L,U=short(g,marks,fields,prop);assert len(keep)==534
  src=[[len(keep),14,D],*[[B[k],L[k],U[k],Er[k],*Y[k],*V[k]]for k in keep]]
  res=subprocess.run([wd/'paired'],input=('\n'.join(' '.join(map(str,s))for s in src)+'\n').encode(),capture_output=True,check=True).stdout.decode().splitlines()
 b0=[];ed=[]
 for row in res:
  b,e=row.split();b0.append(int(b));ed.append([int(c)for c in e]);assert len(e)==len(res) and set(e)<=set('0123')
 assert len(ed)==534 and len(set(b0))==len(b0);by={b:j for j,b in enumerate(B)};F=[]
 for fp,q in json.loads((five/'fields.json').read_bytes()):F.append([q[-1]+sum(q[j]for j in range(17)if b>>j&1) for b in b0])
 assert len(F)==5
 keep=[j for j in range(len(b0))if all(abs(f[j])<=1 for f in F)];idx=[by[b0[j]]for j in keep];assert len(idx)==529
 get=lambda aa:[aa[j]for j in idx]
 ed=[[ed[i][j]for j in keep]for i in keep];F=[[f[j]for j in keep]for f in F]
 for f in F:
  ns=[j for j,a in enumerate(f)if a==-1]
  for i in ns:
   for j in ns:ed[i][j]&=1
 return get(B),get(L),get(U),H,get(Y),get(V),get(Er),D,F,ed

def run(basic,deep,signed,five):
 B,L,U,H,Y,V,Er,D,F,E=build(basic,deep,signed,five);n=len(B);assert not any(L)
 R=[];h=[];seen=set();pos=None
 def row(a,q):
  key=tuple(int(t)for t in a),q
  if key not in seen:R.append(key[0]);h.append(q);seen.add(key)
 def eq(a,q):row(a,q);row([-t for t in a],-q)
 def hval(mask,r):
  S=[j for j in range(17)if mask>>j&1];assert len(S)==r
  return any(H[i][j]<0 for i,j in combinations(S,2))
 for r in range(4):
  for S in combinations(range(17),r):
   m=sum(1<<j for j in S);a=[int(b&m==m) for b in B];neg=hval(m,r)
   if r<3:eq(a,99 if r==0 else 22 if r==1 else 1 if neg else 8)
   else:
    row(a,1 if neg else 4)
    if not neg:row([-t for t in a],-3)
 for f in F:eq([int(a==-1)for a in f],6);eq([int(a==1)for a in f],17)
 pp=getrecords('bounds');ng=0;mg=10**99
 for k,s,t,(scale,pr,claim) in pp:
  assert 0<=k<n and s in(-1,1)and type(scale)is int and scale>0 and type(t)is int
  c=[0]*n;c[k]=s*scale;cost=0
  for j,p in pr:
   assert 0<=j<len(R)and type(p)is int and p>0;cost+=p*h[j];c=[x+p*z for x,z in zip(c,R[j])]
  gap=sum(x*(lo if x>=0 else hi)for x,lo,hi in zip(c,L,U))-cost-(t-1)*scale;assert gap==claim and gap>0
  if s==1:assert L[k]<t<=U[k];L[k]=t
  else:assert L[k]<=-t<U[k];U[k]=-t
  ng+=len(pr);mg=min(mg,gap)
 assert len(pp)==340 and sum(u>0 for u in U)==220 and sum(l>0 for l in L)==19
 print('PASS 735 -> 534 -> 529; integral global bounds -> 220:',len(pp),ng,mg,flush=True)
 fp=[[9*((b>>j)&1)-2 for j in range(17)]for b in B];Z=getrecords('root');nr=0;mr=10**99;nc=0;ns=0;found=False
 for cnt,(k,(claim,pr))in enumerate(Z):
  assert 0<=k<n and U[k]>0 and not found
  T=[];f=28*D-Er[k];p=B[k];assert f>=0
  for i,b in enumerate(B):
   if not U[i]:continue
   for a in range(2):
    if not (E[k][i]>>a&1):continue
    w=(1-9*a)*D-dot(Y[i],V[k]);mx=U[i]-int(k==i)
    if f:
     q=Er[i]*f+w*w
     if q>28*D*f:continue
     if q>D*f:mx=min(mx,27*D*f//(q-D*f))
    elif w:continue
    if mx>0:T.append((i,a,mx))
  col=[0]*len(T);rhs=0
  for tag,wt in pr:
   assert type(wt)is int and wt>0;ty=tag[0]
   if ty in ('s','a'):
    m,sg=tag[1:];assert sg in(-1,1)and 0<=m<1<<17;r=m.bit_count();neg=hval(m,r);hk=int(p&m==m);assert r<=(3 if ty=='s'else 1)
    if ty=='a':q=sg*(14 if r==0 else 4*(1-hk))
    elif r<3:q=sg*((99 if r==0 else 22 if r==1 else 1 if neg else 8)-hk)
    elif sg==1:q=(1 if neg else 4)-hk
    else:assert not neg;q=hk-3
    v=[sg*int(B[i]&m==m)*(a if ty=='a'else 1)for i,a,u in T]
   elif ty=='fc':
    j,z,sg=tag[1:];assert 0<=j<5 and z in(-1,1)and sg in(-1,1);q=sg*((17 if z==1 else 6)-int(F[j][k]==z));v=[sg*int(F[j][i]==z)for i,a,u in T]
   elif ty=='fn':
    j,sg=tag[1:];assert 0<=j<5 and sg in(-1,1);q=sg*(2-4*F[j][k]);v=[sg*a*F[j][i]for i,a,u in T]
   elif ty=='pos':
    j=tag[1];assert 0<=j<5 and F[j][k]==1;q=1;v=[a*int(F[j][i]==1)for i,a,u in T]
   elif ty=='mu':
    j,sg=tag[1:];assert 0<=j<n and sg in(-1,1);q=U[j]-int(k==j)if sg==1 else int(k==j)-L[j];v=[sg*int(i==j)for i,a,u in T]
   else:
    assert ty=='cov';j,z=tag[1:];assert 0<=j<17 and len(z)==18 and all(type(a)is int for a in z)
    H0=[h+[r]for h,r in zip(H,fp[k])]+[fp[k]+[28]];q=27*dot(z,[dot(h,z)for h in H0])+dot(H0[j],z)**2
    if B[k]>>j&1:q-=dot(H0[-1],z)**2
    v=[int(B[i]>>j&1)*(dot(fp[i],z[:-1])+(1-9*a)*z[-1])**2 for i,a,u in T]
   rhs+=wt*q;col=[a+wt*b for a,b in zip(col,v)]
  gap=sum(min(0,a)*u for a,(i,e,u)in zip(col,T))-rhs;assert gap==claim and gap>0,(cnt,B[k],gap,claim)
  nr+=len(pr);mr=min(mr,gap);nc+=len(T);ns+=sum(tag[0]=='cov'for tag,wt in pr)
  if L[k]:assert cnt==len(Z)-1;found=True;print('contradiction at required mark',B[k],L[k],flush=True)
  else:U[k]=0
  if cnt==122:
   cap=sum(u for u,x in zip(U,F[0])if x==-1);assert cap==5;print('independent contradiction after 123 rooted prices: first negative shore capacity 5 < 6',flush=True)
 assert found
 print('PASS complete last kw J=17 diagram; root prices/terms/columns/min deficit/covariance terms:',len(Z),nr,nc,mr,ns)
if __name__=='__main__':
 dirs=[Path(s).resolve()for s in sys.argv[1:]]if len(sys.argv)>1 else [P.parent/('2026-12-30-'+s)for s in ('native-seventeen-full-stations','native-eighteen-span-fifteen','kw-seventeen-signed-root','kw-seventeen-five-native-fields')]
 assert len(dirs)==4;run(*dirs)

