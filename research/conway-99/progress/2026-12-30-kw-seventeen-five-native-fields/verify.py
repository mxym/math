from pathlib import Path
from itertools import combinations
from fractions import Fraction as F
from math import lcm
import json,os,sys,subprocess,tempfile,runpy
P=Path(__file__).resolve().parent
g=2210617764355476688976758491773592559616
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def inv(a):
 n=len(a);h=[[F(x) for x in row]+[F(i==j)for j in range(n)]for i,row in enumerate(a)]
 for i in range(n):
  assert h[i][i]>0;p=h[i][i];h[i]=[q/p for q in h[i]]
  for k in range(n):
   if k!=i:
    a=h[k][i];h[k]=[q-a*t for q,t in zip(h[k],h[i])]
 return [v[n:]for v in h]
def main(basic,deep,signed):
 with tempfile.TemporaryDirectory()as cwd:
  cc=Path(cwd)/'station';subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O2',str(basic/'station.cpp'),'-o',cc],check=True)
  raw=subprocess.run([cc,'1'],input=f'{g>>128} {(g>>64)%(1<<64)} {g%(1<<64)}\n'.encode(),check=True,capture_output=True).stdout.split()
 B,L,U=map(list,zip(*(list(map(int,t.split(b':')))for t in raw)));assert len(B)==735
 fn=runpy.run_path(str(deep/'projection.py'))['props'];H,bb,u,Y,V,E,D=fn(g,B,17);assert B==bb
 # Find lexicographically first independent centered C basis, verifying their incidence representation at every marked row.
 J=[];inds=[]
 for i in range(17):
  if len(inds)<14 and all(s[len(inds)]==9*((b>>i)&1)-2 for b,s in zip(B,Y)):inds.append(i)
 assert len(inds)==14
 Hr=[[H[i][j]for j in inds]for i in inds];QQ=inv(Hr);assert [[int(t*D)for t in q]for q in QQ]==[[t*D for t in q]for q in QQ]
 loops=[]
 for i in range(14):
  Q0=inv([r[:i] for r in Hr[:i]])if i else [];c=[dot(a,Hr[i][:i])for a in Q0];t=Hr[i][i]-dot(c,Hr[i][:i]);assert t>0
  den=lcm(1,*(s.denominator for s in c));K=F(1,t*den**2);loops.append((den,[int(v*den)for v in c],K))
 scale=lcm(*(k.denominator for _,_,k in loops));cands=[((),0)]
 for den,ct,K in loops:
  new=[]
  for s,e in cands:
   v=dot(ct,s)
   for h in (-7,2,11):
    w=e+int(K*scale)*(den*h-v)**2
    if w<=28*scale:new.append((s+(h,),w))
  cands=new
 cands=[s for s,e in cands if e==28*scale];assert len(cands)==156
 sigs={}
 for s in cands:
  a=[dot(s,r)for r in QQ];fp=tuple(dot(a,[row[j]for j in inds])for row in H)
  if any(z not in(-7,2,11) for z in fp):continue
  fp=tuple(map(int,fp));assert fp not in sigs
  vals=[D+dot(s,v)for v in V];sigs[fp]=vals
 assert len(sigs)==144
 tests=[0]+[1<<j for j in range(17)]+[1<<j|1<<i for i,j in combinations(range(17),2)]
 def small(m):
  a=[k for k in range(17)if m>>k&1];return any(H[i][j]<0 for i,j in combinations(a,2))
 basehs=[99]+[22]*17+[1 if small(m)else 8 for m in tests[18:]]
 assert len(tests)==len(basehs)==154
 extra=[]
 for st in combinations(range(17),3):
  m=sum(1<<k for k in st);a=small(m);extra.append((0,m,1,1 if a else 4))
  if not a:extra.append((0,m,-1,-3))
 def chk(fp,style,price,claim,literal):
  ys=sigs[fp];F0=3 if literal else 2;entries={-3 if literal else -1,0,1};IX=[j for j,z in enumerate(ys)if z%(9*D)==0 and z//(9*D)in entries];assert all(L[j]==0 or j in IX for j in range(len(B)));x=[ys[i]//(9*D)for i in IX]
  rr=[(0,m,1,h)for m,h in zip(tests,basehs)]+[(1,0,1,14 if literal else 17),(F0,0,1,1 if literal else 6)]+[(4,1<<i,1,(7*z+22)//9)for i,z in enumerate(fp)]
  rr+= [(t,m,-1,-h)for t,m,sg,h in rr];assert style in(0,1)
  if style:rr+=extra
  h=0;c=[0]*len(IX)
  for k,v in price:
   assert type(k)==type(v)==int and 0<=k<len(rr)and v>0;t,m,sg,b=rr[k];h+=v*b
   for j,(s,e)in enumerate(zip(IX,x)):
    z= int(B[s]&m==m)if not t else int(e==1)if t==1 else int(e==-1)if t==2 else int(e==-3)if t==3 else e*int(B[s]&m==m)
    c[j]+=sg*v*z
  gap=sum(z*(L[k]if z>=0 else U[k])for k,z in zip(IX,c))-h;assert gap==claim and gap>0
  return len(price),len(c),gap
 true={};file=lambda name:json.loads((P/name).read_bytes());mat=[[22 if j==i else 1 if H[i][j]<0 else 8 for j in range(17)]+[22]for i in range(17)]+[[22]*17+[99]]
 for fp,c in file('fields.json'):
  assert len(c)==18 and all(type(k)==int for k in c);z=[dot(a,c)for a in mat];assert dot(z,c)==23 and z[-1]==11 and all((9*i-22)//7==x and(9*i-22)%7==0 for i,x in zip(z,fp));f=tuple(fp);assert f in sigs and f not in true;true[f]=c
 G=[[dot([dot(a,x)for a in mat],y)for y in true.values()] for x in true.values()];assert sorted(sum(t==9 for t in r)for r in G)==[2,2,2,2,4]
 assert all(G[i][j]==(23 if i==j else 9 if G[i][j]==9 else 2)for i in range(5)for j in range(5))
 S=[]
 for lit,name in [(False,'unit.json'),(True,'nonunit.json')]:
  done=set()
  for row0 in file(name):
   fp=tuple(row0[0]);assert fp not in done;done.add(fp);S.append(chk(fp,*row0[1:],lit))
  if not lit:assert done==set(sigs)-set(true)
  else:
   last=set(true)-done;assert done.issubset(true)and len(last)==1
   f=last.pop();assert all(x in(-7,2)for x in f);m=sum(1<<i for i,x in enumerate(f)if x==-7);assert m==8160
 i=B.index(8160);G=H,B,L,U,Y,V,E,D,[[9*((b>>j)&1)-2 for j in range(17)]for b in B]
 use=runpy.run_path(str(signed/'price.py'))['check'](G,i,file('station.json'),list(range(len(B))),[3]*len(B))
 print('PASS marked stations, basis profiles, full fingerprints, distinct native fields:',len(B),len(cands),len(sigs),len(true));print('occupancy prices/terms/columns/min gap, final literal station:',len(S),sum(t[0]for t in S),sum(t[1]for t in S),min(t[2]for t in S),use)
if __name__=='__main__':
 dirs=[Path(s).resolve()for s in sys.argv[1:]]or[P.parent/('2026-12-30-'+s) for s in ('native-seventeen-full-stations','native-eighteen-span-fifteen','kw-seventeen-signed-root')];main(*dirs)
