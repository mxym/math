from pathlib import Path
from itertools import combinations
import runpy,sys,tempfile,json,gzip,base64,subprocess,os,hashlib
P=Path(__file__).resolve().parent
def read(key):return json.loads(gzip.decompress(b''.join(base64.b64decode(f.read_text().strip(),validate=True)for f in sorted(P.glob(key+'-*.b64')))))
def maps(H,B,L,U,perms):
 n=len(H);ix={b:i for i,b in enumerate(B)};out=[]
 for p in perms:
  assert sorted(p)==list(range(n))and all(H[i][j]==H[p[i]][p[j]]for i in range(n)for j in range(n))
  u=[ix[sum(1<<p[i]for i in range(n)if b>>i&1)]for b in B]
  assert all(L[i]==L[j]and U[i]==U[j]for i,j in enumerate(u));out.append(u)
 return out
def tail(n,g,m):
 OR=runpy.run_path(str(P/'orbit.py'));PP=runpy.run_path(str(P/'projection.py'))['props'];FF=runpy.run_path(str(P/'flow.py'));st=read(f'tail-{g}');G=OR['loadgraph'](g,m,n,PP);H,B,L,U,*_=G;op,p=st[:2];V=maps(H,B,L,U,p);mc=FF['group'](len(B),V)
 if op=='all':v=[OR['check'](G,None,st[2],mc)];print('PASS unrooted orbit chart',len(B),v,flush=True);return
 if op=='cover':mask=st[2];I=[j for j in range(n)if mask>>j&1];assert len(I)==2 and H[I[0]][I[1]]==-5;tests=st[3]
 elif op in ('flow','delete'):tests=st[2]
 else:raise AssertionError(op)
 v=[];ban=set()
 for k,price in tests:
  assert k in range(len(B))and mc[k]not in ban;ban.add(mc[k]);cl=FF['group'](len(B),[u for u in V if u[k]==k]);v.append(OR['check'](G,k,price,cl))
 if op=='cover':assert {mc[j] for j,b in enumerate(B) if b&mask==mask}<=ban
 else:
  ixs=[i for i in range(len(B))if mc[i]not in ban];M=' '.join(m.split()[i]for i in ixs);G2=OR['loadgraph'](g,M,n,PP);H,BB,L,U,*_=G2;U1=maps(H,BB,L,U,p)
  if op=='flow':v+=FF['check'](G2,U1,st[3])
  else:
   assert op=='delete'
   if st[3][0]=='simple':v.append(SRC['check'](g,M,st[3][1],n))
   else:
    assert st[3][0]=='all';v.append(OR['check'](G2,None,st[3][1],FF['group'](len(BB),U1)))
 print('PASS terminal',g,'type',op,'certificates/terms/min gap',len(v),sum(t[0]for t in v),min(t[1] for t in v),flush=True)
def main(W,prior):
 global SRC
 SRC=runpy.run_path(str(prior/'verify.py'));sizes=json.loads((P/'sizes.json').read_text());base=read('base');assert len(sizes)==22;Z=set();countterms=0;columns=0;initial=0;strict=0;terms=[]
 for nm in ('extend18','front17','front18','station'):
  subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-fsanitize=signed-integer-overflow,shift','-fno-sanitize-recover=all',prior/(nm+'.cpp'),'-o',W/nm],check=True)
 ff=runpy.run_path(str(prior/'profiles.py'))['forms'];p3=[p for p,ww in ff(17)if 9 not in ww and not any(x in {(1,5,5),(1,5,7),(3,3,5)}for x in SRC['planes'](p))];assert len(p3)==66;q=W/'p3';q.write_text(''.join(''.join(map(str,p))+'\n'for p in p3));a=subprocess.run([W/'extend18',q],capture_output=True,check=True);F={r[0]:r[1:]for l in a.stdout.decode().splitlines()for r in [l.split()]};assert len(F)==185;F={s:k for s,k in F.items()if SRC['dis'](s)};assert len(F)==98
 assert all('x'+s in sizes or any('q'+k in sizes for k in ks)for s,ks in F.items());print('PASS 98 four-dimensional profiles covered by',len(sizes),'shortened/direct families',flush=True)
 assert SRC['sha']((prior/'rulings.tsv').read_bytes())=='72c0e1bd4e35aa3b75ef0243cea7790e6b19e7221d38981a88a9173f06ec5fb0'
 for tag,ct in sizes.items():
  s=tag[1:];n=17 if tag[0]=='q'else 18;z=int(s[0])if n==17 else ord(s[0])-97;d=n-z
  r=subprocess.run([W/f'front{n}',s,prior/'rulings.tsv'],capture_output=True,check=True);R=list(map(SRC['num'],r.stdout.splitlines()));assert ct==len(set(R))==len(R)and r.stderr.splitlines()[-1].startswith((b'DONE',b'impossible'));initial+=ct
  G=[sum(SRC['bit'](g,i+z,j+z)<<(j*(j-1)//2+i)for j in range(d)for i in range(j))for g in R]
  if G:
   a=subprocess.run([W/'station',str(d),str(n)],input=''.join(map(SRC['fmt'],G)).encode(),capture_output=True,check=True);H=[SRC['num'](l[5:])for l in a.stderr.splitlines()if l.startswith(b'PASS ')];M=a.stdout.decode().splitlines();assert len(H)==len(M) and set(H)<=set(G);S0=0
   for g,m in zip(H,M):
    name=f'{n}/{d}/{g}';w=base.get(name)
    if w:
     t,gap,v=SRC['check'](g,m,w,d);Z.add(name);countterms+=t;columns+=v;strict+=1;S0+=1
    else:tail(d,g,m);terms.append(g)
   print('PASS chart',tag,ct,len(H),S0,flush=True)
  else:print('PASS chart',tag,0,flush=True)
 assert Z==set(base)and len(set(terms))==4;print('PASS entire eighteen family; all charts, simple certificates/terms/columns, terminal count',initial,strict,countterms,columns,len(terms),flush=True)
if __name__=='__main__':
 prior=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else P.parent/'2026-12-30-native-nineteen-span-fifteen'
 with tempfile.TemporaryDirectory()as w:main(Path(w),prior)

