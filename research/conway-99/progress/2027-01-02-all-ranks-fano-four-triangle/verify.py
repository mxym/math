"""Regenerate the marked 38-site charts; test only physical codegrees and square minors."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import os,sys
P=Path(__file__).resolve().parent
up=(Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P.parent/'2026-12-31-fano-square-no-three-heavy')
def ck(p,h):
 b=p.read_bytes();assert sha256(b).hexdigest()==h,(p,sha256(b).hexdigest());return b
src=ck(up/'verify.py','988eef6254c22f8d6a3f3ebaee921bca42ffb3a78af781a65bb2ee7763e81c58').decode()
ck(up/'cores.cpp','67fe380c42a19586fcf1584af528238c64388b0a1be552fd29d7dd773f114666')
def once(s,a,b):
 assert s.count(a)==1;return s.replace(a,b)
src=once(src,"with TemporaryDirectory()as tmp:\n  os.chdir(tmp)","if True:")
src=once(src,"for name in ('cores','stars'):","for name in ('cores',):")
cut="  with open('stars.in')as i,open('out','w')as out:"
assert src.count(cut)==1
ns={'__file__':str(up/'verify.py'),'__name__':'upstream_chart'}
exec(compile(src.split(cut)[0],str(up/'verify.py'),'exec'),ns)
with TemporaryDirectory() as td:
 os.chdir(td);ns['main']()
 ck(Path('stars.in'),'08fef008a27870b551596d2fdcba3a78861a34d6cfc143d9dd46c046c5d15f88')
 run(['c++','-O3','-std=c++17',P/'strict.cpp','-o','pairs'],check=True)
 with open('stars.in','rb')as i,open('results','wb')as o:run(['./pairs'],stdin=i,stdout=o,check=True)
 output=ck(Path('results'),'d739130436951aec155eb5ec41b89ae0c99880581818bae8dc6ad30adb886afc')
 rows=[p.split() for p in output.splitlines()]
 orig=[p.split() for p in Path('stars.in').read_bytes().splitlines()]
 assert len(rows)==len(orig)==4208
 for i,(r,l) in enumerate(zip(rows,orig)):assert len(r)==10 and int(r[0])==i and r[1:5]==l[:4] and r[5]==b'pairs' and r[8]==b'count'
 ct=Counter(int(p[7])for p in rows)
 assert sum(int(p[6])for p in rows)==2424 and ct=={0:4160,1:42,2:5,4:1}
 assert int(rows[-1][-1])==2885044
 print('PASS 4208 2424 2885044',sorted(ct.items()),'no six-pair chart.')
