"""Rank-40 twenty-axis exclusion: finite stars, marked incidence, joint Schur. No solver."""
from pathlib import Path
import hashlib,json,gzip,base64,subprocess,sys,platform,runpy
from tempfile import TemporaryDirectory
p=Path(__file__).resolve().parent;up=Path(sys.argv[1])if len(sys.argv)>1 else p.parent/'2027-01-02-rank40-fano-twenty-nine'
prev=Path(sys.argv[2])if len(sys.argv)>2 else p.parent/'2027-01-02-rank40-fano-physical-20'
def read(f,h):
 s=f.read_bytes();assert hashlib.sha256(s).hexdigest()==h;return s
read(up/'verify.py','c0dde6dd721d026d9948a4bdbd90e95ede9bea0a611894a316f4f0181f7b7a0b')
phys=read(prev/'physical.py','85582c11f1e1c851af6cba689b54d51e9052dd84df006d49c8373e9dd5695172').decode();assert phys.count('n=21;')==1
ns={};exec(compile(phys.replace('n=21;','n=20;'),str(prev/'physical.py'),'exec'),ns)
read(prev/'atlas.py','8f6b0395067dff9ab282f64a70b5e1c1acf2e5a1c64e01fff01ad7acbd8b1cff')
tables=json.loads(gzip.decompress(base64.b85decode(''.join(q.read_text().strip()for q in sorted(p.glob('prices-*.txt'))))))
roots=json.loads((p/'roots.json').read_text());marked=runpy.run_path(str(p/'marked.py'))
assert {k:len(ls)for k,ls in marked['opts'].items()}=={1:280,2:84,4:21}
mat=runpy.run_path(str(p/'schur.py'))['build']
ab=[0,1,2,-4,4,-2,-1];null=sorted(k for k,v in tables.items()if v is None);assert len(null)==4 and len(tables)==400
prices=[ns['verifyprice'](k,v)for k,v in tables.items()if v is not None]
print('strict balanced prices',len(prices),sum(n for g,n in prices),min(g for g,n in prices),flush=True)
with TemporaryDirectory()as dd:
 t=Path(dd);f=t/'finite';runpy.run_path(str(prev/'atlas.py'))['make'](up,f)
 with f.open()as h:
  for _ in range(150):next(h)
  R=[list(map(int,next(h).split()))for _ in range(150)]
 cmd=['g++','-std=c++17','-O3']+(['-mpopcnt']if platform.machine()in ('x86_64','amd64')else[])
 for a in ('endpoint','stars'):subprocess.run(cmd+[str(p/(a+'.cpp')),'-lgmpxx','-lgmp','-o',str(t/a)],check=True)
 for k,c in zip(null,[7874,32335,17863,3621]):
  z=subprocess.run([str(t/'endpoint')],input=mat(k),capture_output=True,text=True,check=True)
  assert list(map(int,z.stdout.split()))[:2]==[0,c];print('joint Schur',k[:10],z.stdout.strip(),flush=True)
 if '--endpoints-only' in sys.argv[3:]:sys.exit(0)
 seen=set()
 for y in (36,38,40,42):
  for d,(lo,hi) in ((2,(45,49)),(3,(33,45)),(4,(11,33)),(5,(0,11))):
   if y==36 and d>=4 or y==42 and d==2:continue
   args=[20,lo,hi,3 if y==42 else 2,y,d,3 if y==36 else 5]
   z=subprocess.Popen([str(t/'stars'),*map(str,args)],stdout=subprocess.PIPE,stdin=f.open('rb'),text=True)
   ids=[];c=0;gram=None;marked_ct=0
   for line in z.stdout:
    ss=line.split();vs=list(map(int,ss[1:]))
    if ss[0]=='case':ids.append(vs[0]);assert vs[1]==d and vs[-1]==0
    elif ss[0]=='Gram':gram=vs
    else:
     assert ss[0]=='SURVIVE' and y==42 and len(vs)==3
     sign=roots[str(d)][c];c+=1
     q=[i for i in range(150)if vs[i//50]>>(i%50)&1];assert len(q)==len(set(i%50 for i in q))==20
     M=[[14 if i==j else ab[R[i][j]]for j in q]for i in q]
     if sign=='.':
      k=ns['canonical'](M);assert k in tables;seen.add(k)
     else:
      r=ord(sign)-65;assert 0<=r<20 and marked['solve'](M,r,True,550)[0] is False;marked_ct+=1
   assert z.wait()==0 and ids==list(range(lo,hi)) and gram is not None and gram[1]==c
   if y!=42:assert gram==[0,0,0]
   else:assert c==len(roots[str(d)]) and (c,marked_ct)=={5:(1621,1442),4:(11803,10066),3:(22566,18975)}[d]
   print('y',y,'root',d,'full',len(ids),'Gram',gram,'marked',marked_ct,flush=True)
 missing=set(tables)-seen
 assert len(seen)==321 and len(missing)==79 and not (set(null)&missing) and not (seen-set(tables))
 assert hashlib.sha256('\n'.join(sorted(missing)).encode()).hexdigest()=='c8ab18ea28523b1abd16aeda0b8393ebb9312e0d338cf2589b6ebc8cba8372a6'
 assert hashlib.sha256('\n'.join(sorted(seen)).encode()).hexdigest()=='f092515bb87aa24ec08b5489499c8390f70ff5348c46a3122c156a2d345c8654'
 print('coverage: 317 priced keys and all 4 joint Schur keys used; 79 additional strict prices independently verified')
print('PASS every 20-selection excluded at rank 40, all palettes')
