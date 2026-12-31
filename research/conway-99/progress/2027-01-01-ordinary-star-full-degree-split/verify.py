from pathlib import Path
import json,runpy
p=Path(__file__).resolve().parent
make=runpy.run_path(str(p/'core.py'))['population']
expected=[(12,5,23,35,139),(12,5,22,33,14877),(12,5,22,34,132),(11,4,19,31,2211),(11,5,18,31,2593),(11,4,18,30,95)]
for k,j,m,s,bound in expected:
 prefix=f'{k}-{j}-{m}-{s}';rows=json.loads((p/(prefix+'.json')).read_text());cover=set();terms=0;C=0;minimum=10**12
 needed={(k-h,h)for h in range(k+1)if 2*(k-h)+7*h<=2*s<=6*(k-h)+(k-1)*h}
 for N,z,price in rows:
  N=tuple(N);assert N in needed and N not in cover;cover.add(N)
  cols,labels,rhs,ine=make(k,j,m,s,(7,),N);w=[0]*len(rhs)
  for i,a in price:assert 0<=i<len(w)and w[i]==0 and a;w[i]=a
  assert all(w[i]<=0 for i in ine);terms+=len(price);C+=len(cols);Q=1000000
  eps=max(0,max((sum(w[i]*a for i,a in col)-Q*cost for col,cost in cols),default=0))
  v=sum(a*b for a,b in zip(w,rhs))-eps*(k+k*(k-1)//2)
  assert -((-v)//Q)==z
  minimum=min(minimum,z)
 assert cover==needed and minimum==bound
 print(prefix,'branches',len(cover),'columns',C,'integer coefficients',terms,'P>=',minimum,'IMPOSSIBLE' if minimum>m*(m-1)//2 else 'OK')
print('PASS complete degree split')
