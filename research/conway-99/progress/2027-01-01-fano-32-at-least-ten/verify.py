"""Exact replay of two-anchor domains at h=9; see README.md."""
import os
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from fractions import Fraction
import sys
if not __debug__:raise RuntimeError("enable assertions")
P=Path(__file__).resolve().parent
def required(n,h):
 s=495-14*n;f=h+(Fraction(s*s,11)-n*(135-4*n)+(n-25)*s)/4
 d=-(-f.numerator//f.denominator);d+=(s-d)%2
 return n*(127-n)-2475+d-6*h

def main():
 run([sys.executable,"-IB",str(P/'counts.py')],check=True)
 with TemporaryDirectory() as td:
  flags=[os.getenv('CXX','c++'),'-O3','-std=c++17']
  if os.getenv("NATIVE")=="1":flags.append('-march=native')
  for name in ['weak','extension']:
   run(flags+[str(P/(name+'.cpp')),'-o',str(Path(td)/name)],check=True)
  k=run([str(Path(td)/'weak'),'4','19'],stdout=-1,text=True,check=True).stdout.strip()
  assert k=='census 4 19 10 10 7182 49582 nodes 4973854 survivors 0',k
  print(k,flush=True)
  for a,n,b,expected in (
     (4,24,294,(8,500324,31208094,14818910,4183638,0)),
     (2,23,264,(10,166708,10246438,5415198,1156374,36822048)),
     (1,23,264,(10,393306,25397040,9868842,2145134,34128))):
   assert b==required(n,int(a==4))
   out=run([str(Path(td)/'extension'),str(a),'10',str(n),'9',str(b)],stdout=-1,text=True,check=True).stdout.strip()
   assert tuple(map(int,out.split()))==(a,*expected,0,0,0),out
   print(out,flush=True)
 print("PASS: no 32-axis system with nine strong contacts.")
if __name__=='__main__':main()

