"""Zhang, Yongxian. Minimum support and deficit for eleven ordinary occupants."""
from pathlib import Path
from hashlib import sha256
from math import comb
from collections import Counter
import argparse, subprocess, sys, tempfile

here = Path(__file__).resolve().parent
jobs = {
    # (peripheral pairs,full labels) : unused graphs,H assignments,designs,Gram survivors,minimum survivor deficit
    (1,9):(25,1,18,0,None),
    (2,9):(148,146,582,0,None),
    (0,10):(9777,67,402,0,None),
    (1,10):(55703,4016,5786,80,20),
    (2,10):(213590,151761,60344,379,19)
}
digests = {
    'edgegraphs':'6e7aba8fb37325b84d8902f60bbcf88bf7357db4cafd3ddf8474a94eebb7a3ff',
    'parts':'e520ced85f384a60acb3a992b1ad5afe57a5499ee36c5bcce397cbe859accd7d',
    'maskgram':'63541f97d3c22f70e9dbbe00808b82850d66ef1639c4d5b2ce270e7f8f1a2965'
}
def inventory(p):
    src = (p/'port.py').read_bytes()
    assert sha256(src).hexdigest()=='e5b07cf5ad055694371e0641ca1c7395dc1271922f20cdb8b9fc45daa1a05fe4'
    d = {}
    assert src.count(b'key=(t,y)')==1
    exec(src.replace(b'key=(t,y)',b'key=(t,y,s,c)'), d)
    a = d['port']()
    board = set()
    small = set()
    for (t,y,s,c),(z,_) in a.items():
        if t==10 and y==0 and s==9 and c[5]==0:
            assert z>=16
        if t!=11 or y>2 or c[5] or (y==1 and s==11): continue
        if s<=10:
            assert c[4]>0 and (y,s) in jobs
            board.add((y,s))
        else:
            assert not y and s in (11,12)
            if z<23:
                assert c[4] and c[1]>=(s-10)
                small.add((s,z,c[1]))
    assert board==set(jobs)
    assert small=={(11,19,2),(11,19,1),(11,21,2),(11,21,1),(12,21,4),(12,21,3)}
    print('small central cases (labels,deficit,singletons)',sorted(small))
def check(up,td):
    for name,h in digests.items():
        f=up/(name+'.cpp')
        assert sha256(f.read_bytes()).hexdigest()==h
        subprocess.run(['c++','-std=c++17','-O3',str(f),'-o',str(td/name)],check=True)
    def run(name,*args,data=None):
        return subprocess.run([str(td/name),*map(str,args)],input=data,capture_output=True,check=True)
    for (y,s),(g,h,b,r,z) in jobs.items():
        graphs=run('edgegraphs',s,s-1,max(0,s-9),comb(s,2)-33+2*y)
        assert len(graphs.stdout.splitlines())==g
        des=run('parts',s,y,data=graphs.stdout)
        assert des.stderr.decode().split()==f'graphs {g} assignments {h} designs {b}'.split()
        assert len(des.stdout.splitlines())==b
        final=run('maskgram',11,data=des.stdout)
        assert final.stderr.decode().splitlines()[-1].split()[:5]==['total',str(b-r),str(r),'0','calls']
        hist=Counter()
        for line in final.stdout.splitlines():
            status,*a=map(int,line.split())
            assert status==1 and len(a)==11
            loads=[sum((m>>j)&1 for m in a) for j in range(s)]
            assert max(loads)==4 and min(loads)>0
            hist[sum(j*(4-j) for j in loads)] += 1
        assert sum(hist.values())==r and min(hist,default=None)==z
        expected={(1,10):{20:36,22:34,24:10}, (2,10):{19:56,21:57,23:93,25:153,27:20}}
        assert dict(hist)==expected.get((y,s),{})
        print(y,s,g,h,b,sorted(hist.items()),flush=True)
if __name__=='__main__':
    if not __debug__: raise RuntimeError("enable assertions")
    p=argparse.ArgumentParser()
    p.add_argument('--up',type=Path,default=here.parent/'2027-01-02-ordinary-coedge-cap-thirteen')
    p.add_argument('--prior',type=Path,default=here.parent/'2027-01-02-ordinary-no-uniform-four-edge')
    a=p.parse_args()
    inventory(a.prior)
    with tempfile.TemporaryDirectory() as td:check(a.up,Path(td))
    print('PASS: eleven occupants; central deficit >=23, one peripheral >=20, two peripheral >=19.')
