from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from math import comb
from fractions import Fraction as Fr
import os,sys
def physical(n):
 S=495-14*n;Dstar=(Fr(S*S,11)-n*(135-4*n)+(n-25)*S)/4
 D=-(-Dstar.numerator//Dstar.denominator);D+=(S-D)%2
 B=n*(127-n)-2475+D; q,r=divmod(B,n)
 K=(n*comb(q,2)+q*r+comb(n,2)-1)//comb(n,2)
 print(n,S,D,B,K,3*n-78,flush=True)
 assert (D,B,K,3*n-78)=={27:(189,414,9,3),28:(159,456,10,6)}[n]
 return K,B
def main():
 n=int(sys.argv[1]) if len(sys.argv)>1 else 27
 K,B=physical(n);P=Path(__file__).resolve().parent
 with TemporaryDirectory()as t:
  e=Path(t)/"certificate"
  run([os.environ.get("CXX","c++"),"-std=c++17","-O3",str(P/"verify.cpp"),"-o",str(e)],check=True)
  exp={27:((393306,65145734,29915012,3698196),(166708,36455778,17790138,2443002)),28:((393306,25397040,3473438,121840),(166708,10246438,1959214,199076))}
  for a in (1,2):
   r=run([str(e),str(a),str(K),str(n),str(3*n-78),str(B)],check=True,capture_output=True,text=True)
   assert tuple(map(int,r.stdout.split()))==(a,10,*exp[n][a-1],0)
   print(r.stdout,flush=True,end="")
if __name__=="__main__":main()
