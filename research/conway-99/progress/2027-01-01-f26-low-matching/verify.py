"""Reuse the published vertex/colour brancher without any altered source."""
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from math import comb
import sys
def beta(t,n):
 a,b=divmod(t,n);return n*comb(a,2)+a*b
assert beta(360,25)==2415 and 2415>8*comb(25,2)
assert 26*15==390 and 390-2*(390//26)==360
assert 24*15+2*14-2*14==360
expected={1:[1,10,393306,65145734,39482132,132140,0],2:[2,10,166708,36455778,23124698,166780,0]}
with TemporaryDirectory()as w:
 e=Path(w)/'verify';run(['c++','-O3','-std=c++17',str(Path(sys.argv[1]).resolve()/'verify.cpp'),'-o',str(e)],check=True)
 for a in (1,2):
  r=run([str(e),str(a),'9','25','14','360'],text=True,capture_output=True,check=True)
  vals=list(map(int,r.stdout.split()));assert vals==expected[a];print('PASS',*vals,flush=True)
