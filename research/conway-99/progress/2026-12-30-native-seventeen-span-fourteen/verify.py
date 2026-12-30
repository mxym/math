from pathlib import Path
from tempfile import TemporaryDirectory
import os,sys,subprocess,hashlib,json,runpy
P=Path(__file__).resolve().parent
def enc(rows):return ''.join(v+'\n' for v in rows).encode()
def main(F,PH,W,T):
 a=W/'left-16.json';b=W/'14-to16.tsv'
 assert hashlib.sha256(a.read_bytes()).hexdigest()=='5cd40e03c83e07369acbb4ca945ffe1f42a8f985587f507defca822d0e901672'
 assert hashlib.sha256(b.read_bytes()).hexdigest()=='4bf4e87a0e75e748d3ac31c21ac4592d43ac7fab9eb5e186c0481a3dfd66a0e7'
 A={q for q,marks in json.loads(a.read_text())};B=set(b.read_text().splitlines());rows=sorted(A|B,key=lambda s:list(map(int,s.split())))
 assert (len(A),len(B),len(rows))==(15,1666,1680)
 cc=os.environ.get('CXX','c++')
 for name,src in [('angles',P/'angles.cpp'),('exchange',P/'exchange.cpp'),('station',PH/'station.cpp')]:
  subprocess.run([cc,'-O3','-std=c++17','-I'+str(F),src,'-o',T/name],check=True)
 db=T/'db.tsv';db.write_bytes(enc(rows));q=subprocess.run([T/'angles'],input=db.read_bytes(),capture_output=True,check=True)
 angles={}
 for s,line in zip(rows,q.stdout.decode().splitlines(),strict=True):
  hi,lo,*m=line.split();assert hi+' '+lo==s and len(m)==len(set(m));angles[s]=list(map(int,m))
 total=sum(map(len,angles.values()));print('All 1680 basis scans / labeled norm22 extensions:',total,flush=True)
 qr=enc([str(i)+' '+s+' '+str(len(angles[s]))+' '+' '.join(map(str,angles[s])) for i,s in enumerate(rows)])
 rt=subprocess.run([T/'exchange',db],input=qr,capture_output=True,check=True);surv={}
 for i,line in enumerate(rt.stdout.decode().splitlines()):
  j,n,*flags=map(int,line.split());assert i==j and n==len(flags)==len(angles[rows[i]]) and set(flags)<=set([0,1]);v=[m for m,f in zip(angles[rows[i]],flags)if f]
  if v:surv[rows[i]]=v
 assert i+1==1680 and len(surv)==6 and all(len(x)==1 for x in surv.values())
 prices=json.loads((P/'prices.json').read_text());assert set(surv)==set(prices)
 R=subprocess.run([T/'station','16'],input=enc(list(surv)),capture_output=True,check=True);L=R.stderr.decode().splitlines();assert L[-1]=='low-rank 0 interval 0 preserved 6'and [s[5:]for s in L[:-1]]==list(surv)
 checker=runpy.run_path(str(PH/'verify.py'))['check'];res=[checker(s,m,prices[s],16)for s,m in zip(surv,R.stdout.decode().splitlines(),strict=True)]
 assert sorted(a for a,k in res)==[77,93,98,101,107,109] and sum(a for a,k in res)==585
 print('PASS exchange-closed 17 extension hosts: 6; all six priced, terms',sum(a for a,k in res),'min gap',min(k for a,k in res),'; J>=17 forces d>=14.')
if __name__=='__main__':
 with TemporaryDirectory()as t:main(*[Path(f).resolve()for f in sys.argv[1:4]],Path(t))
