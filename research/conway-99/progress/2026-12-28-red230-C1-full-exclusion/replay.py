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
 F,G=P[8:24],P[24:40];S=mask(F)&mask(G);p,q=P[:2]
 pairs={a|b for a in opts(B,F[:8],F[8:])for b in opts(B,G[:8],G[8:])if not ((a^b)&S)and not ((a|b)>>p&(a|b)>>q&1)}
 return allowed(B,pairs)
def verify(B,W,z):
 c,zz=z;w=dict(zz);G=moments(B);n=len(B);assert len(w)==len(zz)and 0<=min(w,default=0)<=max(w,default=0)<n*(n+1)//2
 idx=lambda i,j:i*(i+1)//2+j
 assert (99-n)*c+sum(w.get(idx(i,j),0)*G[i][j]for i in range(n)for j in range(i+1))<0
 for v in W:
  ids=list(bits(v));assert c+sum(w.get(idx(i,j),0)for h,i in enumerate(ids)for j in ids[:h+1])>0
def boards():
 L=sh['output']();assert len(L)==228
 raw=''.join(' '.join(map(str,v))+'\n'for v in L)
 with tempfile.TemporaryDirectory()as t:
  x=Path(t)/'certificate';subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(here/'scan.cpp'),'-o',str(x)],check=True)
  a=subprocess.run([str(x),'-1','0','1','all'],input=raw,text=True,capture_output=True,check=True)
 rows=[list(map(int,l.split()))for l in a.stdout.splitlines()]
 assert len(rows)==4419 and len({r[0]for r in rows})==83 and all(len(r)==29 for r in rows)
 assert hashlib.sha256(''.join(' '.join(map(str,r))+'\n'for r in rows).encode()).hexdigest()=='fb6d43cf8bb47f89c67729069d49dfd8e579f09f70fd44cbc7000ebf33410034'
 return L,rows
"""Check necessary root extension branches with integer caps and prices only."""
def check(B,W,tree,ct):
 from itertools import combinations_with_replacement
 n=len(B);G=moments(B);kind=tree[0]
 if kind in ('root','adaptive'):check_root(B,W,tree,ct);return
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
 root=s[1];ex,fx,ad=BUILDS;is_ad=s[0]=='adaptive';rs=None if is_ad else s[2]
 words=' '.join(map(str,[root,len(B),*B,len(W),*W]))+'\n'
 a=subprocess.run([str(ex),'emit'],input=words,text=True,capture_output=True,check=True).stdout.splitlines();assert a[-1]==f'E {root} {len(a)-1}' and (is_ad or len(a)==len(rs)+1)
 C=[]
 for l in a[:-1]:
  line=l.split();assert line[0]=='B';v=list(map(int,line[1:]));assert len(v)==len(B)+14-B[root].bit_count() and v[root].bit_count()==14;C.append(v)
 inp=''.join(' '.join(map(str,[root,len(B),len(v),*v,len(W),*W]))+'\n'for v in C)
 if is_ad:
  out=subprocess.run([str(ad),'6','250'],input=inp,text=True,capture_output=True,check=True).stdout.splitlines()
  assert len(out)==len(C)
  for x in out:
   st,nodes=map(int,x.split());assert st in (1,2,3,4) and nodes>=0;ct['adaptive_nodes']+=nodes
  ct['adaptive_sleeves']+=len(C);return
 a=subprocess.run([str(fx)],input=inp,text=True,capture_output=True,check=True).stdout.splitlines();assert len(a)==len(C)
 for v,l,row in zip(C,a,rs):
  status,*ws=map(int,l.split());ct['actual_sleeves']+=1
  if status:assert row==[status]and status in(1,2,3)and not ws;continue
  if row[0]=='adleaf':
   rr=' '.join(map(str,[root,len(B),len(v),*v,len(W),*W]))+'\n'
   vv=list(map(int,subprocess.run([str(ad),'8','3000'],input=rr,text=True,capture_output=True,check=True).stdout.split()))
   assert vv==row[1:] and vv[0] in (1,2,3,4);ct['adaptive_leaf_nodes']+=vv[1];continue
  assert row[0]in('strict','empty','tree')
  if row[0]=='tree':check(v,ws,row[1],ct);ct['root_subtrees']+=1;continue
  if row[0]=='strict':verify(v,ws,row[1]);ct['root_price']+=1
  else:check(v,ws,['empty',None],ct)

def main():
 import lzma
 global BUILDS
 ap=argparse.ArgumentParser();ap.add_argument('--shard',default='0/1');ap.add_argument('--ids');ap.add_argument('--allow-partial',action='store_true');par=ap.parse_args()
 L,R=boards();content=base64.b64decode(b''.join(f.read_bytes().strip()for f in sorted(here.glob('cert.b64.*'))));data=lzma.decompress(content);assert hashlib.sha256(data).hexdigest()==(here/'sha256.txt').read_text().strip();cert=json.loads(data);assert len(cert)==4419 and (par.allow_partial or all(x is not None for x in cert));ct=collections.Counter()
 a,m=map(int,par.shard.split('/'));assert 0<=a<m;sub=[k for k,x in enumerate(cert)if k%m==a and x is not None]
 if par.ids:
  ss=set(map(int,par.ids.split(',')));sub=[i for i in sub if i in ss];assert len(ss)==len(sub)
 with tempfile.TemporaryDirectory()as t:
  BUILDS=(Path(t)/'sleeves',Path(t)/'rootpanel',Path(t)/'adaptive')
  if any(cert[i][0]in ('root','adaptive')for i in sub):
   for out in BUILDS:subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(here/(out.name+'.cpp')),'-o',str(out)],check=True)
  for j,i in enumerate(sub):
   k,*B=R[i];check(B,domain(L[k],B),cert[i],ct)
   if j%250==249:print('closed',j+1,'of',len(sub),flush=True)
 print('PASS:',len(sub),'of 4419 physical 28-station single-opposition red placements.',dict(ct),flush=True)
 if len(sub)==4419:print('No such pair is possible under the genuine-230 hypothesis.')
 else:print('Only a partial/shard check, not a full-family exclusion.')
if __name__=='__main__':main()
