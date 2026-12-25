from itertools import product,permutations
from functools import lru_cache
from math import comb
from pathlib import Path
from hashlib import sha256
from tempfile import TemporaryDirectory
from importlib.util import spec_from_file_location,module_from_spec
from subprocess import run
import sys
assert __debug__
base=Path(sys.argv[3])
assert sha256((base/'frames.py').read_bytes()).hexdigest()=='8f0023f93c41be5f71bef68ec13f4db0b6925922091ed364a35aa153adf226de'
sp=spec_from_file_location('frame',base/'frames.py');fr=module_from_spec(sp);sp.loader.exec_module(fr)
import inspect
fb=fr.fb;ss=inspect.getsource(fb.enumeration).replace('def enumeration','def all5').replace('co=[u[0]','ans=set();hist=[];co=[u[0]').replace('if c+h==0:return True','''if c+h==0:
   ans.add(tuple(sorted(tuple(P[i][2]) for i in hist)));return False''').replace('cnt[i]+=1;found=dfs','hist.append(i);cnt[i]+=1;found=dfs').replace('cnt[i]-=1\n','cnt[i]-=1;hist.pop()\n').replace('return nodes','return ans,nodes')
g=dict(fb.__dict__);exec(ss,g);all5=g['all5']
def frames5():
 outs=set();stats=[]
 for r in fb.cases(15,31):
  d,c,h=r;ans,nodes=all5(15,31,d,c,h);stats.append((r,nodes,len(ans)))
  for a in ans:
   L=list(a)
   for i,m in enumerate(d):
    x=tuple(2*int(j==i)for j in range(6));L += [x]*(1+m)
   L=tuple(sorted(L)); assert len(L)==15
   # Keep minimum image among sign-permutation coordinates preserving these five oriented frame anchors. More aggressive charts may coincide but need not be quotiented.
   O=[]
   for perm in permutations(range(5)):
    if tuple(d[j]for j in perm)!=d:continue
    for flip in (1,6):O.append(tuple(sorted(tuple(x[j]for j in perm)+(x[5]*flip%7,)for x in L)))
   outs.add(min(O))
 assert len(outs)==7 and sorted(v for r,n,v in stats if v)==[1,1,1,2,3,8] and len(stats)==33
 return sorted(outs)

def charts6():
 fb=fr.fb
 six=fb.six(15,31);assert [(ns,h,c)for ns,h,c in six if h>1]==[]
 digs=[y for y in product(range(7),repeat=6)if sum(x*x for x in y)%7==4 and sum(x>0 for x in y)>1]
 out=set()
 for ns,off,c in six:
  if off>1:continue
  for ng in product(*(range(n//2+1)for n in ns)):
   co=sum(n*(n-1)+3*j*(n-j)for n,j in zip(ns,ng))
   if co>31 or any(ns[i]==ns[i+1]and ng[i]<ng[i+1]for i in range(5)):continue
   for y in digs if off else [(0,)*6]:
    if co+sum((n-j)*d+j*(-d%7)for n,j,d in zip(ns,ng,y))>31:continue
    out.add((off,tuple(sorted((n-j,j,min(d,-d%7)if n==2*j else d)for n,j,d in zip(ns,ng,y)))))
 assert len(out)==33
 G=[]
 for off,rows in sorted(out):
  L=[]
  for j,(a,b,d)in enumerate(rows):
   L += [tuple(2*int(i==j)for i in range(6))]*a + [tuple(5*int(i==j)for i in range(6))]*b
  if off:L.append(tuple(d for a,b,d in rows))
  assert len(L)==15;G.append(tuple(sorted(L)))
 return G

def main():
 assert fr.pr.Tu(15,3)==30
 a=list(fr.cases4(15,31));assert len(a)==19 and not any(c for d,p,c,h in a)
 assert sum(fr.four_rows(15,31,d,p,h)for d,p,c,h in a)==8413
 C=charts6()+frames5();assert len(C)==40
 data='\n'.join(' '.join(str(x)for u in row for x in u)for row in C)
 with TemporaryDirectory()as tmp:
  exe=Path(tmp)/'face';run(['c++','-std=c++17','-O3',str(Path(__file__).with_name('faces.cpp')),'-o',str(exe)],check=True)
  for k in range(1,5):
   inp=f'16 15 {k} 128 31 {fr.pr.L(15)} {len(C)}\n'+data+'\n'
   out=run([str(exe)],input=inp,text=True,capture_output=True,check=True).stdout.splitlines()
   sc={(int(L[1]),int(L[2]),int(L[3])):int(L[5]) for L in map(str.split,out) if L[0]=='r7/r8/r9'}
   print(k,sc,out[-1],flush=True)
   if k==1:assert sc=={(0,0,1):108,(0,1,0):106,(1,0,0):118}
   if k==2:assert sc=={(0,0,2):115,(0,1,1):113,(0,2,0):114,(1,1,0):128}
   if k==3:assert min(z for (n7,n8,n9),z in sc.items()if n7==0)>=118
   if k==4:assert min(z for (n7,n8,n9),z in sc.items()if n7==0)>=124
 from itertools import combinations_with_replacement as cm
 for rs in cm(range(7,11),14):
  n7=rs.count(7);cheap=rs.count(8)+rs.count(9)
  floor=129 if n7>=2 else 118 if n7==1 or cheap>=3 else 96
  assert floor+sum(rs)>226
 for rs in cm(range(7,11),13):
  n7=rs.count(7);cheap=rs.count(8)+rs.count(9)
  if n7>=7:continue
  floor=129 if n7>=2 else 128 if n7==1 and cheap else 118 if n7 else 124 if cheap>=4 else 106 if cheap else 96
  assert floor+sum(rs)>226 or rs==(10,)*13
 eq=[[],[]]
 for t in range(19):
  cap={18:1,17:4,16:9,15:13}.get(t,t)
  for k in range(min(t,cap)+1):
   s=3*k-4*(t+k)+73;assert s>=0
   if s<=1:eq[s].append((t,k))
 assert eq==[[(15,13),(16,9),(18,1)],[(15,12),(16,8),(17,4),(18,0)]]
 assert 73*4158==303534
 print('PASS entire rank38: 15 groups <=13 switches; previous exceptional m29/m30 matching fibers eliminated. 3N>=4B-303534 with no I7 or palette hypothesis.')
if __name__=='__main__':main()
