"""Exhaust the two square-pack orbits with all signed products. Only Python's standard library and C++17."""
from pathlib import Path
from tempfile import TemporaryDirectory
import sys,subprocess
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P))
from charts import charts,load,coverage
from forms import allforms,mm
def run():
 book=load(Path(sys.argv[1]).resolve()/'boards.py')
 assert coverage(book)==[84,21]
 V=range(14);A=lambda i,j:book.bb(i+1,j+1)
 G=[[27*(i==j)+1-9*A(i,j)for j in V]for i in V]
 H=[[44*(i==j)-2+11*A(i,j)for j in V]for i in V]
 I0=[[19+105*(i==j)if(i<7)==(j<7)else 9+35*A(i,j)for j in V]for i in V]
 I1=[[10649 if i==j else -1111 if(i<7)==(j<7)else 2189-2940*A(i,j)for j in V]for i in V]
 assert mm(G,I0)==[[2205*(i==j)for j in V]for i in V]
 assert mm(H,I1)==[[32340*(14*(i==j)-(1 if(i<7)==(j<7)else -1))for j in V]for i in V]
 before=allforms(book);assert len(before)==len(set(before))==141
 jobs={(u,w):(c,int(n))for u,w,c,n in (r.split()for r in (P/'pivots.txt').read_text().splitlines())}
 assert len(jobs)==139 and set(jobs)=={(u,w) for u,w in before if any(x in 'cd'for x in w)}
 assert sorted((u,w)for u,w in before if (u,w)not in jobs)==[('m','abbbba'),('p','bbaaaa')] # prior two all-red cases
 totals=[0]*5
 with TemporaryDirectory()as td:
  t=Path(td);e=t/'checker';raw=t/'physical';zero=t/'empty-price';zero.write_text('0 0\n')
  subprocess.run(['c++','-std=c++17','-O3',P/'core.cpp','-o',e],check=True)
  for (u,w),(c,n) in sorted(jobs.items()):
   assert charts(book,f'{u}:{w}:{c}',raw)==n
   cert=P/(u+'-'+w+'.txt')
   out=subprocess.run([e,raw,cert if cert.is_file() else zero],text=True,capture_output=True,check=True).stdout
   aa,bb=out.strip().split(' | ');x=aa.split();assert x[:2]==['PASS',str(n)];L=dict(zip(x[2::2],map(int,x[3::2])));assert sum(L.values())==n
   a,_,b,_,k,_,_,gap=bb.split();print('checked',u,w,aa,bb,flush=True)
   if cert.is_file():assert int(gap)>0 and 'priced'in L
   for i,v in enumerate((n,L.get('priced',0),int(a),int(b),int(k))):totals[i]+=v
 assert totals[:3]==[38048,760,205]
 print('PASS 105 square packs; 153 signed types => 141, two cited plus 139 replayed',*totals,flush=True)
if __name__=='__main__':run()
