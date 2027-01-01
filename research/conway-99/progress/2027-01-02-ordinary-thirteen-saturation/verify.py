"""Exact one-row certificate excluding s<=37 at k=13, m=23."""
import argparse,sys,subprocess,tempfile
from pathlib import Path
from hashlib import sha256
from math import comb
here=Path(__file__).resolve().parent
def central(up,gen):
    src={'finite':(up,'a4b637696e7495ded2ec59f2f070a540c131e90974d5396dbc61e1a0c526a1b1'),
         'edgegraphs':(gen,'6e7aba8fb37325b84d8902f60bbcf88bf7357db4cafd3ddf8474a94eebb7a3ff'),
         'parts':(gen,'e520ced85f384a60acb3a992b1ad5afe57a5499ee36c5bcce397cbe859accd7d')}
    with tempfile.TemporaryDirectory() as d:
        def run(name,*args,data=None):
            return subprocess.run([str(Path(d)/name),*map(str,args)],input=data,capture_output=True,text=True,check=True)
        for name,(root,h) in src.items():
            p=root/(name+'.cpp')
            assert sha256(p.read_bytes()).hexdigest()==h
            subprocess.run(['c++','-O3','-std=c++17',str(p),'-o',str(Path(d)/name)],check=True)
        g=run('edgegraphs',9,8,0,6)
        a=run('parts',9,0,data=g.stdout)
        assert a.stderr.strip()=='graphs 63 assignments 1 designs 18'
        assert len(a.stdout.splitlines())==18
        b=run('finite',10,data=a.stdout)
        assert b.stderr.split()[:5]==['total','18','0','0','calls'] and not b.stdout
        print('central t=10, d=9: 63 graphs, 18 designs, no lifts with remote capacity')
def check(prior):
    f=(prior/'port.py').read_bytes()
    assert sha256(f).hexdigest()=='e5b07cf5ad055694371e0641ca1c7395dc1271922f20cdb8b9fc45daa1a05fe4'
    ns={};assert f.count(b'key=(t,y)')==1
    exec(f.replace(b'key=(t,y)',b'key=(t,y,s,c)'),ns)
    A=ns['port']();assert len(A)==1632
    count=0;eq=0
    for (t,y,d,c),(z,_) in A.items():
        if (t,y,d)==(10,0,9):
            assert c[4] and not c[5]
            continue
        if t>12 or t==12 and (y or z<24 or c[5]):continue
        if z<9 and (t,y)!=(1,1):continue
        if t==11 and (c[5] or y>=3 or z<(23,20,19)[y] or (d<11 if not y else d!=10)):continue
        if (t,y,d) in ((10,2,8),(10,3,8)):continue
        if t+y>14 and (t,y)!=(8,7) or (y==1 and d==11):continue
        for v in (0,1):
            if d+y>12-v:continue
            gap=3*z-154-14*v-49*t+27*y+66*d+40*(t<=2)
            assert gap>=0
            count+=1;eq+=gap==0
    assert count==2083
    print('verified tip rows',count,'tight',eq)
    for s in range(1,38):
        rhs=154*13+14*12+49*92-27*46-66*(2*s)-40
        pmax=(2070-rhs)//12
        pmin=130 if s==37 else 3*115-6*s
        assert pmax<pmin
        if s>=36:print('s',s,'3 delta >=',rhs,'P <=',pmax,'P >=',pmin)
    print('PASS: only s=38 remains at k=13, m=23.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    p=argparse.ArgumentParser()
    for k,v in [('gen','ordinary-coedge-cap-thirteen'),('up','ordinary-eleven-two-peripheral'),('prior','ordinary-no-uniform-four-edge')]:
        p.add_argument('--'+k,type=Path,default=here.parent/('2027-01-02-'+v))
    a=p.parse_args();central(a.up,a.gen);check(a.prior)
