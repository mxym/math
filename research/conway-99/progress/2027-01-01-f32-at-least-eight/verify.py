from pathlib import Path
from fractions import Fraction as Fr
from math import comb
from tempfile import TemporaryDirectory
from subprocess import run
import os,sys
def bound(n,h):
 s=495-14*n
 ds=h+(Fr(s*s,11)-n*(135-4*n)+(n-25)*s)/4
 d=-(-ds.numerator//ds.denominator);d+=(s-d)%2
 return n*(127-n)-2475+d-6*h
def arithmetic():
 assert bound(26,1)==368 and bound(25,0)==336
 for h,B,tot in ((6,612,4918),(7,608,4632)):
  assert B==bound(32,h)
  q,r=divmod(B,32);assert tot==32*comb(q,2)+r*q-h*comb(h+9,2)>9*(496-h)
 print('26/1 and 25/0 degree sums 368/336; h6/7 retained common totals 4918/4632',flush=True)
def main():
 arithmetic()
 if sys.argv[1:]==['--arithmetic']:return
 P=Path(__file__).resolve().parent
 with TemporaryDirectory()as t:
  exe=Path(t)/'verifier'
  run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(P/'verify.cpp'),'-o',str(exe)],check=True)
  for a,K,n,m,B,expect in ((4,10,26,11,368,(8,500324,31208094,9990198,442872)),
    (1,10,25,11,336,(10,393306,25397040,6653342,274268)),
    (2,10,25,11,336,(10,166708,10246438,3771558,304786))):
   r=run([str(exe),*map(str,(a,K,n,m,B))],capture_output=True,text=True,check=True)
   assert tuple(map(int,r.stdout.split()))==(a,*expect,0)
   print(r.stdout.strip(),flush=True)
if __name__=='__main__':main()
