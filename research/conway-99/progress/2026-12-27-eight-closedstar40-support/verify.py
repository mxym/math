from pathlib import Path
import sys
def run(base,up):
 s=(base/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0];s0={};exec(s,s0)
 raw=(up/'verify.py').read_text().split("if __name__=='__main__':")[0]
 assert raw.count('max(0,54-n+k)')==2 and raw.count('for e in range(n*(27+n)//18+1):')==1
 raw=raw.replace('max(0,54-n+k)','(max(0,54-n+k)+1)').replace('for e in range(n*(27+n)//18+1):','for e in ewindow:')
 d={};exec(raw,d);n=40;k=8
 ecap={a:s0['edgeCap'](n,a)for a in (-1,0,1)};assert ecap=={-1:128,0:134,1:137}
 caps={}
 for e,M,T in s0['admissible'](n,k):caps[e]=max(T,caps.get(e,-1))
 keep=set()
 for T in range(7,max(caps.values())+1):
  d['ewindow']=[e for e in caps if e<=max(ecap.values())and T<=caps[e]]
  for e,M,c,z in d['both'](n,k,T,32):
   if not d['walkcut'](n,k,e,T,M,c):continue
   for a,J in ecap.items():
    if e<=J:keep.add((a,e,T,M))
 assert keep=={(1,137,7,2012)}
 for a,e,T,M in keep:
  # R=Y minus the closed star, H=Y without p. Every vertex not in N[p] sees 2 N(p).
  sumR=2*e-2*n-12;cap=7*(n-15)+3*(T-7)
  assert (sumR,cap)==(182,175) and sumR>cap
 print('PASS eight modes with supported independent 123 and closed star require at least 41 sites:',keep,'remote degree demand 182 > 175')
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
