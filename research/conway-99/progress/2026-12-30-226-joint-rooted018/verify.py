"""Cold replay; pure Python integers, plus a C++17 compiler for link matchings."""
import sys,os,tempfile,shutil,subprocess as sp
from pathlib import Path
def run(cmd,**kw):
 print('checking',*cmd,flush=True);sp.run(cmd,check=True,**kw)
src=Path(__file__).resolve().parent
with tempfile.TemporaryDirectory()as td:
 for f in src.iterdir():
  if f.suffix in ('.py','.cpp','.json'):shutil.copy2(f,td)
 os.chdir(td);py=[sys.executable,'-B']
 with open('pairdata.in','w')as f:run(py+['pairgen.py'],stdout=f)
 for f in ['k2look','k0look','canon16','fold16','joint18','fullcl']:run(py+[f+'.py'])
 run(['g++','-O2','-std=c++17','fullcl.cpp','-o','fullcl'])
 with open('fullcl.in')as fi,open('fullcl.keep','w')as fo:run(['./fullcl'],stdin=fi,stdout=fo)
 run(py+['checks.py'])
