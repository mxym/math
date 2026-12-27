from pathlib import Path
import sys
def run(raw,base):
 a={};exec((base/'verify.py').read_text().rsplit("\nif __name__=='__main__':",1)[0],a)
 v=(raw/'verify.py').read_text().split("if __name__=='__main__':")[0]
 assert v.count('max(0,54-n+k)')==2 and v.count('max(0,44-n)')==2 and v.count('for e in range(n*(27+n)//18+1):')==1
 v=v.replace('max(0,54-n+k)','max(0,55-n+k)').replace('max(0,44-n)','max(0,45-n)').replace('for e in range(n*(27+n)//18+1):','for e in erange:')
 d={};exec(v,d);n=42;k=9;cap={a0:a['edgeCap'](n,a0)for a0 in (-1,0,1)};assert cap=={-1:141,0:147,1:151}
 B={}
 for e,M,T in a['admissible'](n,k):B[e]=max(T,B.get(e,-1))
 S=set()
 for T in range(7,max(B.values())+1):
  d['erange']=[e for e in B if e<=151 and T<=B[e]]
  for e,M,c,_ in d['both'](n,k,T,32):
   if not d['walkcut'](n,k,e,T,M,c):continue
   for x,ec in cap.items():
    if e<=ec:S.add((x,e,T,M))
 assert {(x,e,T)for x,e,T,M in S}=={(1,151,7)} and min(M for x,e,T,M in S)==2286 and max(M for x,e,T,M in S)==2294
 assert 2*151-2*n-12==206>189==7*(n-15)+3*(7-7)
 print('PASS nine minus-four modes, independent signed 123 and a full closed star require >=43 sites. Single spectral cell:',sorted(S))
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))