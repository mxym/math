"""Reprice the two boundary cells and check the finite arithmetic of the star argument."""
from pathlib import Path
from hashlib import sha256
import sys, subprocess, tempfile
if not __debug__:
    raise RuntimeError("enable assertions")
here=Path(__file__).resolve().parent
src=here.parent/'2027-01-02-native339-multimark-windows'
if len(sys.argv)>2:
    src=Path(sys.argv[2]).resolve()
assert len(sys.argv) in (2,3)
names=['generate.py','sweep.cpp','verify.py',*(f.name for f in src.glob('p*.json'))]
fingerprint=''.join(f'{sha256((src/f).read_bytes()).hexdigest()}  {f}\n' for f in sorted(names))
assert sha256(fingerprint.encode()).hexdigest()=='e8fef60521cbda36243b943d58b45ee555a1d8e5427fcc506611e4f1cecb8d1f'
def call(*cmd):
    return subprocess.run(cmd,check=True,text=True,capture_output=True)
# The original prices and the earlier inventory inequalities are those of the linked theorem.
z=call(sys.executable,'-IB',src/'verify.py',Path(sys.argv[1]).resolve())
assert z.stdout.splitlines()[-1]=='PASS 213 signed terms'
for d in range(7):
    bound=min(i*(d-i)-min(i,d-i) for i in range(4) if 0<=d-i<=3)
    assert bound==2*max(0,d-3)
for s in range(14,21):
    low=2*max(0,(4*s+8)//9-6)
    assert 4*s-52-6*low<0
assert (8*9-2)//3+8**2//4<40
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp)
    call(sys.executable,'-IB',src/'generate.py',t/'coeff.inc')
    (t/'sweep.cpp').write_bytes((src/'sweep.cpp').read_bytes())
    call('g++','-std=c++17','-O3',t/'sweep.cpp','-o',t/'sweep')
    for f,n,o,r,want in [(4,701,261158,208631,[(0,9,0,20)]),(8,691,182697,147340,[(0,7,1,20),(0,8,0,20)])]:
        q=call(t/'sweep',str(f),str(n),str(n+1),'all')
        got=[]
        for line in q.stdout.splitlines():
            tag,fs,ns,U,D,d,Q,h,g1,g2,g3,I,K,B,M=line.split()
            assert tag=='cell' and (int(fs),int(ns))==(f,n) and int(h)==0
            got.append((int(Q),int(g1),int(g2)+int(g3),int(B)))
        assert sorted(got)==want
        assert q.stderr.strip()==f'check {f} {n} original:{o} after:{r} retained:{len(want)}'
        print(f,n,o,r,sorted(got),flush=True)
print('PASS: every surviving tuple needs twenty but has at most nineteen five-mates')
