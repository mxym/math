"""Exact no-solver replay of the five-mark opposite-edge normal form and first-stage prices."""
from pathlib import Path
import argparse,base64,collections,gzip,hashlib,itertools,json,os,runpy,subprocess,tempfile
here=Path(__file__).resolve().parent
sh=runpy.run_path(str(here/'shape.py'))
def bits(w):
 while w:t=w&-w;yield t.bit_length()-1;w^=t
def mask(v):return sum(1<<i for i in v)
def opts(B,P,N):
 m,n=mask(P),mask(N);F=[mask(u)for u in itertools.combinations(P,2)if(B[u[0]]&B[u[1]]&n).bit_count()==1];G=[mask(u)for u in itertools.combinations(N,2)if(B[u[0]]&B[u[1]]&m).bit_count()==1]
 out={0,*((1<<i)|(1<<j)for i in P for j in N),*(x|y for x in F for y in G)};assert len(out)==129;return out
def moments(B):
 return [[14-b.bit_count()if i==j else 2-(b>>j&1)-(b&B[j]).bit_count()for j in range(len(B))]for i,b in enumerate(B)]
def allowed(B,W):
 G=moments(B);assert min(map(min,G))>=0;ban=[mask(j for j,x in enumerate(row)if not x)for row in G]
 return sorted(w for w in W if all(not(ban[i]&w)for i in bits(w))and all((b&w).bit_count()<=2-(w>>i&1)for i,b in enumerate(B)))
def domain(P,B):
 F,G=P[10:26],P[26:42];S=mask(F)&mask(G);p,q=P[:2]
 pairs={a|b for a in opts(B,F[:8],F[8:])for b in opts(B,G[:8],G[8:])if not ((a^b)&S)and not ((a|b)>>p&(a|b)>>q&1)}
 return allowed(B,pairs)
def verify(B,W,z):
 c,zz=z;w=dict(zz);G=moments(B);n=len(B);assert len(w)==len(zz)and 0<=min(w,default=0)<=max(w,default=0)<n*(n+1)//2
 idx=lambda i,j:i*(i+1)//2+j
 assert (99-n)*c+sum(w.get(idx(i,j),0)*G[i][j]for i in range(n)for j in range(i+1))<0
 for v in W:
  ids=list(bits(v));assert c+sum(w.get(idx(i,j),0)for h,i in enumerate(ids)for j in ids[:h+1])>0
def boards():
 L=sh['output']();assert len(L)==209
 raw=''.join(' '.join(map(str,v))+'\n'for v in L)
 with tempfile.TemporaryDirectory()as t:
  x=Path(t)/'certificate';subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(here/'scan.cpp'),'-o',str(x)],check=True)
  a=subprocess.run([str(x),'-1','0','1','all'],input=raw,text=True,capture_output=True,check=True)
 rows=[list(map(int,l.split()))for l in a.stdout.splitlines()]
 assert len(rows)==210 and len({r[0]for r in rows})==33 and all(len(r)==28 for r in rows)
 return L,rows
"""Check necessary root extension branches with integer caps and prices only."""
def check(B,W,tree,ct):
 from itertools import combinations_with_replacement
 n=len(B);G=moments(B);kind=tree[0]
 if kind=='root':check_root(B,W,tree,ct);return
 if kind=='strict':verify(B,W,tree[1]);ct['price']+=1;return
 support=[list(bits(w))for w in W]
 cap=[1 if len(v)>=3 else min((G[i][j]for i,j in combinations_with_replacement(v,2)),default=99-n)for v in support]
 sums=[[0]*n for _ in range(n)]
 for v,h in zip(support,cap):
  for i,j in combinations_with_replacement(v,2):sums[i][j]+=h
 if kind in('empty','cap_fail'):
  assert any(G[i][j]>sums[i][j]for i in range(n)for j in range(i,n));ct[kind]+=1;return
 def step(w,sub):
  C=[u|((w>>i&1)<<n)for i,u in enumerate(B)]+[w];V=allowed(C,[e for z in W for e in(z,z|(1<<n))]);check(C,V,sub,ct)
 if kind=='must':
  w=tree[1];assert w in W;v=list(bits(w))
  assert any(G[i][j]>0 and G[i][j]==sums[i][j]for i,j in combinations_with_replacement(v,2))
  ct['must']+=1;step(w,tree[2]);return
 assert kind=='branch';i,j=tree[1:3];vs=tree[3];assert G[i][j]>0
 assert sorted(z for z,a in vs)==sorted(w for w in W if w>>i&w>>j&1);ct['branch']+=1
 for w,a in vs:step(w,a)
def check_root(B,W,s,ct):
 root,rs=s[1:];h=here
 with tempfile.TemporaryDirectory()as t:
  ex=Path(t)/'sleeves';fx=Path(t)/'panel'
  for name,out in [('sleeves.cpp',ex),('rootpanel.cpp',fx)]:
   subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(h/name),'-o',str(out)],check=True)
  words=' '.join(map(str,[root,len(B),*B,len(W),*W]))+'\n'
  a=subprocess.run([str(ex),'emit'],input=words,text=True,capture_output=True,check=True).stdout.splitlines();assert a[-1]==f'E {root} {len(rs)}'and len(a)==len(rs)+1
  C=[]
  for l in a[:-1]:
   line=l.split();assert line[0]=='B';v=list(map(int,line[1:]));assert len(v)==len(B)+14-B[root].bit_count() and v[root].bit_count()==14;C.append(v)
  inp=''.join(' '.join(map(str,[root,len(v),*v,len(W),*W]))+'\n'for v in C)
  a=subprocess.run([str(fx)],input=inp,text=True,capture_output=True,check=True).stdout.splitlines();assert len(a)==len(C)
  for v,l,row in zip(C,a,rs):
   status,*ws=map(int,l.split());ct['actual_sleeves']+=1
   if status:assert row==[status]and status in(1,2,3)and not ws;continue
   assert row[0]in('strict','empty','tree')
   if row[0]=='tree':check(v,ws,row[1],ct);ct['root_subtrees']+=1;continue
   if row[0]=='strict':verify(v,ws,row[1]);ct['root_price']+=1
   else:check(v,ws,['empty',None],ct)

def main():
 L,R=boards();content=base64.b64decode(b''.join(f.read_bytes().strip()for f in sorted(here.glob('cert.b64.*'))));data=gzip.decompress(content);assert hashlib.sha256(data).hexdigest()==(here/'sha256.txt').read_text().strip();cert=json.loads(data);assert list(cert)==[str(k)for k in range(210)];ct=collections.Counter()
 for i,(k,*B)in enumerate(R):
  check(B,domain(L[k],B),cert[str(i)],ct)
  if i%50==49:print('closed',i+1,'of 210',flush=True)
 print('PASS: 210 of 210 physical 27-site fivefold blue boards under the opposite-edge hypotheses.',dict(ct))
if __name__=='__main__':main()
