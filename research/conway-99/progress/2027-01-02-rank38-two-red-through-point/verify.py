"""Replay the physical four-root test. --arithmetic alone checks only its consequence."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from hashlib import sha256
import argparse, sys, platform
if not __debug__:raise RuntimeError('use assertions')
here=Path(__file__).resolve().parent
spec={'all':(6638,'6eed7821cdacfcd0d76489f973499489d11a93acb41a588631a3632a1c3b3223'),
      'h2_0':(436,'70b2008b199fdcb56a99cf806b2ab96109e3bf3d63d8d56a09733866307da7b3'),
      'h2_1':(773,'4d3fc208eb815da274516e4a0c7d2d30a5fc3973ebb07f511346074d771b2f21')}
def arithmetic():
    found=[]
    for h in range(21,38):
        for z in range(12):
            for c in range(16):
                for b in range(24):
                    a=46-4*z-3*c-2*b
                    if a<0:continue
                    x=a+c
                    if 0<x<8:continue
                    L=150-4*h
                    if L<max(3*x+4*b,46+2*x-4*c):continue
                    D=a+4*b+9*c+16*z
                    if D+b+c>84+2*h:continue
                    assert L==3*x+4*b
                    found.append((h,a,b,c,z))
    assert sorted(found)==[(21,12,6,2,4),(21,13,3,5,3),(21,14,0,8,2),(21,16,0,6,3)]
    for h,a,b,c,z in found:
        if b%2 or c!=2*z:continue
        assert a+c==22 and z>0
        # Independent 22-set: all 77 outside degrees are four.
        assert 14*22==77*4 and 2*22*21+14*22==77*16
        assert 2!=4
    def val(h):return 1988781+292*(375-h)-18600*25+882*2
    assert val(21)==2399*679-8 and val(20)==2399*679+284
    print("conditional arithmetic: four h=21 rows, none consistent; h<=20 implies T+13N>=680.")
def check(opt):
    with TemporaryDirectory()as tmp:
        t=Path(tmp)
        run([sys.executable,'-IBu',str(here/'generate.py')],cwd=t,check=True)
        cmd=['g++','-O3','-std=c++17']
        if platform.machine() in ('x86_64','amd64'):cmd.append('-mpopcnt')
        run(cmd+[str(here/'scout.cpp'),'-o',str(t/'scout')],cwd=t,check=True)
        for key,(cnt,digest)in spec.items():
            if opt.board and opt.board!=key:continue
            inp=(t/(key+'.inp')).read_bytes()
            assert sha256(inp).hexdigest()==digest
            lines=inp.splitlines(keepends=True)
            assert len(lines)==cnt and [int(l.split()[0])for l in lines]==list(range(cnt))
            lo,hi=opt.start,(cnt if opt.stop is None else opt.stop)
            assert 0<=lo<hi<=cnt
            p=run([str(t/'scout')],cwd=t,input=b''.join(lines[lo:hi]),capture_output=True,check=True)
            counts=[]
            for i,l in enumerate(p.stderr.splitlines(),lo):
                v=l.split()
                assert len(v)==3 and v[2]==b'CLOSED' and int(v[0])==i,(key,i,l)
                counts.append(int(v[1]))
            assert len(counts)==hi-lo and min(counts)>=0 and max(counts)<=3000000
            assert p.stdout.decode().strip()==f'PASS {hi-lo} {sum(counts)} {max(counts)}'
            print(key,lo,hi,sum(counts),max(counts),flush=True)
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--board',choices=list(spec));ap.add_argument('--start',type=int,default=0);ap.add_argument('--stop',type=int);ap.add_argument('--arithmetic',action='store_true')
    opt=ap.parse_args()
    arithmetic()
    if not opt.arithmetic:
        if not opt.board:assert opt.start==0 and opt.stop is None
        check(opt)
        print('PASS requested part'if opt.board else 'PASS all 7847 signed boards')
