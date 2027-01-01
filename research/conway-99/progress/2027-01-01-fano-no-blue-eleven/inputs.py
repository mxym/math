from pathlib import Path
from fractions import Fraction as F
from symmetry import orbits
from genexact import inv
def prep(code,id,root):
 n=11;M=[[14*(i==j)for j in range(n)]for i in range(n)]
 for i in range(n):
  for j in range(i):M[i][j]=M[j][i]=ord(code[i*(i-1)//2+j])-67
 g=[[z//2 if abs(z)==4 else (0 if z==14 else z) for z in r]for r in M]
 K=[[F(70 if i==j else 7 if abs(M[i][j])==1 else 16,63)for j in range(n)]for i in range(n)]
 A=[[12*F(p==q)-F(12,11)+F(20,7)*(abs(g[p][q])==2) for q in range(n)]for p in range(n)]
 P,Q,H=map(inv,(M,K,A))
 S=1<<36
 p=root/str(id)
 p.with_suffix('.iv').write_text('\n'.join(' '.join(str(round(x*(S if ib else 1)))for r in ar for x in r)for ib,ar in enumerate((M,K,P,Q)))+'\n')
 sym,_=orbits(g);p.with_suffix('.sym').write_text('\n'.join(str(len(x))+' '+' '.join(map(str,x))for x in sym)+'\n');p.with_suffix('.plus').write_text(' '.join(str(round(x*S))for r in H for x in r))
 from localp import local
 ff=[]
 for k,(pairs,opts)in enumerate(local(M)):
  assert len(opts)==2 and opts[0]^opts[1]==(1<<len(pairs))-1
  if len(pairs)>1:
   for t,(j,l)in enumerate(pairs):ff.append(f'{k} {j} {l} {1 if(opts[0]>>t&1) else -1}')
 p.with_suffix('.local').write_text('\n'.join(ff)+'\n')
 return True
