from transfer import *
from collections import Counter
import itertools
def go(t,j):
 r=parent(t,j);f,n,g=board(r);f=np.array(f);n=np.array(n);dq=np.array([-1]*4+[1]*4);w=f@dq;ix=np.repeat(np.flatnonzero((w%2)!=0),n[(w%2)!=0]);assert len(ix)==10
 d={z[0]:z[3]for l in Path(f'lowtriple-{t}.jsonl').read_text().splitlines()if(z:=json.loads(l))[1]=='LIVE'};eb=np.zeros((len(f),len(f)),int);eb[np.tril_indices(len(f))]=list(map(int,d[j]));eb+=np.tril(eb,-1).T;oo=f[ix]
 def negmask(v):return sum(1<<i for i,a in enumerate(v)if a<0)
 info=' '.join(map(str,[*(z for i in ix for z in [negmask(f[i,:4]),0,w[i],negmask(f[i,4:])]),*eb[np.ix_(ix,ix)].ravel()]))+'\n'
 with subprocess.Popen(['./ocorr4'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.DEVNULL,text=True)as p:
  p.stdin.write(info);p.stdin.close();raw=Counter();good=Counter();sym=Counter();Ps={i for i,v in enumerate(w[ix])if v==1};pp=[(i,j)for i in range(10)for j in range(i)];groups={};[groups.setdefault(i,[]).append(h)for h,i in enumerate(ix)];maps=[dict(zip(sum(groups.values(),[]),sum((list(o)for o in y),[])))for y in itertools.product(*[list(itertools.permutations(gr))for gr in groups.values()])];mp=[[pp.index((max(m[i],m[j]),min(m[i],m[j])))for i,j in pp]for m in maps];bytop=collections.defaultdict(set) if False else {}
  for l in p.stdout:
   top,u=map(int,l.split());raw[top]+=1;z=tuple(k for k in range(45)if (u>>k)&1);es=[pp[k]for k in z];e=len(z);a=sum((i in Ps)!=(j in Ps)for i,j in es);k2=4*t-10+e//2-a
   if k2%2 or not 0<=k2//2<=(0 if t==2 else 2):continue
   good[top]+=1
   if u!=min(sum(1<<pm[i]for i in z)for pm in mp):continue
   sym[top]+=1;bytop.setdefault(top,[]).append(u)
  assert p.wait()==0
 Path(f'lowographs-{t}-{j}.json').write_text(json.dumps(bytop,separators=(',',':')))
 print(t,j,sum(raw.values()),sum(good.values()),sum(sym.values()),dict(sym),flush=True)
