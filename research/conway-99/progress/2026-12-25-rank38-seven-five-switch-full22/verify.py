"""Independent full-22 price extension of the previously published five-switch oracle."""
from pathlib import Path
from hashlib import sha256
from importlib.util import module_from_spec,spec_from_file_location
from subprocess import run
from tempfile import TemporaryDirectory
from collections import Counter
from math import comb
from itertools import product
import sys
assert __debug__
p=Path(sys.argv[4])
def src(n,sha):
 s=(p/n).read_bytes();assert sha256(s).hexdigest()==sha;return s.decode()
src('verify.py','bc9fd48ec63833226670ad0a5c773298df7d9abc69ac4e61d84b48bf7bda068b')
ss=spec_from_file_location('five',p/'verify.py');f=module_from_spec(ss);ss.loader.exec_module(f)
s=src('batches.cpp','6120871edc1c5b724237b4a6cc20f0fb146f3956f10c107227329c56e9c23c06')
def replace(a,b):
 global s
 assert s.count(a)==1;s=s.replace(a,b)
replace('r<=7 || ','')
replace('lim==38 && upper==47 && num==10','lim==39 && upper==47 && num==15')
def charts():
 fr=f.fr;fb,pr=fr.fb,fr.pr;t,mu=17,39
 assert pr.Tu(t,3)>mu
 a=list(fr.cases4(t,mu));assert len(a)==11 and not any(c for d,p,c,h in a)
 assert sum(fr.four_rows(t,mu,d,p,h)for d,p,c,h in a)==2030
 b=list(fb.cases(t,mu));assert len(b)==21 and sum(fb.enumeration(t,mu,*r)for r in b)==1850
 vs=fb.six(t,mu);assert max(h for n,h,k in vs)<=1
 digs=[y for y in product(range(7),repeat=6)if sum(x*x for x in y)%7==4 and sum(x>0 for x in y)>1]
 out=set()
 for ns,off,co in vs:
  for ng in product(*(range(n//2+1)for n in ns)):
   cost=sum(n*(n-1)+3*j*(n-j)for n,j in zip(ns,ng))
   if cost>mu or any(ns[i]==ns[i+1]and ng[i]<ng[i+1]for i in range(5)):continue
   for y in digs if off else [(0,)*6]:
    if cost+sum((n-j)*d+j*(-d%7)for n,j,d in zip(ns,ng,y))>mu:continue
    out.add((off,tuple(sorted((n-j,j,min(d,-d%7)if n==2*j else d)for n,j,d in zip(ns,ng,y)))))
 assert len(out)==15
 return ['16 17 5 203 39 47 15']+[' '.join(map(str,(off,*(i for triple in z for i in triple))))for off,z in sorted(out)]
replace('long long totals','vector<A>original; long long totals')
replace('w0=(w0-2*t)/2;assert','w0=(w0-2*t)/2;original.clear();for(int i=0;i<n;i++)for(int j=0;j<ng[i];j++)original.push_back(X[i]);assert')
replace('totals[total][native][parallel]++;','''auto all22=original;for(int j=0;j<s;j++)all22.push_back(v[j][sel[j]].v);assert(all22.size()==22);int L=0;
for(int j=0;j<22;j++)for(int i=0;i<j;i++)L+=W(all22[i],all22[j]);
for(int j=0;j<s;j++)L+=(v[j][sel[j]].r-19)-W(u[j],v[j][sel[j]].v);
int n7=0;for(int j=0;j<s;j++)n7+=v[j][sel[j]].r==7;assert(n7==0);cout<<"full "<<total<<" "<<native<<" "<<L<<endl;
totals[total][native][parallel]++;''')
with TemporaryDirectory() as td:
 path=Path(td);(path/'full.cpp').write_text(s);exe=path/'full'
 run(['c++','-O3','-std=c++17',str(path/'full.cpp'),'-o',str(exe)],check=True)
 out=run([str(exe)],input='\n'.join(charts())+'\n',text=True,capture_output=True,check=True).stdout.splitlines()
full=Counter(tuple(map(int,x.split()[1:]))for x in out if x.startswith('full '))
want={(196,3):{23:1,25:1,29:1},(198,5):{25:2,27:3,29:2,31:3,33:1,35:1},(200,4):{24:1,26:1,27:2,28:1,29:2,30:1,33:2},(202,0):{35:1},(202,1):{21:1,23:1},(203,4):{32:13,34:24,36:8,38:5}}
assert full==Counter({(v,n,L):c for (v,n),ls in want.items()for L,c in ls.items()})
assert sum(full.values())==78 and min(t[2]for t in full)==21 and all(t[2]>=21 for t in full)
assert out[-1]=='PASS mode 16, 15 native mother frames, 868 switching patterns, 495 retained, 6365 exact branch nodes.'
for b,ans in [(96443,28140),(97054,28980)]:
 assert (11*b-201*4158+7)//8==ans
print('PASS 78/78 complete twenty-two-source leaf lower budgets 21..38 exceed physical maximum 20. Five switches impossible even allowing one seven and/or long switches. Global seven-marker actual short count >=28140 / 28980.')
