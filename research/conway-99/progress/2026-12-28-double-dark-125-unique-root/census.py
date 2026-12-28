from pathlib import Path
from itertools import permutations,product,combinations
from functools import cache
from collections import defaultdict,Counter
import runpy,json
H=Path(__file__).resolve().parent;BASE=H.parent
N=BASE/'2026-12-28-single121-occupied-dark-026-125-invoice'/'native.py';P=BASE/'2026-12-28-double-dark-125-ten-point-four-roots'
def binword(a,b):return (a+1)*3+(b+1)
@cache
def forms(A,H):
 res=[];A=A[:10];H=H[:10]
 for sw in(0,1):
  for u0 in permutations(range(5)):
   u=tuple(i+5*sw for i in u0)
   if any(A[i].bit_count()!=H[u[i]].bit_count()for i in range(5)):continue
   ds=[tuple(j for j in range(5*(1-sw),5*(2-sw))if all((A[i]>>k&1)==(H[u[i]]>>j&1)for i in range(5)))for k in range(5,10)]
   for v in product(*ds):
    if len(set(v))!=5:continue
    for x,y in ((10,11),(11,10)):res.append((u+v+(x,y),sw))
 return res
@cache
def move(m,mp):return sum((m>>i&1)<<v for i,v in enumerate(mp))
def base(native=N,prior=P):
 G=runpy.run_path(str(native));S=runpy.run_path(str(prior/'four_darks.py'));S['init'](G);T=runpy.run_path(str(prior/'four_tips.py'));T['init'](G)
 A=G['A'];keys=set();res=[]
 for p,q in G['orbs']:
  for b in G['boards'](p,q,(1,)):
   dk=[i for i,t in enumerate(b)if t in(7,8)]
   if len(dk)==2 and sum(1 if i<8 else -1 for i in dk)==0 and all(G['zz'][b[i]]==(2 if i<8 else -2)for i in dk)and A[dk[0]]>>dk[1]&1:keys.add(b)
 assert len(keys)==3
 for b in sorted(keys):
  k=''.join(map(str,b));p,q,x,y=map(b.index,(0,1,8,7))
  for mother,bt in S['dark'](list(b),3):
   b2=bt+[3,3,6,6]
   for h in T['one'](k,mother)[2]:
    v=T['scores'](b2,h);U=[p]+[i for i,s in enumerate(v)if s[1:]==(1,-1)and i!=p];V=[q]+[i for i,s in enumerate(v)if s[1:]==(-1,1)and i!=q];seq=U+V+[x,y];other=[i for i in range(24)if i not in seq];anchor=tuple(sum((h[z]>>j&1)<<i for i,j in enumerate(seq))for z in seq);data=tuple((binword(*v[z][1:]),sum((h[z]>>j&1)<<i for i,j in enumerate(seq)))for z in other);res.append((anchor,k,tuple(h),b2,v,seq,other,data))
 assert len(res)==726;return G,res
def run(native=N,prior=P):
 G,src=base(native,prior);todo={x[0]for x in src};tc=set(todo);assert len(tc)==64;outputs={};stat=Counter()
 while todo:
  W=min(todo);todo-={T for T in tc if forms(T,W)};sh=defaultdict(dict)
  for T,k,h,b,v,seq,other,orig in src:
   for mp,sw in forms(T,W):
    ed=tuple(sorted((mp[0],mp[5])));sig=tuple((c%3*3+c//3 if sw else c,move(m,mp))for c,m in orig);phys=tuple(sorted(sig));vo=sorted(range(12),key=lambda i:(sig[i],b[other[i]],v[other[i]],tuple(sorted(sig[j]for j in range(12)if h[other[i]]>>other[j]&1))))
    re=[seq[i]for i in sorted(range(12),key=mp.__getitem__)]+[other[i]for i in vo];hr=tuple(sum((h[z]>>j&1)<<i for i,j in enumerate(re))for z in re);ft=tuple(re.index(i)for i in range(16));roles=tuple(b[j]for j in re)
    sh[ed][(hr,ft,roles,mp[0],mp[5],mp[10],sw)]=phys
  opts=defaultdict(set);ks=sorted(sh);ss={e:set(sh[e].values())for e in sh}
  @cache
  def valid(a,b):
   m=Counter(a)|Counter(b)
   for i,j in combinations(range(12),2):
    if sum(n*(z>>i&z>>j&1)for(c,z),n in m.items())+(W[i]&W[j]).bit_count()>2-(W[i]>>j&1):return False
   for i,z in enumerate(W):
    for t,(U,V)in enumerate(((31,992),(992,31))):
     d=1 if U>>i&1 else -1
     if (z&U).bit_count()+sum(n*(ms>>i&1)for (c,ms),n in m.items()if(c%3 if t else c//3)==2)>(z&(V|3072)).bit_count()+2-4*d:return False
   return True
  for e,f in combinations(ks,2):
   for a,b in product(ss[e],ss[f]):
    if valid(a,b):opts[e].add(a);opts[f].add(b)
  if not opts:stat[0]+=1;continue
  stat[1]+=1;flat=sorted((k,e,sig)for e,l in sh.items()for k,sig in l.items()if sig in opts[e]);si={sig:i for i,sig in enumerate(sorted(set(sig for k,e,sig in flat)))};ok=[(i,j)for a,i in si.items()for b,j in si.items()if valid(a,b)]
  count=sum(1 for (k,e,s),(kk,ee,t)in combinations(flat,2)if e!=ee and valid(s,t));name='-'.join(map(str,W[:5]));outputs[name]=(flat,si,ok,count)
 assert stat=={0:14,1:4};assert sorted((len(z),c)for z,_,_,c in outputs.values())==[(96,1152),(192,2592),(280,5856),(384,4608)];return G,outputs
def write(G,outputs,out):
 for name,(rows,ids,ok,cnt)in outputs.items():
  ls=[f'{len(rows)} {len(ok)}',' '.join(map(str,G['pop'])),*[' '.join(map(str,r))for r in G['row']],' '.join(map(str,G['res']))]
  for (h,s,b,p,q,x,sw),ed,i in rows:ls.append(' '.join(map(str,[*h,*s,*b,p,q,x,sw,*ed,ids[i]])))
  ls+=[' '.join(map(str,v))for v in ok];(out/(name+'.in')).write_text('\n'.join(ls)+'\n');print(name,len(rows),cnt,flush=True)
if __name__=='__main__':
 G,outputs=run();d=H/'data';d.mkdir(exist_ok=True);write(G,outputs,d)
