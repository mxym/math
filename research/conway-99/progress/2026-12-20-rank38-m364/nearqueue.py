import json,sys,subprocess,tempfile,importlib.util,os
from itertools import combinations_with_replacement
from collections import Counter
D=os.path.dirname(os.path.abspath(__file__))
F=importlib.util.spec_from_file_location('nearbank',D+'/nearbank.py');B=importlib.util.module_from_spec(F);F.loader.exec_module(B)
import contextlib
def setup(mask):
 duo=list(combinations_with_replacement(range(6),2)); occ=[0]*6; pi=[]
 for k,code in enumerate((6,12,4,14,17,4)):
  ab=duo[code]
  for t in ab[::-1] if mask>>k&1 else ab:
   pi.append(2*t+occ[t]);occ[t]+=1
 return [list(range(12)),list(range(12)),pi]
for mask in map(int,sys.argv[1:]):
 print('NBEGIN',mask,flush=True)
 with tempfile.TemporaryFile(mode='w+',encoding='utf8') as f:
  with contextlib.redirect_stdout(f):B.exportstar(3,setup(mask))
  f.seek(0);p=subprocess.Popen(['node',D+'/nearcheck.js','0','100000','0'],stdin=f,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1)
  nc=tot=src=nr=0;hist=Counter();import hashlib;sha=hashlib.sha256();rank=dc=site=0
  for line in p.stdout:
   a=line.split()
   if not a:continue
   if a[0]=='model':_,rank,dc,site,nc,tot=a;rank,dc,site,nc,tot=map(int,[rank,dc,site,nc,tot]);print('NBANK',mask,rank,dc,site,nc,tot,flush=True)
   elif a[0]=='XCAP':
    n,xx,m,norm,y,all_y=map(int,a[1:7]);h=list(map(int,a[7].split('/')));assert n==src and y==all_y and not h[3] and not h[4];sha.update((' '.join(a[:-1])+'\n').encode());src+=1;nr+=m;hist.update({j:k for j,k in enumerate(h)});
    if src%200==0:print('NPROGRESS',mask,src,nc,flush=True)
   elif a[0]=='LOOSE49':print(mask,line,flush=True)
   elif a[0].startswith('Error') or 'AssertionError' in line:print(mask,line,flush=True)
  code=p.wait();print('NDONE',mask,code,src,nc,nr,tot,dict(hist),sha.hexdigest(),flush=True)
  if code or src!=nc or nr!=tot:print('NOPEN',mask,flush=True)

