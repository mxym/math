"""All candidate data are regenerated. The supplied integer prices are the only untrusted hints."""
from pathlib import Path
import sys,tempfile,subprocess,base64,lzma,json,hashlib
sys.path.insert(0,str(Path(__file__).resolve().parent))
from boards import *
from flow import recheck
from anchor import ledger as named_ledger,cloud
ROOT=Path(__file__).resolve().parent
def pack(o):return ' '.join(str(int(n))for n in o)
def finish(E,g,B,j):
 [(ident,(tag,t,s,leaves))]=json.loads(lzma.decompress(base64.b64decode((ROOT/'hard-100.txt').read_bytes())))
 assert tag=='anchor' and j==ident==34550 and (t,s)==(8,3)
 C=list(cloud(E,g,B[j],t,s));assert len(C)==len(leaves)==2
 seen=[]
 for N,(tag,y) in zip(C,leaves):
  assert tag=='leaf';cs,b=named_ledger(E,g,B[j],t,s,N);yy=dict(y)
  assert len(yy)==len(y) and all(isinstance(i,int)and isinstance(w,int)and 0<=i<len(b)for i,w in y)
  low=min(sum(yy.get(i,0)*w for i,w in c)for c in cs);rhs=sum(v*yy.get(i,0)for i,v in enumerate(b))
  # All columns are actual undirected edge populations of this one refined partition.
  assert rhs<693*low
  seen.append((len(cs),len(b),rhs,low))
 assert seen==[(857,1087,-9863,-2),(886,1104,-7190,-2)]
 return len(C)
def run(index=None,onlyroots=False):
 e,w,_=list(shapes(7))[25];w=[tuple(map(int,x))for x in w];E=dict(zip(e,w));ca=reprm(7,e,w);gs=Counter(ca(g)for g in grams(e,w))
 assert len(gs)==124 and sum(gs.values())==499
 q1,q2=star(2),star(3);assert (len(q1),sum(map(len,q1.values())),len(q2),sum(map(len,q2.values())))==(4,5,52,522)
 acc=Counter()
 with tempfile.TemporaryDirectory()as tmp:
  tmp=Path(tmp);exe=tmp/'sites';subprocess.run(['c++','-O2','-std=c++17',str(ROOT/'sites.cpp'),'-o',str(exe)],check=True)
  exef=tmp/'flow'
  if not onlyroots:subprocess.run(['c++','-O2','-std=c++17',str(ROOT/'flow.cpp'),'-o',str(exef)],check=True)
  for i,(g,size)in enumerate(sorted(gs.items())):
   if index is not None and i!=index:continue
   U=cells(E,g);P=opts(E,g,U)if U else None
   if not P:continue
   B=list(board_dom(E,g,P));acc['boards']+=len(B)
   if not B:continue
   acc['board grams']+=1
   F=[u for u in product(range(-3,4),repeat=3)if u>(0,0,0)and form(g,u,u)==2]
   inp=tmp/'input';z=(0,0,0)
   with inp.open('w')as h:
    print(len(B),len(F),file=h)
    for t in V:print(*E.get(t,z),file=h)
    for f in F:print(*f,file=h)
    for b in B:print(pack(x for m in b for v in m for x in v),file=h)
   subprocess.run([str(exe),str(inp)],check=True,stdout=subprocess.DEVNULL)
   keep=list(map(int,(tmp/'input.pass').read_text().split()));acc['site survivors']+=len(keep)
   if onlyroots:print('gram',i,'boards',len(B),'integer site survivors',len(keep),flush=True);continue
   rem,n=recheck(exef,E,g,B,keep,tmp,256) if keep else ([],0)
   rem2,n2=recheck(exef,E,g,B,rem,tmp,8192) if rem else ([],0)
   acc['after 256']+=len(rem);acc['after 8192']+=len(rem2);acc['flow nodes']+=n+n2
   for j in rem2:
    assert i==100
    acc['named prices']+=finish(E,g,B,j)
   print('gram',i,'boards',len(B),'site survivors',len(keep),'first/deep unresolved',len(rem),len(rem2),flush=True)
 if index is None:
  assert (acc['board grams'],acc['boards'],acc['site survivors'])==(29,171795,4250)
  if not onlyroots:assert (acc['after 256'],acc['after 8192'],acc['flow nodes'],acc['named prices'])==(98,1,177220,2)
 print('PASS',dict(acc))
if __name__=='__main__':run(None if len(sys.argv)<2 or sys.argv[1]=='all'else int(sys.argv[1]),'--domain' in sys.argv)
