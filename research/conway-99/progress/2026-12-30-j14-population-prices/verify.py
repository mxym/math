hashmark='7d9211642c4f486736fd3144604761c01faaa567922525a67d6f24821d6132ea'
markhash='f5bce5f68fddf044b5310b5854cd22a875ce315f57269197b22e0aa6427c91b2'
pricehash='ae3491f50bea0a599890f2ea09d15590fb849ba4443375aa3390e10ed415f4e3'

from pathlib import Path
from itertools import combinations
import base64,gzip,json,hashlib,tempfile,os,subprocess,sys,shutil
P=Path(__file__).resolve().parent
def sha(data):return hashlib.sha256(data).hexdigest()
def check(g,marked,w):
 a,b=map(int,g.split());G=a<<64|b
 def ed(i,j):return G>>(j*(j-1)//2+i)&1
 B,L,U=zip(*(list(map(int,r.split(':')))for r in marked.split()))
 # Rows +eq, -eq, triple uppers, triple-eight lowers, upper caps, negative lower caps.
 def mk(S):return sum(1<<i for i in S)
 X=[(0,99,1)]+[(1<<i,22,1)for i in range(14)]+[(mk((i,j)),1 if ed(i,j) else 8,1)for i,j in combinations(range(14),2)]
 rows=X+[(m,-v,-1)for m,v,k in X]
 tr=[(mk(T),any(ed(i,j) for i,j in combinations(T,2))) for T in combinations(range(14),3)]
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
def go(F,W,rebuild):
 if rebuild:subprocess.run([sys.executable,'-IBu',str(F/'verify.py'),str(W)],check=True)
 S=(W/'survivors.tsv').read_bytes();assert sha(S)=='70a9183348b852407c924638c5167f9658fa913545c953bac20db22a608bf923'
 # Reuse the already published exact binary-front site routine. Only change its output to emit every mark and certified bound.
 orig=(F/'marks14.cpp').read_text();assert sha(orig.encode())==hashmark
 src=orig.replace('return 2;}','for(auto z:Zs)if(z.u)printf("%d:%d:%d ",z.b,z.l,z.u);printf("\\n");return 2;}').replace('if(r==2)printf("%llu %llu\\n",a,b);','assert(r==2);')
 assert src!=orig
 (W/'dump14.cpp').write_text(src)
 subprocess.run([os.environ.get('CXX','c++'),'-std=c++17','-O3','-I',str(F),str(W/'dump14.cpp'),'-o',str(W/'dump14')],check=True)
 M=subprocess.run([W/'dump14'],input=S,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True);assert M.stderr.strip()==b'low-rank 0 interval 0 preserved 4807'
 assert sha(M.stdout)==markhash
 (W/'surv-marks.txt').write_bytes(M.stdout)
 R=S.decode().splitlines();marks=M.stdout.decode().splitlines()
 B=b''.join(base64.b64decode(f.read_text().strip(),validate=True)for f in sorted(P.glob('prices-*.b64')));data=gzip.decompress(B);assert sha(data)==pricehash
 witness=json.loads(data);assert len(witness)==len(R)==len(marks)==4807
 z=[];left=[]
 for i,w in enumerate(witness):
  if w is None:left.append(i)
  else:z.append(check(R[i],marks[i],w))
 assert left==[202,1870,1871,2050,2077,2157,2245,2729,4002,4104] and sum(n for n,g in z)==59736
 print('PASS exact original 4797 prices, 59736 nonzero terms; minimum gap',min(g for n,g in z),'; preserved',left,flush=True)
if __name__=='__main__':
 args=sys.argv[1:];F=Path(args[0]).resolve() if args else P.parent/'2026-12-30-j14-binary-front'
 assert F.exists();args=args[1:]
 if args:W=Path(args[0]).resolve();assert W.exists();go(F,W,False)
 else:
  with tempfile.TemporaryDirectory()as temp:go(F,Path(temp),True)

