from pathlib import Path
import base64,zlib,sys,hashlib,json,subprocess,tempfile,os,runpy
from collections import Counter
P=Path(__file__).resolve().parent
def main(W):
 source=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else P.parent/'2026-12-30-native-nineteen-span-fifteen'
 old=runpy.run_path(str(source/'verify.py'));check=old['check'];fmt=old['fmt'];num=old['num'];N=17
 A=[(int(g),t,p)for f in sorted(P.glob('record-*.txt'))for g,t,p in json.loads(zlib.decompress(base64.b64decode(f.read_bytes())))]
 G=[g for g,t,p in A];assert len(G)==len(set(G))==3016 and G==sorted(G)
 assert hashlib.sha256(''.join(str(a)+'\n'for a in G).encode()).hexdigest()=='293b95d728e226a4a201fdbd128af9bb08a3f474b7b8bfb0db5cd68ffa689d05'
 assert all(t in(0,1,2)and isinstance(p,list)and(t<2 or not p)for g,t,p in A)
 CXX=os.environ.get('CXX','c++')
 subprocess.run([CXX,'-O3','-std=c++17','-fsanitize=shift,signed-integer-overflow','-fno-sanitize-recover=all',str(P/'station.cpp'),'-o',str(W/'station')],check=True)
 stat=[];seen=Counter()
 for t in (0,1):
  aa=[(g,p)for g,v,p in A if v==t]
  for j in range(0,len(aa),12):
   jobs=aa[j:j+12];q=subprocess.run([W/'station',str(t)],input=''.join(fmt(g)for g,p in jobs).encode(),check=True,capture_output=True)
   kept=[num(y[5:])for y in q.stderr.splitlines()if y.startswith(b'PASS ')];words=q.stdout.splitlines()
   assert kept==[g for g,p in jobs if p]and len(kept)==len(words)
   pp=dict(jobs)
   for g,m in zip(kept,words):stat.append(check(g,m.decode(),pp[g],N))
   seen[t,0]+=len(jobs)-len(kept);seen[t,1]+=len(kept)
   if (j//12)%25==0:print('progress',t,j,len(aa),flush=True)
 assert dict(seen)=={(0, 1): 37, (1, 1): 2762, (1, 0): 134, (0, 0): 36}
 print('PASS physical classes',(dict(seen)),len(stat),sum(a for a,b,c in stat),min(b for a,b,c in stat),sum(c for a,b,c in stat),flush=True)
 print('partition',sum(seen.values()),'excluded,',sum(t==2 for g,t,p in A),'left of 3016. Excluded only at exact J=17, d=14, rank38.')
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as d:main(Path(d))

