from pathlib import Path
import tempfile,subprocess,os
def main():
 d=Path(__file__).resolve().parent;B=list(map(int,(d/'example.txt').read_text().split()))
 assert len(B)==30 and all(0<=s<1<<30 for s in B)
 with tempfile.TemporaryDirectory()as tmp:
  out=Path(tmp)/'late'
  subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(d/'late.cpp'),'-o',str(out)],check=True)
  q=subprocess.run([str(out)],text=True,input='B '+' '.join(map(str,B))+'\n',capture_output=True,check=True)
 a=list(map(int,q.stdout.split()));assert a[:5]==[17,25,276,1518,0]
 rows=list(zip(a[6::3],a[7::3],a[8::3]));assert len(rows)==a[5] and sum(v for _,_,v in rows)==1518
 assert all(k>=-2 and s in (-2,-1,0,1,2,5) for k,s,v in rows)
 print('PASS one difficult e=3 mother: all',a[3],'physical 42-site extensions eliminated, none open.',rows)
if __name__=='__main__':main()

