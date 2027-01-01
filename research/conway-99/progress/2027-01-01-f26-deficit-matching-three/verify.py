"""Exact population and unchanged signed two-anchor enumeration, no search ledger."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from math import comb
import sys
def beta(t,n):
 q,r=divmod(t,n);return n*comb(q,2)+q*r
assert sorted((a,b,z) for a in range(8,33,2) for b in range(17) for z in range(9)
              if a+b<=11 and a+2*b+4*z==32)==[(8,0,6),(8,2,5),(10,1,5)]
for a,b,z in ((8,2,5),(10,1,5)):assert 4*(a+b)+8*(z%2)>44
assert 52-4*5==4*8
cases=sorted((b,z,t,eb) for b in range(17) for z in range(9) if b+2*z==16
             for t in range(z%2,z+1,2) for eb in range(comb(b,2)+1) if b+eb+2*t==11)
assert all(b<=8 for b,z,t,eb in cases)
assert min(346-12+2*b+12*z for b,z,t,eb in cases)==398
assert 398-4*14==342 and beta(342,24)==2268>8*comb(24,2)
print('PASS station populations',cases,flush=True)
expected={1:[1,10,393306,65145734,44202662,365906,0],2:[2,10,166708,36455778,25677070,350980,0]}
with TemporaryDirectory() as w:
 e=Path(w)/'verify'
 run(['c++','-O3','-std=c++17',str(Path(sys.argv[1]).resolve()/'verify.cpp'),'-o',str(e)],check=True)
 for a in (1,2):
  r=run([str(e),str(a),'9','24','13','342'],text=True,capture_output=True,check=True)
  vals=list(map(int,r.stdout.split()));assert vals==expected[a]
  print('PASS',*vals,flush=True)
