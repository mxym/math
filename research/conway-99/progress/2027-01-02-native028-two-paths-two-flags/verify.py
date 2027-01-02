"""Zhang, Yongxian. Exact two-path c=1 check at the 749 boundary."""
from pathlib import Path
import hashlib, os, runpy, subprocess, sys, tempfile
if not __debug__:
    raise RuntimeError("run with assertions enabled")
here=Path(__file__).resolve().parent
up=Path(sys.argv[1]) if len(sys.argv)>1 else here.parent/'2027-01-02-native028-forced-double-grid'
generator=up/'strips2.py'
assert hashlib.sha256(generator.read_bytes()).hexdigest()=='4bd0d16c56440273e29914d96061ac70c212ed6f7e2c5019cef7b93ac2ec4557'
s=runpy.run_path(str(generator))
cases={(e,d,c) for e in range(2,6) for d in range(1,e+1) for c in range(2*e+1)
       if (e,d)!=(5,1) and 2*e-2-2*d-c==3}
assert cases=={(4,1,1),(5,2,1)}
with tempfile.TemporaryDirectory() as td:
    exe=str(Path(td)/'exception')
    subprocess.run([os.environ.get('CXX','c++'),'-O2','-std=c++17',str(here/'exception.cpp'),'-o',exe],check=True)
    for e,d,c in sorted(cases):
        n0,n1,norm,njoin,ncore={4:(26,36,10,9,28),5:(28,80,142,94,160)}[e]
        strips=s['strips'](e)
        joined,marks=s['go'](e,d,strips)
        assert (len(strips),sum(map(len,strips.values())),marks['norm'],len(joined))==(n0,n1,norm,njoin)
        rows=[]
        for tag,(a,b,i,dt) in enumerate(joined):
            assert len(a[2])==len(b[2])==2*e-1
            rows.append(' '.join(map(str,(tag,i,dt,*a[2],*b[2]))))
        source=f'{njoin} {e} {d}\n'+'\n'.join(rows)+'\n'
        ans=subprocess.run([exe],input=source,text=True,capture_output=True,check=True)
        out=ans.stdout.splitlines()
        assert len(out)==njoin
        core=0
        for tag,line in enumerate(out):
            k,x,n,left,both=line.split()
            assert k=='TAG' and int(x)==tag and int(n)>=0 and left==both=='0'
            core+=int(n)
        assert core==ncore
        print(e,d,c,'strips',njoin,'cores',core,'surviving first-deck records',0)
print('PASS both two-path cases, h <= 2')
