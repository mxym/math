"""Exact replay, Python standard library + Node. See adjacent low-crossing package."""
import sys,json,runpy,subprocess
from pathlib import Path
from collections import Counter
HERE=Path(__file__).resolve().parent
BASE=HERE.parent/'2026-12-24-018-angle10-low-crossing-excluded'
R=runpy.run_path(str(BASE/'verify.py'))
G=R['replay'].__globals__
src=(BASE/'cores.cjs').read_text()
needle='if(pt==="X"){console.log(JSON.stringify(B[5]));return}'
assert src.count(needle)==1
src=src.replace(needle,'if(pt==="meta"){console.log(JSON.stringify([B[4],B[5]]));return}'+needle)
proc=subprocess.Popen(['node','-e',src],text=True,stdin=subprocess.PIPE,stdout=subprocess.PIPE,bufsize=1)
def inst(i,path):
 proc.stdin.write(json.dumps([i,path])+'\n');proc.stdin.flush()
 return json.loads(proc.stdout.readline())
def shared(z,items):
 vals=[t for j,t in items];lo=list(map(min,zip(*vals)));hi=list(map(max,zip(*vals)))
 L=z['l'];a=[i for i in range(len(lo)) if lo[i]==hi[i] and hi[i]>0]
 b=[i for i in range(len(lo)) if lo[i]<hi[i]]
 rid={k:L+i for i,k in enumerate(a)}|{k:len(z['d'])+len(a)+i for i,k in enumerate(b)}
 cs=[];ms=[];idx=G['idx']
 for m,rs in zip(z['masks'],z['cols']):
  k=idx.get(m&65535)
  if k not in rid:continue
  cs.append([r+(len(a) if r>=L else 0) for r in rs]+[rid[k]]);ms.append(m)
 return dict(d=z['d'][:L]+[lo[k]for k in a]+z['d'][L:]+[hi[k]for k in b],l=L+len(a),cols=cs,masks=ms)
def price(z,tree):
 p=G['prop'](z['cols'],z['d'],z['l'])
 if p is None:assert tree is None;stats['group int']+=1;return
 cs,rhs,hi=p;L=z['l']
 if not G['gf2'](cs,rhs,L):assert tree is None;stats['group mod2']+=1;return
 assert tree is not None and tree[0]=='p'
 y=[0]*len(rhs);seen=set()
 for i,a in tree[1]:
  assert type(i) is int and type(a) is int and 0<=i<len(y) and i not in seen;seen.add(i);y[i]=a
 assert all(a>=0 for a in y[L:]) and all(sum(y[r]for r in c)>=0 for c in cs) and sum(a*b for a,b in zip(y,rhs))<0
 stats['group integer price']+=1
def group(i,z,items,tree):
 assert items
 if tree is None or tree[0]=='p':price(shared(z,items),tree);return
 if tree[0]=='d':
  tag,k,cut,left,right=tree;assert type(k)is int and 0<=k<len(G['ss']) and type(cut)is int
  lo=[e for e in items if e[1][k]<=cut];hi=[e for e in items if e[1][k]>cut]
  assert lo and hi and len(lo)+len(hi)==len(items)
  group(i,z,lo,left);group(i,z,hi,right);return
 assert tree[0]=='l' and set(tree[1])=={str(j)for j,T in items}
 for j,T in items:G['replay'](i,[],tree[1][str(j)],T)
def pick(X):
 a=[j for j in range(16,21)if not X[j]&65535];b=[j for j in range(21,26)if not X[j]&65535]
 if not(a and b):return 0
 assert len(a)==len(b)==1
 return 1+((X[a[0]]>>b[0])&1)
info=json.loads(proc.stdout.readline())
assert info['hist']=={'9':73,'10':1952,'11':7653,'12':2814} and info['total']==12492
import base64,lzma,hashlib
enc=''.join(''.join(f.read_text().split())for f in sorted(HERE.glob('prices-*.b64')))
assert len(enc)==1033280 and hashlib.sha256(enc.encode()).hexdigest()=='ac42444447378e45241f33aded0bfd3c4a107d4c22cb8d7b15bc37db366ff4ee'
doc=json.loads(lzma.decompress(base64.b64decode(enc,validate=True)))
def expand(t):
 if t is None:return None
 tag=t[0]
 if tag=='p':
  raw=base64.b85decode(t[1]);nums=[];a=n=0
  for v in raw:
   a|=(v&127)<<n
   if v>=128:n+=7;continue
   nums.append(a);a=n=0
  assert not n and len(nums)%2==0
  p=[];j=-1
  for d,v in zip(nums[::2],nums[1::2]):
   j+=d+1;p.append([j,-((v+1)//2) if v%2 else v//2])
  return [tag,p]
 if tag=='d':return [tag,t[1],t[2],expand(t[3]),expand(t[4])]
 if tag=='l':return [tag,{i:expand(c)for i,c in t[1].items()}]
 assert tag=='b';return [tag,[[m,expand(c)]for m,c in t[1]]]
base={i:expand(t)for i,t in doc['base'].items()};grp={i:expand(t)for i,t in doc['group'].items()}
assert len(base)==115 and len(grp)==34 and not(base.keys()&grp.keys())
stats=Counter();G.update(inst=inst,stats=stats);count=Counter()
for i in range(info['total']):
 e,X=inst(i,'meta')
 if e!=11 or not pick(X):continue
 cc=pick(X);count[cc]+=1;k=str(i)
 if k not in grp:G['replay'](i,[],base.get(k));continue
 z=inst(i,[]);items=list(G['pats'](z,X));assert items
 group(i,z,items,grp[k]);print('group',i,len(items),flush=True)
proc.stdin.close();assert proc.wait()==0
assert count=={1:60,2:215}
print('PASS all 275 e=11 cores with a q-blind site on both private shores',count,stats)
