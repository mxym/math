"""From-zero exact search over both-five marked kernels and all parity-12 graphs."""
from pathlib import Path
import hashlib,importlib.util,itertools,collections,sys,tempfile,subprocess,json
D=Path(__file__).resolve().parent
IDS=(3226,4425,4475,4765,4796,4825,4837)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def mod(k,p):
 s=importlib.util.spec_from_file_location(k,p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def move(m,o):return sum((m>>v&1)<<i for i,v in enumerate(o))
def marks(K):
 for a,c in itertools.permutations(range(10),2):
  if a//5!=c//5:continue
  r=K[a]&K[c];v=[u for u in range(10)if r>>u&1]
  if len(v)!=2:continue
  p=(1<<a)|(1<<c)
  for x,y in itertools.permutations(v):
   full=p|r
   if all(sorted(K[i]&full for i in range(j,j+5)if not(full>>i&1))==sorted((0,1<<(x if j//5==a//5 else a),1<<(y if j//5==a//5 else c)))for j in(0,5)):yield a,x,c,y
def main():
 pole,core,atlas=map(lambda k:Path(k).resolve(),sys.argv[1:4]);assert sha(pole/'verify.py')=='910512fa14b9f32776a981107f44d6f85bcc3c57a390629de31e84441cee154b' and sha(atlas/'atlas.py')=='4d3174b6f95da39309f73974148cef4419b2be99d643b0b5d28dc42431427293'
 assert sha(core/'mixed.py')=='6fb470584a2de687758bfde0904b0035b384cd92a8cb7004927bbc098ec75fb7'
 sys.path.insert(0,str(core));sys.path.insert(0,str(D))
 import kernels as k
 from support import prepare,charts
 up=mod('original',pole/'verify.py');at=mod('at',atlas/'atlas.py')
 with tempfile.TemporaryDirectory()as td:
  t=Path(td);rows=Path(sys.argv[4]).resolve()if len(sys.argv)>4 else t/'rows'
  if len(sys.argv)==4:subprocess.run([sys.executable,'-IB',str(pole/'verify.py'),str(rows)],check=True)
  assert sha(rows)=='4589ceb09d75a34dcd1a1bddad58ff93fb43be301d3d4187cb03603f745cca79';rr=dict(json.loads(s)for s in rows.read_text().splitlines())
  P={i:up.board(*pr)for i,pr in enumerate(up.gen(6))if i in IDS};assert set(P)==set(IDS) and all(rr[i].startswith('LIVE ')for i in IDS)
  Z={}
  for i,B in P.items():
   vv=collections.Counter()
   for s,n in B.items():
    l=s[0]+s[2];r=s[1]+s[3];u=l-r+s[4]+s[6]-s[5]-s[7];vv[tuple(s[:4]),l-u,r+u]+=n
   Z.setdefault(tuple(sorted(vv.items())),[]).append(i)
  T=sorted(Z,key=lambda p:min(Z[p]));assert list(map(Z.get,T))==[[3226],list(IDS[1:])]
  Kall=k.allK();assert len(Kall)==10
  cases=[];ref={}
  for sh,G in enumerate(Kall):
   e=sum(map(int.bit_count,G))//2
   if e not in (14,15):continue
   bank=[]
   for sp in k.specs(G):
    result=k.hist(G,sp)
    if result and k.sig(G,sp,result[0]):bank.append((sp,result[0]))
   cases.append((sh,G,list(marks(G)),bank));ref[sh]=G,bank
  with (t/'input').open('w')as w:
   print(len(T),file=w)
   for i,s in enumerate(T):
    print(i,len(s),file=w)
    for (r,x,y),n in s:print(*r,x,y,n,file=w)
   print(len(cases),file=w)
   for sh,G,ms,bank in cases:
    print(sh,*G,len(ms),len(bank),file=w)
    for m in ms:print(*m,file=w)
    for sp,p in bank:
     print(len(sp),*(x for z in sp for x in z),len(p),file=w)
     for (m,h,j),n in p.items():print(m,h,j,n,file=w)
  for src in ('marks','words'):subprocess.run(['g++','-O3','-std=c++17',str(D/(src+'.cc')),'-o',str(t/src)],check=True)
  with (t/'input').open()as a:r=subprocess.run([str(t/'marks')],stdin=a,capture_output=True,text=True,check=True)
  geo=[{},{}];per={}
  for line in r.stdout.splitlines():
   label,sh,g,bk,a,b,c,d,_,x,y=line.split();sh,g,bk,a,b,c,d=map(int,(sh,g,bk,a,b,c,d));G,bank=ref[sh];sp,p=bank[bk];o=[a,b,c,d];side=a//5
   for s in(side,1-side):
    z=sorted(set(range(s*5,s*5+5))-set(o),key=lambda v:move(G[v],o[:4]));o+=z
   o=tuple(o)
   if o not in per:per[o]=[move(m,o)for m in range(1024)]
   mv=per[o];kk=tuple(mv[G[u]]for u in o);pp=tuple(sorted((mv[m],j if side else h,h if side else j,n)for(m,h,j),n in p.items()));geo[g].setdefault((kk,pp),sh)
  for i,d in enumerate(geo):
   assert collections.Counter(d.values())=={7:8,9:150}
   print('group',i,'marked 5/5 kernels',len(d),'all with 15 edges',flush=True)
  a=list(at.enum());assert len(a)==392
  (t/'atlas').write_text(''.join(' '.join(map(str,(i,*x[:4],*x[-1])))+'\n'for i,x in enumerate(a)))
  lim=(79,30,124,124,16,28,63);nodes=(2256125,1113791,5152074,3541825,169439,809171,1294865)
  for i,sz,total in zip(IDS,lim,nodes):
   ctx=prepare(i,up,P[i],rr[i]);grp=geo[int(i!=3226)];num=0
   with (t/'odd').open('w')as w:
    for idx,((K,p),sh)in enumerate(grp.items()):
     for j,a in enumerate(charts(ctx,(sh,K,p))):print(idx,j,*a,file=w);num+=1
   assert num==sz,(i,num)
   with (t/'odd').open()as a:r=subprocess.run([str(t/'words'),str(t/'atlas')],stdin=a,capture_output=True,text=True,check=True)
   out=[list(map(int,ln.split()))for ln in r.stdout.splitlines()];assert len(out)==num and all(q[2:4]==[0,-1]for q in out);last=r.stderr.splitlines()[-1].split()
   assert last==['end',str(num),'0',str(total)],(i,last)
   print(i,num,'full labeled inputs',total,'DFS nodes ZERO',flush=True)
  print('END SEVEN EXCLUDED',sum(lim),sum(nodes),flush=True)
if __name__=='__main__':main()
