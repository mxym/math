import subprocess as sp,sys,tempfile,shutil,hashlib,runpy
from pathlib import Path
here=Path(__file__).resolve().parent
def H(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def go():
 with tempfile.TemporaryDirectory() as td:
  t=Path(td)
  for fn in ('cubic.cpp','spectra.cpp','prepare.py','compact.py'):shutil.copy(here/fn,t/fn)
  for fn in ('cubic','spectra'):
   sp.run(['c++','-O3','-ftrapv','-std=c++17',fn+'.cpp','-o',fn],cwd=t,check=True)
  sp.run([sys.executable,'-IBu','prepare.py'],cwd=t,check=True)
  with (t/'graphs.txt').open('wb')as y:sp.run([str(t/'cubic')],cwd=t,check=True,stdout=y)
  assert H(t/'graphs.txt')=='3bae6b1c65a694e32df70942eae9211d4908e2ddc6252ee4489a152d585efd01'
  with (t/'graphs.txt').open('rb')as x,(t/'spectra.txt').open('wb')as y:sp.run([str(t/'spectra')],cwd=t,check=True,stdin=x,stdout=y)
  assert H(t/'spectra.txt')=='f4faa19fb9f895ecccf3879e5ac54455c2bd31193089f318f4907d352323a03f'
  sp.run([sys.executable,'-IBu','compact.py'],cwd=t,check=True)
  rd=runpy.run_path(str(t/'compact.py'));gg=runpy.run_path(str(t/'prepare.py'))['underlying'](15423328747583)[0]
  L=[*range(8),*range(14,28)]
  assert rd['rankdet']([[27*(i==j)+1-9*gg[i][j]for j in L]for i in L])==(22,6)
  assert rd['rankdet']([[4*(i==j)+3 for j in range(6)]+[3]for i in range(6)]+[[3]*6+[0]])[0]==7
  bal=rd['bal']
  # unrestricted nonnegative pool counts (in these critical ledgers, all floors <=3 for U; blind counts need not be <=3)
  from math import comb
  def mi(n,s):u,v=divmod(s,n);return(n-v)*comb(u,2)+v*comb(u+1,2)
  assert (mi(5,18),mi(36,72),mi(5,15),mi(36,60),mi(4,12),mi(36,48))==(24,36,15,24,12,12)
  assert 2*106**16<2**127
  print('PASS')
if __name__=='__main__':go()

