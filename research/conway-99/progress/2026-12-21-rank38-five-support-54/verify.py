from pathlib import Path
from fractions import Fraction as F
from math import ceil
import ast,gzip,json,sys
def lin(*tt):return [sum(c*x for (c,_),x in zip(tt,col))for col in zip(*(r for c,r in tt))]
def check(p):
 v={k:list(map(F,r))for k,r in p['native'].items()};rows={k:list(map(F,r))for k,r in p['rows'].items()};O=v['_o']
 assert O==[0]*137+[1]
 for A,C,b,terms in p['duals']:
  A=tuple(sorted(A));C=tuple(C);b=F(b);out=lin((-b,O),*[(344,v['U%03d'%j])for j in C])
  for k,w in terms.items():
   w=F(w);assert w>0
   if k=='Fano-four': assert 24 in A and (20 in A or 230 in A) and rows[k]==lin((4,O),(-1,v['G014']))
   if k=='Fano-198':assert 20 in A and rows[k]==lin((198,O),(-1,v['G014']))
   if k.startswith(('parity-tangent-','no024-tangent-')):
    mono=k.startswith('no024-');assert not mono or 24 in A;j=int(k.rsplit('-',1)[1]);assert j>=1
    assert rows[k]==lin(((693 if mono else 1386)*j*(j+1),O),(4*344,v['U020']),(-j*344,v['U121']))
   if k.startswith('sept-hull-'):
    a,z,t=map(F,ast.literal_eval(k[10:]));assert (a,z,t)in [(6,1,20),(8,2,26),(9,F(9,4),30),(11,1,45),(18,F(9,2),66)]
    assert rows[k]==lin((1386*t+6*839*z,O),(4*344,v['U020']),(-a*344,v['U121']))
   if k=='theta6-cap6802':assert rows[k]==lin((6802,O),(-344,v['U121']))
   if k=='234independent':
    assert 26 in A
    rw=lin(*[(n,list(map(F,p['raw234-rows'][a])))for a,n in p['raw234-spec']['terms'].items()]);assert rows[k]==lin((1,rw),(-22,v['U121']),(-2,v['U337']))
   if len(k)==5 and k.startswith('no') and k[2:].isdigit():assert int(k[2:])in A and rows[k]==[-z for z in v['U'+k[2:]]]
   out=lin((1,out),(-w,rows[k]))
  assert not any(out);assert b>0;yield A,C,b
def main(paths):
 ans=[v for q in paths for v in check(json.load(gzip.open(q)))];pool={16,20,24,125,127,226,228,230}
 dead={tuple(sorted(pool-set(A)-set(C))) for A,C,b in ans if len(C)>1}
 assert dead=={(20,125,127),(24,127,230),(125,127,230)}
 cuts={(tuple(sorted(pool-set(A))),C[0]):(2*ceil(b/2) if C[0] in (16,121) else ceil(b))for A,C,b in ans if len(C)==1}
 assert cuts=={((16,127,230),337):65684,((16,127,230),127):123406,((16,127,230),16):4168,((20,24,127),337):89160,((20,24,127),121):2398}
 for a in ans:print(a)
 print('3 new excluded; 54 of 56 closed; floors:',cuts)
if __name__=='__main__':main([Path(__file__).with_name(k+'.json.gz')for k in ('faces','floors')])
