"""Stand-alone proof with one explicitly named dependency directory (the 134-grid checker)."""
from pathlib import Path
import os,sys,struct,tempfile,subprocess,itertools
ROOT=Path(__file__).resolve().parent
BASE=Path(sys.argv[1]).resolve()
if not (BASE/'boards.py').is_file():raise ValueError('Pass the preceding grid-134 checker directory as the first argument')
sys.path[:0]=[str(ROOT),str(BASE)]
import boards as br
from boards import *
from fano import solve
from flow import recheck
def load4(i,E,g):
 raw=Path('star4gram.'+str(i)).read_bytes();K=set()
 for (q,)in struct.iter_unpack('<Q',raw):
  rows=[(q>>(4*(15-j)))&15 for j in range(16)];R=[]
  for j in range(4):
   ar=[]
   for a in rows[4*j:4*j+4]:
    z=[2*(j==x)for x in range(4)];z[a//4]-=1;z[a%4]-=1;ar.append(tuple(z))
   R.append(tuple(sorted(ar)))
  K.add(tuple(R))
 W=[v for t,v in E.items()if 0 in t];return {tuple(tuple(form(g,u,v)for v in W)for u in W):K}
def run():
 e,w,_=list(shapes(7))[17];w=[tuple(map(int,u))for u in w];E=dict(zip(e,w));ca=reprm(7,e,w);gg=Counter(ca(g)for g in grams(e,w));gs=sorted(gg);assert len(gs)==188 and sum(gg.values())==341
 with tempfile.TemporaryDirectory()as tmp:
  tmp=Path(tmp);prev=Path.cwd();os.chdir(tmp)
  try:return get(gs,E,tmp)
  finally:os.chdir(prev)
def get(gs,E,tmp):
 exes={}
 for f,src in [('star4',ROOT),('tables',ROOT),('sites',BASE),('flow',BASE)]:
  exes[f]=tmp/f;subprocess.run(['c++','-O2','-std=c++17',str(src/(f+'.cpp')),'-o',str(exes[f])],check=True)
 W=[v for t,v in E.items()if 0 in t]
 with open('p4star4.keys','w')as h:
  for i,g in enumerate(gs):print(i,*(form(g,a,b)for a in W for b in W),file=h)
 with open('raw','w')as h:subprocess.run([str(exes['star4'])],stdout=h,check=True)
 with open('raw')as h:subprocess.run([str(exes['tables'])],stdin=h,check=True)
 orig=br.star;out=Counter();term=[]
 for i,g in enumerate(gs):
  if len(sys.argv)>2 and sys.argv[2]!='all'and int(sys.argv[2])!=i:continue
  U=cells(E,g);P=opts(E,g,U)if U else None
  if not P:continue
  br.star=lambda d:orig(d)if d<4 else load4(i,E,g)
  gen=br.board_dom(E,g,P);k=0;ct=0
  F=[u for u in product(range(-3,4),repeat=3)if u>(0,0,0)and form(g,u,u)==2]
  while True:
   B=list(itertools.islice(gen,3000))
   if not B:break
   with open('input','w')as h:
    print(len(B),len(F),file=h)
    for t in V:print(*E.get(t,(0,0,0)),file=h)
    for u in F:print(*u,file=h)
    for b in B:print(' '.join(str(x)for m in b for z in m for x in z),file=h)
   subprocess.run([str(exes['sites']),'input'],check=True,stdout=subprocess.DEVNULL)
   S=list(map(int,Path('input.pass').read_text().split()));ct+=len(S)
   R,n=recheck(exes['flow'],E,g,B,S,tmp,256)if S else([],0)
   T,n2=recheck(exes['flow'],E,g,B,R,tmp,8192)if R else([],0)
   out['first']+=len(R);out['second']+=len(T);out['nodes']+=n+n2
   for j in T:
    closed=next((f for f in F if not solve(E,g,B[j],f,F)),None)
    assert closed is not None,(i,k+j,'unresolved')
    term.append((i,k+j,closed))
   k+=len(B)
  if k:out['groups']+=1;out['boards']+=k;out['sites']+=ct
  print('gram',i,k,ct,flush=True)
 br.star=orig
 return dict(out),term
if __name__=='__main__':
 counts,term=run()
 if len(sys.argv)<3 or sys.argv[2]=='all':
  assert counts=={'groups':60,'boards':89164,'sites':2442,'first':27,'second':1,'nodes':47575}
  assert term==[(107,1299,(0,0,1))]
  from inventory import main
  main()
 print('PASS',counts,term)
