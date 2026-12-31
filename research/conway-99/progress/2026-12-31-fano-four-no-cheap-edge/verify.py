"""Complete exact replay. Use --terminal for independently supplied terminal profiles."""
from pathlib import Path
import argparse,base64,hashlib,os,shutil,struct,subprocess,sys,tempfile,zlib
from collections import Counter
D=Path(__file__).resolve().parent
H={'fn6ff.boards':'ba54993f0ad40553ca9b4e400060dc7a24afe14a9e668ead0d54ef7ce44d7e1d',
   'ffarm32.raw':'591a701bda9c27985421b295865e5a028b83ff84a7d9dc8ba35fab1d97e2dd4f',
   'stars32.txt':'640446d98d682c184d0acf144ff560745f3bdce31ada9e94aff1bd07f97448b8',
   'ffarm32.live':'4c693e468e6c1a4ccb37081a72ed113827843788c8f7258bbb212ce37974179b',
   'ff52.fproblem':'21f95fcef3dcc11e170e5b755c4c88503fa9a2602b8eee133e12aa7a16211733',
   'parents.tsv':'54d5ae16cb6770962a753964f3b85d1e797e852c8bcafca7f589376edec9fac4',
   'cards.raw':'033fca43b4831f2b2c0055e3edf36433da4b44d6795a91428e5a46ff3f122bd7',
   'terminal.tsv':'c73ffe5015429ee0eef4cb54acbef7063c8af1f39c0f6126a692d8984cf1dfa8'}
a=argparse.ArgumentParser();a.add_argument('--terminal',action='store_true');a.add_argument('--full',action='store_true');a.add_argument('--workdir',type=Path)
o=a.parse_args();assert not(o.terminal and o.full)
tmp=None
if o.workdir:W=o.workdir.resolve();W.mkdir(parents=True,exist_ok=True)
else:tmp=tempfile.TemporaryDirectory(prefix='ff-cheap-replay-');W=Path(tmp.name)
def check(name,expected=None):
 val=hashlib.sha256((W/name).read_bytes()).hexdigest();assert val==(expected or H[name]),(name,val);print('PASS',name,val[:14],flush=True)
def run(cmd,out,err=None):
 with (W/out).open('wb')as p,(W/(err or '.last-stderr')).open('wb')as f:subprocess.run(list(map(str,cmd)),stdout=p,stderr=f,cwd=W,check=True)
def compile(name):
 subprocess.run([os.environ.get('CXX','g++'),'-O3','-std=c++17','-march=native',D/(name+'.cpp'),'-o',W/name],check=True,cwd=W)
def restore():
 txt=b''.join((D/f'terminal-{i}.b85').read_bytes().strip()for i in (1,2));raw=zlib.decompress(base64.b85decode(txt));assert len(raw)==2358*76*4;return raw
run([sys.executable,'-IB',D/'core.py'],'fn6ff.boards');check('fn6ff.boards')
assert len((W/'fn6ff.boards').read_text().splitlines())==188
if o.terminal:(W/'cards.raw').write_bytes(restore())
else:
 for name in ('ffarms','ffarmsolve','ff52catalog'):compile(name)
 run([W/'ffarms'],'stars32.txt');check('stars32.txt');check('ffarm32.raw')
 run([W/'ffarmsolve',6],'ffarm32.live','stars.log');check('ffarm32.live')
 assert (W/'stars.log').read_text().splitlines()[-1]=='TOTAL 7708 11833880 76392 open 6040'
 raw=[v[:2]for v in struct.iter_unpack('<34Q',(W/'ffarm32.raw').read_bytes())];assert len(raw)==7708
 sizes=Counter(raw);ids=set();live=Counter()
 for ln in (W/'ffarm32.live').read_text().splitlines():
  i,k,z,*_=map(int,ln.split());assert i not in ids and raw[i]==(k,z);ids.add(i);live[k,z]+=1
 ls=(D/'corners.tsv').read_text().splitlines();assert len(ls)==191
 for k,s in enumerate(ls[1:189]):
  i,t,x,y,flag=s.split('\t');assert int(i)==k and [int(a)for a in x.split(',')]==[sizes[k,z]for z in range(4)] and [int(a)for a in y.split(',')]==[live[k,z]for z in range(4)]
  assert flag==('retained' if min(live[k,z]for z in range(4))else 'excluded')
 run([sys.executable,'-IB',D/'geometry.py'],'ff52.fproblem');check('ff52.fproblem')
 run([W/'ff52catalog',250000,0,154,25,'cards.raw'],'parents.tsv','catalog.log');check('parents.tsv')
 assert (W/'parents.tsv').read_bytes()==(D/'parents.tsv').read_bytes()
 qty=(W/'catalog.log').read_text().splitlines()
 assert qty==['TOTAL 895560 raw 895560 nodes 16880224 feasible 0 budget 0'],qty
 parent=[s.split()for s in (W/'parents.tsv').read_text().splitlines()];assert list(map(lambda a:int(a[0]),parent))==list(range(154))
 assert sum(int(r[16])for r in parent)==827531 and sum(int(r[18])for r in parent)==2358 and sum(int(r[22])for r in parent)==0
 assert (W/'cards.raw').read_bytes()==restore()
check('cards.raw')
compile('ff52star');run([W/'ff52star','cards.raw',5],'terminal.tsv');check('terminal.tsv')
lines=[s.split()for s in (W/'terminal.tsv').read_text().splitlines()];assert len(lines)==2358
assert all(int(s[0])==i and s[2]=='0' and s[5]=='1'for i,s in enumerate(lines))
assert sum(int(s[7])for s in lines)==12496284
print('PASS all 2358 labelled profiles excluded by integer star constraints; no outer branch at this stage.',flush=True)
