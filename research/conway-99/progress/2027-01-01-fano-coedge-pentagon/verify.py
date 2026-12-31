import itertools,subprocess,sys
from pathlib import Path
from collections import Counter
from tempfile import TemporaryDirectory
from hashlib import sha256
import os
if not __debug__:raise RuntimeError('keep assertions enabled')
od=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path(__file__).resolve().parent.parent/'2026-12-31-fano-seven-light-sixteen'
pins={'signs':'2be7f0d2f166e03e6d1da98ce41119fc08ecda18f700c2e0e1ef8e538e553e81','quick':'a8a73abf8355ac770c0a4bd5c3a0285efbede38f3d60a778b508bcc0434ef956','blind':'68e5df1820792bd809c94ebeaa67c84679c4ae0dbf80479c57425d220d00841d','joint':'faf76a2215711a1ea1181b404febfe7a293c0571dd5163ff5b2e4bf01a91c301'}
for f,d in pins.items():assert sha256((od/(f+'.cpp')).read_bytes()).hexdigest()==d
tmp=TemporaryDirectory();os.chdir(tmp.name)
S=[{i,(i-1)%5,5+i} for i in range(5)]
W=[(a,b) for a,b in itertools.combinations(S,2)if not(a&b)]
G=[tuple((q+i*z)%5 for i in range(5))for q in range(5) for z in(-1,1)]
def mc(s,L):
 if not s:
  if all(any((p in a and q in b)or(q in a and p in b)for p,q in L)for a,b in W):yield L
  return
 a,*r=s
 for b in r:
  if not any(a in d and b in d for d in S):yield from mc([i for i in r if i!=b],L+[(a,b)])
D=set();count=0
for p in mc(list(range(12)),[]):
 count+=1;gs=[]
 for g in G:
  m=[sum(1<<g[i]for i,d in enumerate(S)if x in d)for x in range(12)]+[31,0]
  gs.append(tuple(sorted(256*min(m[x],m[y])+max(m[x],m[y])for x,y in p+[(12,13)])))
 D.add(min(gs))
assert (count,len(D))==(1153,79);print(count,len(D),flush=True)
Path('keys').write_text(''.join(' '.join(map(str,z))+'\n'for z in sorted(D)))
for f in ('signs','quick','blind','joint'):
 a=(od/(f+'.cpp')).read_text()
 if f=='signs':
  a=a.replace('i<7;i++)cout','i<5;i++)cout').replace('i<7;i++){if(i)cout','i<5;i++){if(i)cout').replace('done==127','done==31').replace('j<7;j++)if(!(done','j<5;j++)if(!(done').replace('k<7;k++)','k<5;k++)').replace('nf<7;','nf<5;').replace('j<7;j++){int r[3]','j<5;j++){int r[3]')
 else:
  orig='for(int l=0;l<(x==2?2:1);l++)';assert a.count(orig)==1
  a=a.replace(orig,'for(int l=(x==2);l<(x==2?2:1);l++)').replace('i<7;i++)','i<5;i++)').replace('j<7;j++)','j<5;j++)').replace('k!=67','k!=53').replace('at=4;for(int i=0;i<5;i++)','at=4;for(int i=0;i<7;i++)')
 Path(f+'.cpp').write_text(a);subprocess.run(['g++','-O3','-std=c++17',f+'.cpp','-o',f],check=True)
with open('keys')as f, open('signed','w')as o:subprocess.run(['./signs'],stdin=f,stdout=o,check=True)
assert sum(1 for _ in open('signed'))==15962
for inp,out,args in [('signed','init',['./quick','20']),('init','wb',['./blind','200000','5000']),('wb','final',['./joint','60000','500','5000'])]:
 with open(inp)as f,open(out,'w')as o:subprocess.run(args,stdin=f,stdout=o,check=True)

 assert sum(1 for _ in open(out))=={'init':6514,'wb':3448,'final':0}[out]
print('PASS: no physical edge carries a four-contact pentagon')
