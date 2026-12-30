from pathlib import Path
from itertools import combinations
import hashlib,json,base64,gzip,subprocess,tempfile,os,sys
P=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def check(g,marked,w,n):
 a,b=map(int,g.split());G=a<<64|b
 def ed(i,j):return G>>(j*(j-1)//2+i)&1
 B,L,U=zip(*(list(map(int,r.split(':')))for r in marked.split()))
 # Rows +eq, -eq, triple uppers, triple-eight lowers, upper caps, negative lower caps.
 def mk(S):return sum(1<<i for i in S)
 X=[(0,99,1)]+[(1<<i,22,1)for i in range(n)]+[(mk((i,j)),1 if ed(i,j) else 8,1)for i,j in combinations(range(n),2)]
 rows=X+[(m,-v,-1)for m,v,k in X]
 tr=[(mk(T),any(ed(i,j) for i,j in combinations(T,2))) for T in combinations(range(n),3)]
 rows += [(m,1 if single else 4,1)for m,single in tr]+[(m,-3,-1)for m,single in tr if not single]
 nrows=len(rows);tot=0;V=[0]*len(B);seen=set()
 for i,p in w:
  assert type(i)==type(p)==int and p>0 and i not in seen and 0<=i<nrows+2*len(B);seen.add(i)
  if i<nrows:
   m,v,sg=rows[i];tot+=p*v
   for j,b in enumerate(B):
    if b&m==m:V[j]+=p*sg
  else:
   k=i-nrows
   if k<len(B):tot+=p*U[k];V[k]+=p
   else:k-=len(B);tot-=p*L[k];V[k]-=p
 assert min(V)>=0 and tot<0
 return len(w),-tot
def main(front,W,rebuild,planes):
 if rebuild:subprocess.run([sys.executable,'-IBu',front/'verify.py',planes,W],check=True)
 di=json.loads((front/'digests.json').read_text());allcores={12:set(),13:set(),14:set(),15:set(),16:set()}
 for sig,(_,dg,_)in di.items():
  b=(W/(sig+'.tsv')).read_bytes();assert sha(b)==dg
  z=int(sig[0]);n=16-z
  for row in b.decode().splitlines():
   a,c=map(int,row.split());G=a<<64|c
   g=sum((G>>((j+z)*(j+z-1)//2+i+z)&1)<<(j*(j-1)//2+i)for j in range(n)for i in range(j))
   allcores[n].add(g)
 subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',P/'station.cpp','-o',W/'station'],check=True)
 witness=json.loads(gzip.decompress(b''.join(base64.b64decode(f.read_text().strip(),validate=True)for f in sorted(P.glob('prices-*.b64')))))
 for n,size0,size1,unresolved in [(int(n),*t) for n,t in sorted(json.loads((P/"totals.json").read_text()).items())]:
  cores=allcores[n];assert len(cores)==size0
  sr=sorted(f'{g>>64} {g%(1<<64)}'for g in cores)
  sr=sorted(sr,key=lambda r:list(map(int,r.split())))
  inp=('\n'.join(sr)+'\n').encode();q=subprocess.run([W/'station',str(n)],input=inp,capture_output=True,check=True)
  head=[x[5:]for x in q.stderr.decode().splitlines()if x.startswith('PASS ')];marks=q.stdout.decode().splitlines()
  assert q.stderr.decode().splitlines()[-1]==f'low-rank 0 interval {size0-size1} preserved {size1}'and len(head)==len(marks)==size1
  wt=witness[str(n)];assert set(wt)==set(head)
  kept=[];stats=[]
  for g,m in zip(head,marks):
   if wt[g] is None:kept.append([g,m])
   else:stats.append(check(g,m,wt[g],n))
  assert len(kept)==unresolved
  (W/('left-'+str(n)+'.json')).write_text(json.dumps(kept,separators=(',',':')))
  print('PASS core size',n,'diagrams',size0,'after physical screen',size1,'integer exclusions',len(stats),'terms',sum(t for t,q in stats),'min gap',min((q for t,q in stats),default=None),'remaining',len(kept),flush=True)
 assert not allcores[13]
if __name__=='__main__':
 F=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else P.parent/'2026-12-30-native-sixteen-synchronized-front'
 A=Path(sys.argv[2]).resolve()if len(sys.argv)>2 else P.parent/'2026-12-30-native-short-word-planes'
 if len(sys.argv)>3:main(F,Path(sys.argv[3]).resolve(),False,A)
 else:
  with tempfile.TemporaryDirectory()as t:main(F,Path(t),True,A)
