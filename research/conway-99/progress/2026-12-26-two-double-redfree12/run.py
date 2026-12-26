from pathlib import Path
from tempfile import TemporaryDirectory
from itertools import permutations
import sys,subprocess,importlib.util,re
HERE=Path(__file__).resolve().parent;spec=importlib.util.spec_from_file_location('frame',HERE/'frame.py');frame=importlib.util.module_from_spec(spec);spec.loader.exec_module(frame)
specs={'001122':(48,4170211,565097,12453),'001212':(8,2285340,339918,42953),'010212':(6,1773264,272326,46114)}
assert {''.join(map(str,frame.rep(w)))for w in set(permutations((0,0,1,1,2,2)))}==set(specs)
b=Path(sys.argv[1]).resolve();tags=sys.argv[2:] or list(specs)
for k in tags:
 ph=tuple(map(int,k));L=frame.gram(ph);a,c,d,n=specs[k]
 with TemporaryDirectory()as tmp:
  src=Path(tmp)/'gram';src.write_text(' '.join(map(str,[524,763,53,*ph,*sum(L,[])]))+'\n')
  with src.open('rb') as st:
   j=subprocess.Popen([str(b/'charts'),'emit'],stdin=st,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
   r=subprocess.run([str(b/'scan'),str(src),'12','0'],stdin=j.stdout,stdout=subprocess.PIPE,check=True);j.stdout.close();err=j.stderr.read().decode().strip();assert j.wait()==0
  assert err==f'action {a} pairwise raw {c} full raw {d} actual-core candidates {n}'
  h=[];summary=None
  for line in r.stdout.decode().splitlines():
   z=line.split()
   if z[0]=='HARD':assert len(z)==38;h.append(' '.join(z[1:]))
   else:assert z[0]=='FINAL' and summary is None;summary=tuple(map(int,z[1:]))
  assert summary and summary[0]==n and summary[2]==len(h) and len({tuple(x.split()[:4]) for x in h})==len(h)
  t=subprocess.run([str(b/'deep'),str(src),'12','0','500000','0'],input=('\n'.join(h)+'\n').encode(),stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
  m=re.search(r'FINAL (\d+) fails (\d+) initialneg (\d+) maxwt (\d+) maxn (\d+) timeouts (\d+)',t.stderr.decode())
  assert m and int(m[1])==len(h) and int(m[2])==0
  print('PASS',k,'full',n,'hard',len(h),m[0],flush=True)
