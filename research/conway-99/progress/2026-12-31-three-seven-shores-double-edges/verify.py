# Run from any empty working directory: python3 -IB /path/to/verify.py
import sys,subprocess,tempfile,os,zlib,base64,json
from pathlib import Path
here=Path(__file__).resolve().parent;sys.path.insert(0,str(here))
from frames import load
from model import model
from blind import cc,peel
def main():
 from seven import generate
 assert generate()==180
 ans=json.loads(zlib.decompress(base64.b64decode((here/'prices.b64').read_bytes())))
 subprocess.run([sys.executable,'-IB',str(here/'orbits.py')],check=True)
 subprocess.run(['g++','-std=c++17','-O2',str(here/'tri.cpp'),'-o','tri'],check=True)
 with open('e3frames.txt','w') as f:
  q=subprocess.run(['./tri','0','330'],stdout=f,stderr=subprocess.PIPE,text=True,check=True)
 assert q.stderr.split()==['RANGE','0','330:','415800','19742','12530','254','254'];print(q.stderr.strip(),flush=True)
 fs=load();assert len(fs)==54 and set(ans)==set(map(str,set(range(54))-{42}))
 stats=[0,0,0,10**20]
 for i,f in enumerate(fs):
  if i==42:continue
  G,r,u=model(f,i==37,False,i==37);G=G.tocsc()
  gap,scale,entries=ans[str(i)]
  assert len(set(j for j,v in entries))==len(entries) and scale>0 and all(0<=j<len(r) and isinstance(v,int) for j,v in entries)
  y=dict(entries);bound=0
  for j in range(len(u)):
   val=sum(int(G.data[k])*y.get(int(G.indices[k]),0) for k in range(G.indptr[j],G.indptr[j+1]))
   bound+=max(0,val)*int(u[j])
  v=sum(y.get(j,0)*int(b) for j,b in enumerate(r))-bound
  assert gap==v and gap>0,(i,gap,v)
  stats=[stats[0]+1,stats[1]+len(u),stats[2]+len(entries),min(stats[3],gap)]
 print('INTEGER PRICES',stats,flush=True)
 f=fs[42];sh,m,b=f
 assert m[6]==6 and all(s[6]==6 for s in sh) and [x for x in b if x.bit_count()==1]==[64,64]
 c,fin=cc(f);assert (c['graphs'],c['orbit'],c['codeg'])==(30016,747,4)
 print('BLIND TRIANGLE',c,flush=True)
 got=[peel(i)[1] for i in range(4)];assert got==[[1441,1034,0],[1351,1020,0],[1380,1098,0],[1200,1062,0]]
 print('PASS: e(D)=3 is impossible for three actual seven-shore lifts.')
with tempfile.TemporaryDirectory() as d:
 os.chdir(d);main()
