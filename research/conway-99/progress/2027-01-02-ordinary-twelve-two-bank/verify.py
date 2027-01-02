import sys,hashlib,subprocess,tempfile,argparse
from pathlib import Path
H=Path(__file__).resolve().parent;sys.path.insert(0,str(H));import bank
from bank import setup,verify
from autos import autom
def main():
 assert __debug__;p=argparse.ArgumentParser()
 p.add_argument('--gram',type=Path,default=H.parent/'2027-01-02-ordinary-twelve-endpoint'/'gram.cpp');p.add_argument('--input',type=Path,default=H.parent/'2027-01-02-ordinary-twelve-endpoint-seventeen'/'input.txt');a=p.parse_args()
 sha=lambda b:hashlib.sha256(b).hexdigest();s=a.input.read_bytes()
 assert sha(s)=='38960804bf1056f6360c6c4ae12b5371019afd606034fc7c2190bc66b1d9c7ab' and sha(a.gram.read_bytes())=='d8fe1582263167519f1e38ce52c588abcf98eea29bd79cc69062d2f98b98ff7b'
 with tempfile.TemporaryDirectory()as td:
  d=Path(td);exe=d/'gram'
  subprocess.run(['c++','-O2','-std=c++17',str(a.gram.resolve()),'-o',str(exe)],check=True);g=subprocess.run([exe,'12','1'],input=s,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True).stdout
  assert sha(g)=='37f527c87cf9e53bd6cb39817b655987be7a11ace9b7273d2c2d9b4e2bc05831'
  (d/'mats.txt').write_bytes(g);(d/'input.txt').write_bytes(s);bank.D=d
  for i in (5,28):verify(i,H/f'price{i}.json')
  for a,b in ((5,6),(28,29),(28,30)):
   f=next(autom(a,b));S,G=setup(a);T,K=setup(b)
   assert sorted(f[:12])==list(range(12))and sorted(f[12:])==list(range(12,24))
   assert all(G[i][j]==K[f[i]][f[j]]for i in range(12)for j in range(12))
   assert all(((S[i]>>j)&1)==((T[f[i]]>>(f[12+j]-12))&1)for i in range(12)for j in range(12))
 print('PASS 22,803 and 21,903 integer columns, 5 labelled records in 2 orbits')
if __name__=='__main__':main()
