from collections import Counter,defaultdict
from itertools import combinations,product,permutations
from pathlib import Path
import json,subprocess,tempfile,hashlib,sys
here=Path(__file__).resolve().parent
up=Path(sys.argv[1]).resolve()
src=(up/'verify.py').read_bytes()
assert hashlib.sha256(src).hexdigest()=='8640b330aab5b4304d934a8b8944e707702375f4906c7479763a042512539260'
# Import only verbatim upstream function definitions (not the six-fan run).
exec(compile(src.decode().split('\nwith tempfile.TemporaryDirectory() as td:')[0],str(up/'verify.py'),'exec'))
exec(compile((here/'height.py').read_text(),str(here/'height.py'),'exec'))
def matching(A,T):
 d=[2-((T>>j)&1)-pc(A[j]&T) for j in range(18)];assert min(d)>=0 and sum(d[:9])==sum(d[9:])==3
 a=[i for i in range(9)for _ in range(d[i])];b=[j for j in range(9,18)for _ in range(d[j])]
 return set(tuple(sorted(s((i,j))for i,j in zip(a,ro)))for ro in permutations(b))
with tempfile.TemporaryDirectory() as wd:
 tmp=Path(wd);subprocess.run(['node',str(up/'cat18.cjs')],cwd=wd,check=True)
 data=json.loads((tmp/'core18.json').read_text());assert len(data)==26
 subprocess.run(['g++','-O2','-std=c++17',str(here/'merge.cpp'),'-o',str(tmp/'merge')],check=True)
 front=Counter();hhh=Counter();nc=0;done=0
 for k,rr in enumerate(data):
  A=core(rr);U=halves(A);cases=[]
  def dfs(c,fr):
   front[len(c)]+=1
   if len(c)==5:cases.append(c);return
   for ix,j in enumerate(fr):
    if any(any(not (A[a]>>b&1)for a in loc(I&P)for b in loc(I&N))for u,v in combinations(c,2)for I in [U[j][0]&U[u][0]&U[v][0]]):continue
    dfs(c+[j],[z for z in fr[ix+1:]if compat(A,U[j],U[z])])
  dfs([],list(range(len(U))))
  if not cases:continue
  labs,dg,targ,T,V,Q,tab=setups(A);want=set(j for c in cases for j in c);cache={}
  for tp in V:
   if any(pc(A[i]&tp)!=1 for i in loc(tp)):continue
   need=dict(zip(labs,dg))
   for i in Q[tp]:need[labs[i]]-=1
   for B in matching(A,tp):
    if any(B.count(x)>need[x] for x in B):continue
    hhh['input']+=len(cases);ok={i for i in want if test(A,U[i][0],tp,B,need)}
    hhh['out']+=sum(set(c)<=ok for c in cases)
  print('board',k,'families',len(cases),flush=True)
  for c in cases:
   nc+=1;R=[f'{k} {len(T)}',' '.join(map(str,A)),' '.join(map(str,T))]
   for i in c:
    if i not in cache:cache[i]=charts(A,U[i][0])
    v=cache[i];R.append(f'{U[i][0]} {len(v)}');R+=[' '.join(map(str,list(f)+list(g)))for f,g in v]
   if k==13:
    assert c==[0,1,3,4,5] and [pc(U[i][1])for i in c]==[1,0,0,1,0]
    p=tmp/'reverse.json';p.write_text(json.dumps([A,U,cache,cases]));subprocess.run(['node',str(here/'reverse.cjs'),str(p)],check=True)
   else:
    t=subprocess.check_output([str(tmp/'merge')],input='\n'.join(R)+'\n',text=True).strip();assert t.startswith('CLOSED '+str(k)+' ');print(t,flush=True);done+=1
 assert [front[i]for i in range(6)]==[26,148,336,301,115,20] and nc==20 and done==19 and not hhh['out']
 print('PASS: 19/20 closed, only board 13 remains; height-three inputs',hhh['input'],'remaining',hhh['out'])
