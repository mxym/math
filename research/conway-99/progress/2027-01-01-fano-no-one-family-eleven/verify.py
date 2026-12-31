#!/usr/bin/env python3
import collections,importlib.util,json,sys
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run
from itertools import combinations
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P));import rooms
def load(path,key):
 s=importlib.util.spec_from_file_location(key,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
def front(D,A):
 spec=[(0,0,90690,64170),(1,0,50971,34634),(3,0,11834,8378),(11,0,50971,34181),(12,0,11834,7466),(13,0,480,240),(13,3,8460,5965),(63,0,90690,58180)]
 exe=D/'pool';run(['g++','-std=c++17','-O3',str(P/'pool.cpp'),'-o',str(exe)],check=True)
 T=collections.Counter();cache={};weights=0;summary=[]
 for b,w,M in A.orbs(5):
  weights+=w
  for m,lab,rows,r in A.boards(M,12):
   inp=f'12 5 {m}\n'+lab+'\n'+'\n'.join(rows)+'\n'
   out=run([str(exe)],input=inp,text=True,capture_output=True,check=True).stdout.splitlines()
   nodes,found,leaves,nonpsd=map(int,out.pop().split());assert not found and leaves-nonpsd==len(out)
   for s,c in collections.Counter(out).items():
    if s not in cache:cache[s]=A.canon(s)
    T[cache[s]]+=c
   summary.append((b,sum(r),leaves,len(out)));print('front',b,r,m,nodes,leaves,len(out),flush=True)
 assert spec==summary and weights==64 and len(T)==176 and sum(T.values())==213214
 return T
UNPRICED='''DDBDDDDDDDDBDEDDBDDEDDBDBBDDDBBDDBBADBABBDDBBDBDBAABDDBDBDABBADDBD
DDDDDBDDEDDDDEBDEBBBBDDDDBBBDDBBBBDEDDDDDDEDADDDDBBDBDADDBBEEBABDA
DDDDDDDDDDDDDDADBBABBDBABBBDDABBBBDDDBBBEBBBBDBBBBEBBBBDDDDBBDDDAA
DDDDDDDDDEDDDEBDDDBEDDDDBDEBDEDBBBBBDDEBBBBBDDDDEDDBBDDDDDDBBEEBBA
DDDDDDDDEBDDDBBDBDDBEDEBBBBADDBBBEBDDDDDDDDEADDDBBBDDDADDBEEABBBDA
DDDDEBDDDDDDDDDDDBBDDDBEEDDADBBBEDDBDBBBDEDBDDDDBBADBABDDDBABDBBAD
DDEDEBDDBBDBEDEDBDEEBDBBBBBBDDDDDDDEDDDDDDDEDDBBBBBBDDADBBBBBBDADE
DDEDEBDDBBDBEDEDBDEEBDBBBBBBDDDDDDDEDDDDDDDEDDDDDDDDDDADDDDDDDDADE
EDBDBDDDDDDDDDBDBDDDDDEDDEEEDDEDBBDBDDDEBBDBDDBDDEDBBBBDBDDDEBBBBB
EDBDBDDDDDDDDDBDDEDBBDDDEBBDDBDDEDBBDBDDDEBBBDDDDBBDDDDDEDDEEBBBBA
EDBDBEDBEBDBDBBDBBEDEDBBDEEBDEDDDDDDDDDDDDDDDDBDDDDDDAEDADDDDDDDAD
EDDDBDDBDBDDDDDDBDEEEDDEBBDBDBDEDBBBDBDDEBBBBDDDDDDDDDDDBDDDBEBBBA
EDDDBDDBDEDBDEBDBDDBBDBDBEDEDBDBDEEBDDEBBBBBBDEDDDDDDDEDDDBBBBBBDA
EDDDBDDBEBDBDDDDBDDDDDABEEDDDDBBBEDBDDBBBDEBDDDDDBBABABDDDDBABBBAD
EDDDDBDDEEDDEDBDDDEBBDBBBBBBDADDDDDEDEDDEBBDDDBBBBBBDDDDDDDDDDEDAA
EDDDDDDBDDDBDDBDBDEEEDBDBDDEDDDDBBBEDDEDBBBBDDBDBEDBBBBDBDBDEBBBBB
EDDDDDDBDDDBDDEDBDDBEDDEDBBBDDDEBBBDDBDDEBDBBDDDDEDBDDDDBDDDBEBBBA
EDDDDDDBDDDBDDEDBDDEBDBDDDBBDBDDBEDEDBDDBDEEBDDEDBBBBBBDDDEBBBBBBD
EDDDDDDBDDDBDEEDEEBDBDBDDBEBDBDBDEBDDDEDBBDBBDDDDBBBBEDDBDBDBDEBBB
EDDDDDDDDDDBDDDDBDDDBDBDDEEEDDEDDBBBDDDEDBBBDDBDDBEDBBBDBDDBDEBBBB
EDDDDDDDDDDBEDDDBDEDDDBDDEDDDBDDDEEEDDBBBDDDEDEDDDBBBBADEDDDBBBABB
EDDDDDDDDDDDDDEDDEDDDDDDEDDDDBDDDBBBDBDDDBBBBDBDDBDBBEDDBDDBDBBDEB
EDDDDDDDDEDDEDDDBDBDBDBDDBBDDBDDBBDBDBDDBBEBBDDDDDDBEBBDDDDDDBBEBA
EDDDDDDDDEDDEDDDBDDBBDBDBDBDDBDDBBBDDBDBDBDBEDDDDDDEBBBDDDDDDBEBBA
EDDDDDDDEDDDDEDDBDDBBDBDDBBEDBDDBBDBDDDDDDDBBDBDDBBBDEDDDDDDDDEBAA
EDDDDDDDEDDEEBDDBDEBBDBDBBBDDDDEDBBEDDDDDBBDEDBDDBDDDDADBDBBDDBADD
EDDDDEDDEBDDDBBDDBEDEDDBDEEBDBBBBBBBDDDDDDDDEDADDDDDDEDDADDDDDDDAD
EDDDDEDDEBDDDBBDDBEDEDDBDEEBDBBBBBBBDDDDDDDDEDADDDDDDEDDBBBBBBBDAD
EDDDDEDDEBDDDBBDDBEDEDDBDEEBDBBBBBBBDEBBBBBBBDBBBBBBBDBDDDDDDDDEAA
EDDDDEDDEBDDDBBDDBEDEDDBDEEBDDDDDDDDDADDDDDDDDBDDDDDDAEDABBBBBBEDD
EDDDDEDDEBDDDBBDDBEDEDDBDEEBDDDDDDDDDDDDDDDDEDADDDDDDDADADDDDDDADD
EDDDDEDDEDDDDEBDBEBDBDBBEBDDDDDDDBBBDDDDBDBBEDEBBEBBBADDEBBBEBBDAD
EDEDDEDBBEDBDDDDBDDDDDADBEDDDDBBBEDBDDBBBDEBDDEDBBBADABDEDBBABDBAD
EDEDEBDDDDDDDDDDDBDEDDDBDDEDDDBABBDDDABBDDBBBDDDDBAABBBDDDDABBABBD
EEBDDBDDBEDDBEBDDBDBBDDBBEDEDDBBDEEBDBEBBBBBBDDBDDDDDDEDEDBBBBBBBA'''.split()
def main(src,prev,bookpath):
 F=load(src/'verify.py','front');Prev=load(prev/'verify.py','tariff');book=load(bookpath/'boards.py','board')
 with TemporaryDirectory()as tmp:
  D=Path(tmp);T=front(D,F);prices=json.loads((P/'prices.json').read_text());assert len(prices)==141 and len(UNPRICED)==35
  # Certificates and 24-site anchors use another representative convention. Verify a complete bijection, not a name match.
  names=sorted(set(prices)|set(UNPRICED));keys={s:F.canon(s)for s in names}
  assert len(names)==176 and len(set(keys.values()))==176 and set(keys.values())==set(T)
  T={s:T[key]for s,key in keys.items()}
  ncol,nterm=0,0
  for s,cert in prices.items():
   c,t,g=Prev.pricecheck(F.decode(s),cert);ncol+=c;nterm+=t
  rem=[];hist=collections.Counter()
  for it,s in enumerate(sorted(T)):
   if s in prices:continue
   A=F.decode(s);d=[sum(abs(z)==2 for z in r)for r in A];hist[max(d)]+=1
   if max(d)>=4:continue
   anchors=sorted([(d[i]+d[j],i,j)for i,j in combinations(range(12),2)if abs(A[i][j])==2],reverse=True);assert anchors
   _,r,e=anchors[0];rem.append((it,s,r,e))
  assert hist[5]==2 and hist[4]==9 and len(rem)==24
  print('prices/columns/terms',len(prices),ncol,nterm,'maxdegree',hist,'rest',len(rem),flush=True)
  print('input indices',[i for i,s,r,e in rem],flush=True)
  exe=D/'rooms';run(['g++','-std=c++17','-O3',str(P/'verify.cpp'),'-o',str(exe)],check=True)
  AR,C,R,rows,masks=rooms.make(book);inp=''.join(f'{i} {s} {r} {e}\n'for i,s,r,e in rem);nodes=0;bad=0
  for rn,size in R:
   p=D/'room.txt';nr=rooms.write(p,AR[rn],C,rows,masks,book)
   out=run([str(exe),str(p),'1000000'],input=inp,text=True,capture_output=True,check=True).stdout.splitlines();assert len(out)==len(rem)
   n=0
   for ln,(i,s,r,e)in zip(out,rem):
    i1,r1,e1,hit,nn,depth,wits=map(int,ln.split())
    assert (i,r,e)==(i1,r1,e1) and hit==0 and 0<nn<=1000000,(rn,ln);n+=nn
   nodes+=n;bad+=wits;print('room',rn,size,nr,n,wits,flush=True)
  print('PASS',sum(T.values()),len(T),len(prices),ncol,nterm,11,len(rem),len(R),nodes,bad)
if __name__=='__main__':main(*(Path(s)for s in sys.argv[1:]))
