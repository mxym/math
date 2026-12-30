from pathlib import Path
from itertools import combinations_with_replacement
from fractions import Fraction as F
from math import lcm
import hashlib,importlib.util,json,gzip,base64,os,subprocess,sys,tempfile
P=Path(__file__).resolve().parent
def module(n,f):
 s=importlib.util.spec_from_file_location(n,f);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def detbasis(H):
 n=len(H);I=[];R=[]
 for i,row in enumerate(H):
  a=list(map(F,row))
  for j,t in R:
   v=a[j];a=[x-v*y for x,y in zip(a,t)]
  if not any(a):continue
  j=next(t for t,v in enumerate(a)if v);v=a[j];R.append((j,[x/v for x in a]));I.append(i)
 return I
def admissible(H,n):
 I=detbasis(H);r=len(I);Q=[[F(H[i][k])for k in I]+[F(i==k)for k in I]for i in I]
 for i in range(r):
  z=Q[i][i];assert z>0;Q[i]=[v/z for v in Q[i]]
  for j in range(r):
   if i!=j:
    z=Q[j][i];Q[j]=[v-z*t for v,t in zip(Q[j],Q[i])]
 Q=[q[r:]for q in Q];D=lcm(*(v.denominator for q in Q for v in q));Q=[[int(v*D)for v in q]for q in Q]
 M=[[row[i]for i in I]for row in H];out=[]
 for s in range(1<<r):
  y=[4 if s>>i&1 else -5 for i in range(r)]
  v=[sum(x*t for x,t in zip(y,q))for q in Q];e=sum(t*x for x,t in zip(v,y));r2=r+int(e<22*D)
  if e>22*D or r2>12 or r2+14-n<12:continue
  z=[sum(x*t for x,t in zip(row,v))for row in M]
  if all(x in (-5*D,4*D) for x in z):out.append(sum(1<<j for j,t in enumerate(z)if t<0))
 assert len(out)==len(set(out))
 return out
def gnum(s):
 a,b=map(int,s.split());return a<<64|b
def run(FR,PH,NW,W):
 p=module('physprior',PH/'verify.py');v=module('phystwo',NW/'verify.py')
 w=json.loads(gzip.decompress(b''.join(base64.b64decode(x.read_text().strip(),validate=True)for x in sorted(P.glob('price-*.b64')))))
 cc=os.environ.get('CXX','c++');subprocess.run([cc,'-O3','-std=c++17','-I'+str(FR),P/'extension.cpp','-o',W/'extension'],check=True)
 subprocess.run([cc,'-O3','-std=c++17',PH/'station.cpp','-o',W/'station'],check=True)
 for n in (12,14):
  left=json.loads((W/f'left-{n}.json').read_text());assert len(left)==(1 if n==12 else 7)
  cs=set();size=[];st=[]
  for row,m in left:
   g=gnum(row);B,L,U=zip(*(map(int,s.split(':'))for s in m.split()))
   A=v.props(g,B,n);assert list(B)==A[1];angles=admissible(A[0],n);size.append(len(angles))
   if n==14:
    cs.update(g|x<<91 for x in angles);continue
   A[2][:]=U;root,zero=w['roots'];assert zero is None and len(root)==100
   for j,y in root:assert A[2][j]>0;st.append(v.check(A,j,y));A[2][j]=0
   B0=[b for b,t in zip(B,A[2])if t];assert len(B0)==52
   aw=dict(w['angles']);assert len(aw)==len(angles)==152 and set(aw)==set(angles);keep=[]
   for x in sorted(angles):
    H13=v.props(g|(x<<66),B0+[b|4096 for b in B0],13)
    if aw[x] is None:keep.append(x)
    elif aw[x]=='nonpsd':assert H13 is None
    else:st.append(v.check(H13,None,aw[x]))
   assert len(keep)==10
   for a,b,c in combinations_with_replacement(keep,3):
    for t in range(8):cs.add(g|(a<<66)|((b|((t&1)<<12))<<78)|((c|((t>>1)<<12))<<91))
  if n==12:assert size==[152] and len(cs)==1760
  else:assert size==[0,440,556,0,6,494,533] and len(cs)==2029
  inp=''.join(f'{g>>64} {g%(1<<64)}\n'for g in sorted(cs)).encode()
  z=subprocess.run([W/'extension'],input=inp,check=True,capture_output=True)
  u,vv,nv=(1425,90,78)if n==12 else(2029,401,333)
  assert z.stderr.decode().strip()==f'expand {len(cs)} rank12 {u} unique {vv}'
  # No rank hypothesis is added by canonicalization (all 15 labels have a single color).
  h=subprocess.run([W/'station','15'],input=z.stdout,capture_output=True,check=True)
  ids=[x[5:]for x in h.stderr.decode().splitlines()if x.startswith('PASS ')];marks=h.stdout.decode().splitlines()
  wt=w[str(n)];assert len(set(ids))==len(marks)==nv and set(ids)==set(wt)
  keep=[];s2=[]
  for s,m in zip(ids,marks):
   if wt[s] is None:keep.append([s,m])
   else:s2.append(p.check(s,m,wt[s],15))
  assert len(keep)==(8 if n==12 else 9)
  (W/f'deep-left-{n}.json').write_text(json.dumps(keep,separators=(',',':')))
  print('PASS',n,'extensions',size,'rank / isomorphism / stations',u,vv,nv,'priced',len(s2),'terms',sum(t for t,g in s2),'min',min(g for t,g in s2),'open',len(keep),'earlier strict witnesses',len(st),'terms',sum(t for t,g in st),flush=True)
if __name__=='__main__':
 Fd,Ph,Nw,W=map(lambda s:Path(s).resolve(),sys.argv[1:5]);run(Fd,Ph,Nw,W)
