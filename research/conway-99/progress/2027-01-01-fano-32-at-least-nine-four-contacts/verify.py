from pathlib import Path
from math import comb
from fractions import Fraction as Fr
from subprocess import run
from tempfile import TemporaryDirectory
import os,sys
def blue(n,h):
 s=495-14*n;f=h+(Fr(s*s,11)-n*(135-4*n)+(n-25)*s)/4
 d=-(-f.numerator//f.denominator);d+=(s-d)%2
 return n*(127-n)-2475+d-6*h
def arithmetic():
 assert (blue(25,1),blue(24,0))==(330,298)
 h=8;D=78+h;D+=1-D%2;B=565+D-6*h;q,r=divmod(B,32);tot=32*comb(q,2)+r*q
 tar=lambda d:comb(10+d,2)-d
 assert (B,tot,8*tar(7)-4*(tar(7)-tar(6)),8*tar(7)-3*(tar(7)-tar(5)))==(604,5400,972,945)
 assert tot-972==4428>9*(496-h)
 print('strong and weak subset budgets 330/298; pure total at least 4428 > 4392',flush=True)
def main():
 arithmetic()
 if sys.argv[1:]==['--arithmetic']:return
 P=Path(__file__).resolve().parent
 with TemporaryDirectory()as t:
  exe=Path(t)/'verifier'
  run([os.environ.get('CXX','c++'),'-std=c++17','-O3',str(P/'verify.cpp'),'-o',str(exe)],check=True)
  for a,n,m,B,expect in ((4,25,10,330,(8,500324,31208094,12285258,1528818,0)),(1,24,10,298,(10,393306,25397040,8168274,831210,1260)),(2,24,10,298,(10,166708,10246438,4706438,530690,95864))):
   r=run([str(exe),*map(str,(a,10,n,m,B))],capture_output=True,text=True,check=True)
   assert tuple(map(int,r.stdout.split()))==(a,*expect,0,0)
   print(r.stdout.strip(),flush=True)
if __name__=='__main__':main()
