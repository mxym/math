from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from math import comb
import os
def physical_counts():
 for h in range(6):
  D=78+h;D+=1-D%2
  q,r=divmod(565+D-6*h,32)
  raw=32*comb(q,2)+r*q
  cap=10+h
  left=raw-h*comb(cap+1,2)
  print('h,D,both-neighbour sum,after deletions,ten per eligible anchor:',h,D,raw,left,10*(496-h),flush=True)
  assert left>10*(496-h)
def main():
 physical_counts()
 P=Path(__file__).resolve().parent
 with TemporaryDirectory()as t:
  e=Path(t)/'verify'
  run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(P/'verify.cpp'),'-o',str(e)],check=True)
  for a in (1,2,4):run([str(e),str(a)],check=True)
if __name__=='__main__':main()
