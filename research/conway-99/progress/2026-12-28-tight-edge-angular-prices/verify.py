import os, tempfile, subprocess, runpy, itertools, collections, hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
shapes=runpy.run_path(str(D/'layouts.py'))['shapes'];alt=runpy.run_path(str(D/'alternate.py'))['check']
profile=[(6,9,6,120,[120]),(7,8,2,30,[30]),(7,10,5,300,[120,60,120])]
expected=[(0,5,0,5,0,1,1,5,1),(5,)*9]
final10=[(0, 1, 0, 1, 5, 5, 0, 0, 5, 1, 5, 2), (0, 5, 5, 0, 1, 0, 1, 0, 1, 5, 5, 2), (2, 5, 0, 5, 5, 2, 1, 5, 5, 0, 1, 2), (2, 5, 2, 1, 5, 0, 5, 5, 0, 5, 1, 2), (2, 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 2)]
def main():
 total=0;rest=0
 with tempfile.TemporaryDirectory()as temp:
  exe=str(Path(temp)/'rk');subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(D/'rank.cpp'),'-o',exe],check=True)
  for m,r,x,num,ns in profile:
   raw,forms=shapes(m,r,x);assert raw==num and [m0 for f,m0 in forms]==ns
   for k,(F,size)in enumerate(forms):
    non=[(i,j)for i,j in itertools.combinations(range(r),2)if not set(F[i])&set(F[j])];N=4**len(non);inp=' '.join(map(str,[r]+[sum(1<<i for i in f)for f in F]))+'\n'
    p=subprocess.run([exe,'2'],input=inp,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,check=True);assert ('tested '+str(N))in p.stderr
    rows=[]
    for line in p.stdout.splitlines():
     sr,c,*w=map(int,line.split());assert sr==-1 and c==w.count(5)and len(w)==len(non);rows.append(tuple(w))
    assert sorted(rows)==(sorted(expected)if r==9 else sorted(final10) if (m,r,x,k)==(7,10,5,2)else[])
    alt(F,rows)
    survivors=[]
    for w in rows:
     work=[0]*r
     for (i,j),z in zip(non,w):
      ov=2-(-2 if z==5 else z);work[i]+=ov;work[j]+=ov
     if max(work)<=8:survivors.append(w)
    assert len(survivors)==int(r==9)
    if survivors:
     w=survivors[0];assert w.count(5)==3 and sum(2-(-2 if z==5 else z)for z in w)==21
    total+=N;rest+=len(survivors);print('profile',m,r,x,'orbit',k,'literal',size,'tables',N,'modular',len(rows),'hidden-compatible',len(survivors),flush=True)
 assert total==262144+256+16777216+4194304+16777216 and rest==1
 print('PASS each modular table plus independent Schur-domain complement;',total,'tables, exactly one surviving angular table, no graph constructed.')
if __name__=='__main__':main()
