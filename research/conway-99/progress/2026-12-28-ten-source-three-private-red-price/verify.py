"""Complete standard-library replay (GNU C++ used for the direct modular rank census)."""
from pathlib import Path
from collections import Counter
from tempfile import TemporaryDirectory
import subprocess as sp,runpy,os,gzip,base64,hashlib,json
H=Path(__file__).resolve().parent
def main():
    gg=runpy.run_path(str(H/'templates.py'));F12,counts=gg['gen']()
    assert len(F12)==12 and counts['raw']==2112
    op=runpy.run_path(str(H/'f0boards.py')); F=op['F'];keys,regions=op['boards']()
    assert len(keys)==704 and len(regions)==192 and sum(x for k,x in regions)==704
    print('12 block orbits / 2112 literal marked block systems, then 192 / 704 full two-wing panels.',flush=True)
    marks=[]
    with TemporaryDirectory() as td:
        exe=Path(td)/'rank'
        sp.run([os.environ.get('CXX','g++'),'-O3','-std=c++17',str(H/'rank.cpp'),'-o',str(exe)],check=True)
        for i,ff in enumerate(F12):
            ff=sorted(ff,key=lambda v:(v.bit_count(),v))
            res=sp.run([str(exe),'0'],input='10 '+' '.join(map(str,ff))+'\n',stdout=sp.PIPE,stderr=sp.PIPE,encoding='ascii',check=True)
            lines=[tuple(map(int,s.split()))for s in res.stdout.splitlines()]
            assert 'tested 177147' in res.stderr and all(len(row)==13 and row[:2]==(-1,0) for row in lines)
            if i==0:assert ff==[sum(1<<j for j in t)for t in F]
            if i==0:marks=[z[2:]for z in lines]
            assert len(lines)==(127 if i==0 else 0)
    assert len(set(marks))==127 and min(s.count(2)for s in marks)==3
    print('12 × 3^11 full clean angular tables checked; only first template survives, with 127 matrices.',flush=True)
    b=runpy.run_path(str(H/'columns.py'))['build']; b.__globals__['angular']=tuple(marks)
    raw=gzip.decompress(base64.b64decode(b''.join(p.read_bytes().strip()for p in sorted(H.glob('prices-*.b64'))),validate=True))
    assert hashlib.sha256(raw).hexdigest()==(H/'prices.sha256').read_text().strip()
    prices=json.loads(raw);assert set(prices)=={str(i)for i,s in regions}
    total=0;mingap=None
    for i,size in regions:
        R,C=b(F,*keys[i],1)
        v={tuple(k):q for k,q in prices[str(i)]};assert len(v)==len(prices[str(i)])and set(v)<=set(R)and all(type(q)is int for q in v.values())
        minprice=min(sum(v.get(k,0)*w for k,w in c.items())for c in C)
        rhs=sum(v.get(k,0)*w for k,w in R.items());assert minprice>=0 and rhs<0
        total+=len(C);mingap=-rhs if mingap is None else min(mingap,-rhs)
    print('192 strict integer separators /',total,'columns / minimum strict RHS gap',mingap)
    print('PASS: every r=10, x=3, (4,0,1,3,4,0) edge requires a real exceptional red pair.')
if __name__=='__main__':main()
