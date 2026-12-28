"""Rebuild all 32,112 archived 00 joins and extract all 256 pure/pure ones."""
from pathlib import Path
import argparse,sys,subprocess,tempfile,hashlib,struct
from collections import Counter
from itertools import combinations
import runpy
ap=argparse.ArgumentParser();ap.add_argument('old00',type=Path);ar=ap.parse_args();old=ar.old00.resolve();here=Path(__file__).resolve().parent
pins={'isolated_payment_join.cpp':'b6c970dd9c490f2c93cb23f178baad9abcf33cf8866164bcf3b615dc3c8e7dd8','isolated_payment_input.py':'90912219af6fb925b88369774f9225c8001160c318110fb84d619f2790da2a10','payment_even_check.py':'267431b0be2e4cac541ef2156cc06483ed8f3f65c1e5f4fd9a0c7210c293354f'}
for n,h in pins.items():assert hashlib.sha256((old/n).read_bytes()).hexdigest()==h
def parse(data):
 n,=struct.unpack_from('i',data,0);vs=[struct.unpack_from('16i',data,8+j*64) for j in range(4)];types=tuple(sorted(len(set(vs[j])&set(vs[j+2])) for j in (0,1)));return n,types 
def run(z):
 s=(old/'isolated_payment_join.cpp').read_text();pat='stats[8]++;if(stats[8]<=maxOutput)';assert s.count(pat)==1
 out='stats[8]++;{static_assert(sizeof(int)==4 && sizeof(U)==8);static FILE*o=fopen("all.bin","wb");assert(o);fwrite(&n,4,1,o);fwrite(&n,4,1,o);fwrite(root,4,64,o);fwrite(dm,8,4,o);fwrite(adj,8,n,o);fwrite(fixed,8,n,o);}if(stats[8]<=maxOutput)'
 (z/'dump.cpp').write_text(s.replace(pat,out));subprocess.run(['c++','-O3','-std=c++17','dump.cpp','-o','dump'],cwd=z,check=True)
 data=subprocess.check_output([sys.executable,'-IB',str(old/'isolated_payment_input.py'),'00']);u=subprocess.run(['./dump','00'],input=data,cwd=z,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True);assert '188192 161568 32112 hist 261' in u.stderr.decode()
 buf=(z/'all.bin').read_bytes();ctr=Counter();idx=0
 with (z/'pure.bin').open('wb') as f:
  while idx<len(buf):
   order=struct.unpack_from('i',buf,idx+4)[0];block=buf[idx:idx+296+16*order];idx+=len(block);n,ty=parse(block);ctr[ty]+=1
   if ty==(2,2):
    assert n==order==54;f.write(block)
 assert sum(ctr.values())==32112 and ctr[(2,2)]==256
 word=runpy.run_path(str(old/'payment_even_check.py'))['word'];assert len(word)==113
 (z/'words').write_text('113 '+' '.join(map(str,word))+'\n')
 subprocess.run(['c++','-O3','-std=c++17',str(here/'pure.cpp'),'-o','verify54'],cwd=z,check=True);subprocess.run(['./verify54','pure.bin','words'],cwd=z,check=True)
 print('PASS: every 00 double with two pure roots is excluded; mixed roots not addressed.')
with tempfile.TemporaryDirectory() as t:run(Path(t))
