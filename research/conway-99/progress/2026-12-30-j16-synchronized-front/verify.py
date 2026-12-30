from pathlib import Path
import hashlib,json,os,runpy,subprocess,sys,tempfile
P=Path(__file__).resolve().parent
def proof(out,prior):
 forms=list(runpy.run_path(str(P/'profiles.py'))['forms'](16))
 # forms has the short 6/7 and 6/6 overlap filters, and we drop all 9 words.
 pfs={''.join(map(str,p)) for p,ww in forms if 9 not in ww}
 assert len(pfs)==72 and '01162222'in pfs
 wt=json.loads((prior/'prices.json').read_text())
 tab=set((s,*map(int,g.split()))for s,d in wt.items()for g,w in d.items()if w is None)
 def pos(i,j):return min(i,j)+max(i,j)*(max(i,j)-1)//2
 g0=sum(1<<pos(i,j)for j in range(12)for i in range(j)if i//3==j//3)
 for masks in ([0,9,18,0,9,18],[9,18,36,9,18,36]):
  g=g0+sum(1<<pos(i,j+6)for i,m in enumerate(masks)for j in range(6)if m>>j&1);tab.add(('066',g>>64,g%(1<<64)))
 assert {(s,int(a),int(b))for s,a,b in (l.split()for l in(P/'rulings.tsv').read_text().splitlines())}==tab and len(tab)==22
 cc=os.environ.get('CXX','c++');out.mkdir(exist_ok=True,parents=True);subprocess.run([cc,'-std=c++17','-O3',P/'front.cpp','-o',out/'front'],check=True)
 dig=json.loads((P/'digests.json').read_text());assert set(dig)==pfs-{'01162222'};cores={n:set()for n in range(12,17)};nonempty=0
 for p in sorted(dig):
  q=subprocess.run([out/'front',p,P/'rulings.tsv'],check=True,capture_output=True);rows=q.stdout.splitlines();assert len(set(rows))==len(rows)
  assert [len(rows),hashlib.sha256(q.stdout).hexdigest(),q.stderr.decode().splitlines()[-1]]==dig[p]
  n=16-int(p[0]);cores[n].update(rows);nonempty+=bool(rows);(out/(p+'.tsv')).write_bytes(q.stdout)
  print('profile',p,len(rows),flush=True)
 tot=[len(cores[n])for n in range(12,17)];print('PASS 71 synchronized profile traces; nonempty',nonempty,'merged cores by size 12..16',tot)
 assert nonempty==23 and tot==[1,0,5,1,727]
if __name__=='__main__':
 src=Path(sys.argv[1])if len(sys.argv)>1 else P.parent/'2026-12-30-native-short-word-planes'
 if len(sys.argv)>2:proof(Path(sys.argv[2]).resolve(),src.resolve())
 else:
  with tempfile.TemporaryDirectory()as d:proof(Path(d),src.resolve())

