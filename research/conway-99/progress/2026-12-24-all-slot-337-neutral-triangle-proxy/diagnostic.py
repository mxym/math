import json,gzip,numpy as np, scipy.optimize as so, scipy.linalg as sl
from fractions import Fraction
from functools import lru_cache
from collections import defaultdict
np.set_printoptions(linewidth=170)
import sys, os
P=os.path.join(sys.argv[1],'')
a=json.load(gzip.open(P+'atlas.json.gz')); src=json.load(gzip.open(P+'unres.json.gz'))
@lru_cache(None)
def R(x):return float(Fraction(x))
def vec(v):return np.array([R(x) for x in v])
N={k:vec(v) for k,v in a['native'].items()}; A={k:vec(v) for k,v in a['ie']}
af=list(A.values())+[2772*N['_o']-N['G121']]
ef=[]
for s in src:
 for h,lis in (('i',af),('e',ef)):
  for tag,coeff,w in s[h]:
   if tag[0]!='color':continue
   lis.append(sum(float(c)*A['atom'+k]for k,c in coeff.items()))
af=np.array(af); ef=np.array(ef); out=[]
for atom in [4061,4058,4055,4052,4046,4043,4040,4037,4034]:
 r=344.*A['atom'+str(atom)]
 if atom==4046:r-=343.*A['atom4047']
 out.append(346.5*r)
out=np.array(out); obj=sum(out)
def run(fix):
 eq=np.array(list(ef)+[N[k]-x*N['_o'] for k,x in fix]); ie=af.copy()
 def scales(aa):
  m=np.max(abs(aa),axis=1);return aa[m>0]/m[m>0,None]
 ie=scales(ie);eq=scales(eq)
 # remove exact duplicate scaled constraints
 ie=np.unique(ie,axis=0);eq=np.unique(eq,axis=0)
 for d in [0,1]:
  c=np.zeros(137) if d==0 else obj[:-1]/max(abs(obj[:-1]))
  result=so.linprog(c,A_ub=-ie[:,:-1],b_ub=ie[:,-1],A_eq=eq[:,:-1],b_eq=-eq[:,-1],bounds=[(None,None)]*137,method='highs',options={'time_limit':10})
  print(fix,d,result.message,flush=True)
  if result.x is not None:
   x=np.r_[result.x,1]; print('summands',out@x,'total',obj@x,'#',[(k,N[k]@x) for k in ['G337','G016','G018','U026']],'normalized errs',min(ie@x),max(abs(eq@x)),flush=True)
run([('G337',100000),('G016',0),('G018',0),('U026',0)]);run([])
