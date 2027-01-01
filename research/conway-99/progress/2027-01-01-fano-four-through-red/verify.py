"""Regenerate signed domains; check the full set or a half-open slice of one diagram."""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from subprocess import run
import sys,os

if not __debug__:raise RuntimeError("enable assertions")
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
from chart import chart
DIGEST=[
'328336717f2e081323ca44873ee1510301c153933c0a26543cf19d3541c8d169',
'792a65cf5035df2830f1158909c2f3bfa610c7ebbed64b50f2864b9dc97643bd',
'86f7194ebbf218914d1e7451a2963fe8f441f5c17ae73f475bc922999c14df0e']
assert len(sys.argv) in (1,2,4)
tasks=[int(sys.argv[1])] if len(sys.argv)>1 else [0,1,2]
with TemporaryDirectory() as tmp:
    exe=Path(tmp)/'replay'
    run([os.environ.get('CXX','g++'),'-std=c++17','-O3',P/'check.cpp','-o',exe],check=True)
    for h in tasks:
        assert h in range(3)
        rows=chart(h)
        assert sha256(''.join(rows).encode()).hexdigest()==DIGEST[h]
        lo,hi=map(int,sys.argv[2:]) if len(sys.argv)==4 else (0,len(rows))
        assert 0<=lo<hi<=len(rows)
        visited=0;peak=0
        for i in range(lo,hi,8):
            j=min(i+8,hi)
            result=run([exe],input=''.join(rows[i:j]),text=True,capture_output=True,check=True)
            lines=[s.split()for s in result.stderr.splitlines()]
            assert [int(x)for x,n,t in lines]==list(range(i,j))
            assert all(t=='CLOSED'and int(n)>=0 for x,n,t in lines)
            z=[int(n)for x,n,t in lines]
            assert result.stdout.split()==['PASS',str(j-i),str(sum(z)),str(max(z))]
            peak=max(peak,max(z));visited+=sum(z)
            print('checked',h,i,j,sum(z),max(z),flush=True)
        print('PASS range',h,lo,hi,'nodes',visited,'peak',peak,flush=True)
if tasks==[0,1,2]:print('PASS all 3003 records; no four concurrent axes without a red pair.')

