"""Rebuild a complete double-centered 121 coincident-wing atlas and exhaust it."""
from pathlib import Path
import argparse,subprocess,tempfile,os,gzip,hashlib,collections,math
H=Path(__file__).resolve().parent
def compile(folder,src,out):
    subprocess.run([os.environ.get('CXX','g++'),'-std=c++17','-O3',str(folder/src),'-o',str(out)],check=True)
def derive(path,base):
    atlas,wires,gram=[path/k for k in ['atlas','wires','gram']]
    for exe in (atlas,wires,gram):compile(base,exe.name+'.cpp',exe)
    a=subprocess.check_output([atlas]);assert len(a.splitlines())==9931
    same=b''.join(row+b'\n' for row in a.splitlines() if row.split()[1]==row.split()[2]);w=subprocess.check_output([wires,'save'],input=same)
    g=subprocess.check_output([gram,'0','100000','save'],input=w)
    return g
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--archive',type=Path,default=H.parent);ap.add_argument('--gram',type=Path);ap.add_argument('--reverse',action='store_true');arg=ap.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        temp=Path(tmp);base=arg.archive
        if arg.gram:
            inp=gzip.open(arg.gram,'rb') if arg.gram.suffix=='.gz' else open(arg.gram,'rb')
            with inp:g=b''.join(row for row in inp if row.split()[1]==row.split()[2])
        else:
            if not (base/'atlas.cpp').is_file():
                cand=[p for p in base.glob('*/verify.py') if '7790282ab7eb0ea0baf7e7ef6a570ec7589038a1f698265c92f01922223aa0eb' in p.read_text()]
                assert cand; base=cand[0].parent
            g=derive(temp,base)
        assert hashlib.sha256(g).hexdigest()=='5ce0f7fb49e53b1e66ca74f4007d8aa4f8f7253115d0c0c7726c66c75a8480a5'
        assert len(g.splitlines())==4016 and len({r.split()[1] for r in g.splitlines()})==18
        if arg.reverse:g=b''.join(x+b'\n' for x in reversed(g.splitlines()))
        for fn in ('wires.cpp','allcols_long.hpp','polar.cpp'):(temp/fn).write_bytes((H/fn).read_bytes())
        compile(temp,'polar.cpp',temp/'polar')
        out=subprocess.check_output([temp/'polar','5000000','21'],input=g)
        counts=collections.Counter()
        primes=[1009,1013,1019,1021,1031,811,821,823,827,829,839,853,857,859,863,877,881,883,887,907,911]
        assert all(p%k for p in primes for k in range(2,math.isqrt(p)+1)) and math.prod(primes)>28**37
        for req,row in zip(g.splitlines(),out.splitlines()):
            f=row.split();assert f[:5]==req.split()[:5]
            if len(f)==7: assert f[-1] in (b'Rnot37',b'EMPTY'); label=f[-1].decode()
            else:assert len(f)==12 and f[-1]==b'0',row;label='finite/exterior'
            counts[int(f[5]),label]+=1
        assert len(out.splitlines())==4016
        expected={(31,'Rnot37'):4,(32,'Rnot37'):184,(33,'Rnot37'):1284,(34,'Rnot37'):460,(33,'finite/exterior'):20,(34,'finite/exterior'):248,(35,'finite/exterior'):1816}
        assert dict(counts)==expected,counts
        print('PASS: 4016/4016 coincident-wing panels,',sorted(counts.items()),flush=True)
if __name__=='__main__':main()
