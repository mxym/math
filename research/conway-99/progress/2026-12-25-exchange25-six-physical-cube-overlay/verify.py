"""Regenerate the 589 full physical templates; zero survivor required in every unrestricted root trace."""
from pathlib import Path
from collections import Counter
from frames import paired
import subprocess,tempfile
HERE=Path(__file__).resolve().parent
def main():
 boards=paired();assert len(boards)==589
 data='589\n'+''.join(' '.join(map(str,(i,*adj,sum(1<<j for j in R))))+'\n'for i,(adj,R)in enumerate(boards))
 with tempfile.TemporaryDirectory()as d:
  exe=Path(d)/'scan';subprocess.run(['c++','-std=c++17','-O3',str(HERE/'scan.cpp'),'-o',str(exe)],check=True)
  out=subprocess.run([str(exe),'0','589','0','3'],input=data,text=True,capture_output=True,check=True)
 rows=[list(map(int,r.split()))for r in out.stdout.splitlines()]
 need={(i,k,j)for i in range(589)for k in range(4)for j in range(8)if j.bit_count()==3-k}
 assert len(need)==len(rows)==4712 and set(tuple(r[:3])for r in rows)==need
 totals={k:tuple(sum(r[j]for r in rows if r[1]==k)for j in(3,4,5))for k in range(4)}
 assert all(r[5:]==[0,-1] for r in rows)
 assert totals=={0:(0,0,0),1:(27019294,0,0),2:(1385751,3987,0),3:(658,2,0)}
 print('PASS complete unconditional overlap test on all 589 x 589 cores, all 48 labelings of the second, 4712 first-core strata:',totals)
if __name__=='__main__':main()
