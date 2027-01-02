"""Reconstruct all labelled domains and check every possible extension, using integers only."""
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from collections import Counter
from subprocess import run
import sys, argparse

HERE=Path(__file__).resolve().parent
PIN="ae8f94217a21c66ae1bd5834f37b9e4b511a5f0517a0cf2273651d5a8c3e5d2b"
def copy_checked(src,dst,h):
    b=src.read_bytes()
    assert sha256(b).hexdigest()==h,src
    dst.write_bytes(b)

def reconstruct(root,tmp,job):
    # Pin every source before use. Short internal names only within tmp.
    for key,slug,files in [
        ('k13','ordinary-maximum-star-fourteen',{'verify.py':'e98bb394edb3cf18738208388e5c75e97d764af9905435224468534fcfae9e6c','check11.cpp':'ea7420a5ff962864e7753b76f10b6da28b8ee776608a27c5a3cc23c697a81cb5'}),
        ('t12','ordinary-twelve-endpoint',{'rooted.cpp':'03df2bfbc74d859b4d06eb07b488603835f4362ead0c17c90d780a6482f7f82e',
             'canon.cpp':'ad96e7ec6442edf9792250e950f17bc2b062defb3386b0665f91666a72d5d3fb',
             'gram.cpp':'d8fe1582263167519f1e38ce52c588abcf98eea29bd79cc69062d2f98b98ff7b',
             'screen.cpp':'4cec7a933ccd0d3826d13c2e3652bdf5e8303396002c044f209944ef0f04f5c9'}),
        ('t13','ordinary-coedge-cap-thirteen',{'parts.cpp':'e520ced85f384a60acb3a992b1ad5afe57a5499ee36c5bcce397cbe859accd7d','edgegraphs.cpp':'6e7aba8fb37325b84d8902f60bbcf88bf7357db4cafd3ddf8474a94eebb7a3ff'}),
        ('p11','ordinary-eleven-two-peripheral',{'finite.cpp':'a4b637696e7495ded2ec59f2f070a540c131e90974d5396dbc61e1a0c526a1b1'})]:
        dest=tmp/'src'/key
        dest.mkdir(parents=True)
        for name,h in files.items():
            copy_checked(root/('2027-01-02-'+slug)/name,dest/name,h)
    for name in ('bank11.py','bank12.py'):
        run([sys.executable,'-IBu',str(HERE/name)],cwd=job,check=True)
    return b''.join((job/f).read_bytes() for f in ('r11.data','x1.data','all.data'))

def main():
    if not __debug__:raise RuntimeError('run with assertions enabled')
    arg=argparse.ArgumentParser()
    arg.add_argument('--root',type=Path,default=HERE.parent)
    choice=arg.add_mutually_exclusive_group()
    choice.add_argument('--export',type=Path)
    choice.add_argument('--tail',type=Path)
    a=arg.parse_args()
    with TemporaryDirectory() as t:
        tmp=Path(t)
        job=tmp/'work'
        job.mkdir()
        raw=a.tail.read_bytes() if a.tail else reconstruct(a.root,tmp,job)
        assert sha256(raw).hexdigest()==PIN and len(raw.splitlines())==34853
        print('input OK:',PIN,flush=True)
        if a.export:
            with a.export.open('xb') as f:f.write(raw)
            return
        exe=tmp/'extend'
        run(['c++','-std=c++17','-O3',str(HERE/'extend.cpp'),'-o',str(exe)],check=True)
        out=run([str(exe)],input=raw,capture_output=True,check=True)
        assert out.stderr==b'records 34853 unresolved 0\n'
        rows=out.stdout.splitlines()
        assert len(rows)==34853
        for lo,hi in [(0,2253),(2253,3665),(3665,34853)]:
            counts=Counter()
            for k in range(lo,hi):
                i,found,vertices,nodes,rank=map(int,rows[k].split())
                assert i==k and not found and vertices>=0 and nodes>0 and rank in (5,6)
                counts[rank]+=1
            print(lo,hi,dict(counts))
        print('PASS: 34853 old Gram records; none admits eleven new axes.')

if __name__=='__main__':main()
