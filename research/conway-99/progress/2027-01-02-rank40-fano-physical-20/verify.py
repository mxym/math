from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib,subprocess,sys,platform,runpy,json
p=Path(__file__).resolve().parent
up=Path(sys.argv[1])if len(sys.argv)>1 else p.parent/'2027-01-02-rank40-fano-twenty-nine'
physical=runpy.run_path(str(p/'physical.py'))
table=json.loads((p/'prices.json').read_text());phis=[0,1,2,-4,4,-2,-1]
cost={k:physical['verifyprice'](k,v)for k,v in table.items()};used=set()
batches=[([21,45,49,2,42,2,2],(1116,29062,0,0,0)),([21,0,11,3,44,5],(321838,10767415,2634,315,22)),([21,11,33,3,44,4],(2574122,97908087,9482,2579,131)),([21,33,45,3,44,3],(4540761,116430382,4745,4745,137))]
with TemporaryDirectory() as tmp:
 t=Path(tmp);f=t/'finite';runpy.run_path(str(p/'atlas.py'))['make'](up,f)
 with f.open()as h:
  for i in range(150):next(h)
  R=[list(map(int,next(h).split()))for i in range(150)]
 cmd=['g++','-std=c++17','-O3']
 if platform.machine()in('x86_64','amd64'):cmd+=['-mpopcnt']
 subprocess.run(cmd+[str(p/'cover.cpp'),'-o',str(t/'cover')],check=True)
 for args,expect in batches:
  ids0=[]; tests=set(); pos=0;fin=None;last=None
  proc=subprocess.Popen([str(t/'cover'),*map(str,args)],stdin=f.open('rb'),stdout=subprocess.PIPE,text=True)
  for line in proc.stdout:
   a=line.split();v=list(map(int,a[1:]))
   if a[0]=='case':
    assert len(v)==10 and v[-1]==0 and v[1]==args[5];ids0.append(v[0]);last=tuple(v[-3:-1])
   elif a[0]=='finite':
    assert len(v)==2 and v[1]==len(tests);fin=tuple(v)
   else:
    assert a[0]=='SURVIVE'and len(v)==3 and tuple(v)not in tests;tests.add(tuple(v))
    ids=[i for i in range(150)if v[i//50]>>(i%50)&1];assert len(ids)==len(set(i%50 for i in ids))==21
    m=[[14 if i==j else phis[R[i][j]]for j in ids]for i in ids]
    if not physical['negative'](m):
     k=physical['canonical'](m);assert k in cost;used.add(k);pos+=1
  assert proc.wait()==0 and ids0==list(range(*args[1:3])) and (*last,*fin,pos)==expect
  print('degree',args[5],'target',args[4],*expect,'unresolved 0',flush=True)
 assert used==set(table);print('PASS rank40 F<=20;',len(used),'Gram keys;',sum(c[1]for c in cost.values()),'balanced columns;',min(c[0]for c in cost.values()),'minimum price gap')
