"""Rebuild the entire physical domain; --restart begins at frozen hashes of the stage-1 output."""
from pathlib import Path
import argparse,subprocess as sp,sys,os,tempfile,shutil,hashlib,json,zlib,base64
src=Path(__file__).resolve().parent
par=argparse.ArgumentParser();par.add_argument('--front',action='store_true');par.add_argument('--restart',action='store_true');par.add_argument('--trace',type=int);par.add_argument('--upstream',type=Path);par.add_argument('--strict',action='store_true');c=par.parse_args()
up=c.upstream or src.parent/'2026-12-29-121-018-adjacent-double'
report=json.loads((src/'coverage.json').read_text());fin={}if c.front else json.loads((src/'terminal.json').read_text());kk=[int(q)for q in report];kk.sort()
if c.trace is not None:assert c.trace in kk;kk=[c.trace]
def sha(p):
 h=hashlib.sha256()
 with p.open('rb')as f:
  for b in iter(lambda:f.read(1024**2),b''):h.update(b)
 return h.hexdigest()
with tempfile.TemporaryDirectory()as td:
 dst=Path(td)
 def cp(i,source=src):shutil.copyfile(source/i,dst/i)
 def cmd(a,**kw):return sp.run(a,cwd=dst,check=True,**kw)
 def cpp(n):cmd(['c++','-std=c++17','-O3',n+'.cpp','-o',n])
 def stream(ex,ip,op,argv=[]):
  with (dst/ip).open('rb')as i,(dst/op).open('wb')as o:
   return cmd(['./'+ex,*map(str,argv)],stdin=i,stdout=o,stderr=sp.PIPE,text=True).stderr
 cp('check_gram.py');sys.path.insert(0,str(src));from check_gram import verify
 if c.strict:
  batches=json.loads(zlib.decompress(base64.b64decode((src/'strict.b64').read_bytes())))
  for t in kk:
   if str(t)not in batches:continue
   p=dst/'matrix';p.write_text(batches[str(t)]);assert sha(p)==fin[str(t)]['strictSHA'];assert verify(p)==fin[str(t)]['rankpass']
  print('PASS pure integer terminal reproduction');sys.exit()
 for n in ('ps35.inc','ps35both.inc','ranges35.inc','rootgac.inc','onion35.inc','pair35.inc','rangeall.cpp','mask35.cpp','pairedstar.cpp'):cp(n)
 for n in ('mask35','pairedstar'):cpp(n)
 if c.restart:
  packs=json.loads(zlib.decompress(base64.b64decode((src/'restart.b64').read_bytes())))
 else:
  for n in ('cat18.cjs','verify21.py','exact21-0.json','exact21-2.json','save21.cpp','half21.inc','code21.inc'):cp(n,up)
  for n in ('jointall.cpp','complete35.cpp','isokeys.cpp'):cp(n)
  cmd(['node','cat18.cjs']);cmd([sys.executable,'-IB','verify21.py'])
  for n in ('save21','jointall','complete35','isokeys','rangeall'):cpp(n)
  ls=(dst/'embdata').read_text().splitlines();targets=[l for l in ls[26:]if tuple(map(int,l.split()[:2])) in {(2,t)for t in kk}]
  assert len(targets)==len(kk)
  cmd(['./save21'],input=('\n'.join(ls[:26]+targets)+'\n').encode(),stdout=sp.DEVNULL)
 for t in kk:
  record=report[str(t)]
  if not c.restart:
   with (dst/'partial').open('wb')as o:r=cmd(['./jointall','2',str(t)],stdout=o,stderr=sp.PIPE,text=True)
   got=list(map(int,r.stderr.split('checked')[-1].split()));assert got==record['glue']
   assert sha(dst/'partial')==record['partialHash']
   # The original complete35 stream read partial boards in C-locale byte order, retaining duplicates.
   temp=dst/'partial';ordered=sorted(temp.read_bytes().splitlines(keepends=True));assert len(ordered)==got[-1]
   (dst/'partial.sorted').write_bytes(b''.join(ordered));del ordered
   stderr=stream('complete35','partial.sorted','full');assert list(map(int,stderr.split()[1:]))==record['full']
   assert sha(dst/'full')==record['boardHash']
   if not got[-1]:print('trace',t,'no 35-board',flush=True);continue
   stderr=stream('isokeys','full','iso');assert sha(dst/'iso')==record['iso35'][1]
   stderr=stream('rangeall','iso','remaining',[120]);print('trace',t,stderr.splitlines()[-1],flush=True)
  elif 'rem120'in record:(dst/'remaining').write_text(packs[str(t)])
  else:continue
  assert sha(dst/'remaining')==record['rem120'][1]
  if c.front or not record['rem120'][0]:continue
  tt=fin[str(t)]
  stream('mask35','remaining','columns',[120]);assert sha(dst/'columns')==tt['columnsSHA']
  with (dst/'ledger').open('wb')as o:cmd(['./pairedstar','remaining','columns','0','100000','grids','strict'],stdout=o)
  assert sha(dst/'grids')==tt['graphsSHA'] and sha(dst/'strict')==tt['strictSHA'] and sha(dst/'ledger')==tt['ledgerSHA']
  rows=[list(map(int,l.split()))for l in (dst/'ledger').read_text().splitlines()]
  assert len(rows)==tt['boards'] and all(r[-1]==0 for r in rows)
  assert sum(r[6]for r in rows)==tt['graphs'] and sum(r[7]for r in rows)==tt['rankpass'] and sum(r[8]for r in rows)==0
  snapshot=[x.split()for x in (src/'board-ledger.tsv').read_text().splitlines() if x.split(' ',1)[0]==str(t)]
  assert len(snapshot)==len(rows)
  with (dst/'grids').open('rb')as matrices:
   for row,record0 in zip(rows,snapshot):
    assert list(map(int,record0[1:-1]))==row
    hh=hashlib.sha256()
    for _ in range(row[6]):
     dim=matrices.read(1);assert len(dim)==1 and 45<=dim[0]<=47
     dat=matrices.read(8*dim[0]);assert len(dat)==8*dim[0];hh.update(dim+dat)
    assert hh.hexdigest()==record0[-1]
   assert not matrices.read(1)
  assert verify(dst/'strict')==tt['rankpass']
  print('trace',t,tt['boards'],tt['graphs'],tt['rankpass'],'-> 0',flush=True)
 print('PASS',kk)
