"""Zhang, Yongxian. Complete exact finite checker; no optimizer or numerical package."""
from pathlib import Path
import argparse,sys,subprocess,tempfile,itertools,json,math
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P))
from frames import gramframes
def main():
 if not __debug__:raise RuntimeError('run with assertions')
 p=argparse.ArgumentParser();p.add_argument('--rank',type=int,choices=range(1,9));args=p.parse_args()
 cntall=[];mins=10**200;ngaps=0;nc=0;ncols=0
 with tempfile.TemporaryDirectory()as folder:
  exe=Path(folder)/'sites';subprocess.run(['c++','-std=c++17','-O2','-fno-inline',str(P/'sites.cpp'),'-o',str(exe)],check=True)
  for r in range(1,9):
   if args.rank and r!=args.rank:continue
   fr=gramframes(r);assert len(fr)==(1,5,13,52,85,35,31,1)[r-1];cases={}
   if r>=5:
    cases={tuple(x['frame']):x['price'] for x in json.loads((P/f'prices-{r}.json').read_text())};assert sorted(cases)==fr
   counts=[0,0];nrows=0;maxcen=0
   for frame in fr:
    raw=subprocess.run([str(exe),str(int(r<=4))],input=(' '.join(map(str,frame))+'\n').encode(),capture_output=True,check=True).stdout
    rows=[tuple(map(int,s.split()))for s in raw.splitlines()];assert len(rows)==len(set(rows))
    centers=[i for i,(m,n,*_)in enumerate(rows)if m==3 and n==3];assert all(rows[i][4]==0 for i in centers);maxcen=max(maxcen,len(centers))
    if r<=4 or cases[frame][0]=='count':assert 6*len(centers)<37;counts[0]+=1;continue
    cert=cases[frame];assert cert[0]=='all';vec=cert[1];assert all(type(x)is int for x in vec)
    sg=[(-1 if a&1 else 1,-1 if a&2 else 1)for a in frame[1:1+r]];edges=[(i,j)for i in range(r)for j in range(i+1)]
    G=[[212*int(i==j)for j in range(r)]for i in range(r)];at=1+r
    for i in range(r):
     for j in range(i):G[i][j]=G[j][i]=frame[at];at+=1
    eq=[99,288,288,900,900,0,0,0]+[22]*r+[108*a for a,b in sg]+[108*b for a,b in sg]
    for i,j in edges:
     a,b=sg[i];c,d=sg[j];x=3150*G[i][j]+247500+656100*(a*c+b*d);assert x%50625==0;eq+=[x//50625]
    ub=[3,3,3,3,1,1,1,1,-37]+[6]*len(centers)
    assert len(vec)==len(eq)+len(ub) and min(vec[len(eq):])>=0
    dot=lambda x,y:sum(a*b for a,b in zip(x,y,strict=True));gap=-dot(vec,eq+ub);assert gap>0
    if centers:cd={a:i for i,a in enumerate(centers)}
    for k,(m,n,e,f,rem,*v)in enumerate(rows):
     s=e*m;t=f*n;H=[50+27*(a*s+b*t)-z for (a,b),z in zip(sg,v,strict=True)];assert all(w%225==0 for w in H);H=[w//225 for w in H]
     C=[1,m,n,m*m,n*n,s,t,s*t]+H+[s*w for w in H]+[t*w for w in H]+[H[i]*H[j] for i,j in edges]+[e,-e,f,-f,int(m==0),int(n==0),int(m==6),int(n==6),-int(m==n==3)]
     val=dot(C,vec[:len(C)])+(vec[len(C)+cd[k]]if m==n==3 else 0);assert val>=0
    counts[1]+=1;mins=min(mins,gap);nrows+=len(rows)
   ngaps+=counts[1];nc+=counts[0];ncols+=nrows;cntall.append(len(fr))
   print('dimension',r,'frames',len(fr),'short counts / integer prices',*counts,'priced columns',nrows,'largest central spectrum',maxcen,flush=True)
 print('PASS',sum(cntall),'Gram bases;',nc,'count exclusions;',ngaps,'integer prices;',ncols,'priced site columns; minimum gap',mins if ngaps else 'n/a',flush=True)
if __name__=='__main__':main()
