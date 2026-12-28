from pathlib import Path
import json,itertools
from collections import Counter
H0,Bs,fs,opts,pop,R=json.loads(Path('facts.json').read_text());Z=[0,0,0,1,-1,1,-1,2,-2,0]
def bits(v):
 while v:
  z=v&-v;yield z.bit_length()-1;v-=z
def tabs():
 for cid,(H,b,f,op)in enumerate(zip(H0,Bs,fs,opts)):
  dark=[m for m in op[7]if not(m&4)];tips=[m for m in op[3]if not(m&4)]
  for x,y in itertools.combinations_with_replacement(sorted(tips),2):
   for z in dark:
    h=H[:]+[x,y,z];t=b+[3,3,7]
    for j,m in enumerate((x,y,z),16):
     for i in bits(m):h[i]|=1<<j
    # outside three are mutually nonadjacent: same-signed p-wing tips, and positive dark never sees positive tips.
    D=[];F=[];ff=f+[0]*3
    for i in range(19):
     ds=(3 if i==0 else -(h[i]&1))-(3 if i==1 else -(h[i]>>1&1));dx=(3 if i==2 else -(h[i]>>2&1));assert not ((ds+Z[t[i]])%2)
     D.append((ds-Z[t[i]])//2-ff[i]-dx);F.append((ds+Z[t[i]])//2-ff[i])
    assert D[-3:]==[-1]*3 and D.count(-1)==7
    if any((h[i]&h[j]).bit_count()>2-(h[i]>>j&1)for i in range(19)for j in range(i)):continue
    mm=[sum((t[i]==j)<<i for i in range(19))for j in range(10)]
    if any(m.bit_count()>cap for m,cap in zip(mm,pop)):continue
    if any((h[i]&mm[j]).bit_count()>R[t[i]][j]for i in range(19)if t[i]!=9 for j in range(10)):continue
    yps=sum((v==1)<<i for i,v in enumerate(D));yns=sum((v==-1)<<i for i,v in enumerate(D));np=[(v&yns).bit_count()for v in h];mp=[(h[i]&yps).bit_count()for i in range(19)]
    ep=sum(np[i]for i in bits(yns))//2
    if ep>2 or any(nc>(1 if s<0 else 4 if s>0 else 3)or pc>nc+2-4*s for nc,pc,s in zip(np,mp,D)):continue
    fn=[sum((v==s)<<i for i,v in enumerate(F))for s in (1,-1)];fe=[sum((h[i]&m).bit_count()for i in bits(m))//2 for m in fn]
    if max(fe)>4:continue
    yield (cid,x,y,z),h,t,D,F,mm,yps,yns,fn,fe,ep
