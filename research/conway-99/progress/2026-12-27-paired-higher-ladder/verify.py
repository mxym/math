"""Exact finite support thresholds for nine larger mode pairs; optional inclusive k window."""
from pathlib import Path
import sys
g42={'__name__':'fullstar'}
exec((Path(sys.argv[2])/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],g42)
expected=[(170,245),(184,239),(198,239),(213,253),(228,273),(243,316),(259,387),(276,517),(294,699)]
lo,hi=(map(int,sys.argv[3:5]) if len(sys.argv)>3 else (10,18));assert 10<=lo<=hi<=18
for k in range(lo,hi+1):
 n=2*k+25;j=k-7;d=g42['ref'];d['J']=j;d['offset']=1;g42['J']=j;caps={};
 for e,m,t in g42['admissible'](n,k):caps[e]=max(caps.get(e,-1),t)
 ep=max(g42['edgeCap'](n,a)for a in (-1,0,1));nn=[(e,t)for e in sorted(caps) if e<=ep for t in range(7,caps[e]+1) if 2*e-2*n-12<=7*(n-15)+3*(t-7)]
 assert all(2*e>=4*n and 2*(693-14*n+e)>=4*(99-n)for e,t in nn)
 count=0
 for e,t in nn:
  d['erange']=[e]; ww=d['both'](n,k,t,32)
  if ww:print('LAD_W',k,e,t,len(ww),ww[:2],flush=True)
  count+=len(ww)
 assert (ep,len(nn))==expected[k-10] and count==0; print('PASS',k,n,ep,len(nn),count,flush=True)
