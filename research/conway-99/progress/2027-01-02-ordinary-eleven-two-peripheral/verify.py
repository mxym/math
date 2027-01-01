"""Zhang, Yongxian. Full t=11, three peripheral source exclusion (no ordinary light pair)."""
from pathlib import Path
import sys,subprocess,tempfile,json,argparse,inspect,collections,functools
from hashlib import sha256
H=Path(__file__).resolve().parent;sys.path.insert(0,str(H))
from exact import mates,extend,certificate
from relabel import iso,gsign
def main():
 assert __debug__
 p=argparse.ArgumentParser()
 p.add_argument('--up',type=Path,default=H.parent/'2027-01-02-ordinary-coedge-cap-thirteen')
 p.add_argument('--prior',type=Path,default=H.parent/'2027-01-02-ordinary-no-uniform-four-edge')
 a=p.parse_args();sys.path.insert(0,str(a.prior.resolve()))
 from port import port
 src=inspect.getsource(port)
 pat="if de<rows.get(key,(1000,))[0]:rows[key]=(de,c)"
 assert src.count(pat)==1
 ns=port.__globals__.copy();exec(src.replace(pat,"rows.setdefault(key,[]).append((de,c))"),ns)
 cs=ns['port']()[11,3]
 assert len(cs)==5 and all(sum(c)==9 and not c[5] and c[4]for d,c in cs)
 # Independent C8 identity: positive remote support masks evaluated in three old negative tips.
 core=[53,77,83,106,154,166,169,212]
 cnt=collections.Counter()
 for p,neighbors in enumerate(core):
  for q in range(8):
   if not (neighbors>>q&1):continue
   P=[i for i in range(8)if i!=q and neighbors>>i&1]
   Q=[j for j in range(8)if j!=p and core[j]>>q&1]
   f=[i for i in P if any(core[t]>>i&1 for t in Q)]
   P=f+[i for i in P if i not in f]
   masks=sorted(sum(1<<k for k,i in enumerate(P)if core[j]>>i&1)for j in range(8)if j!=p and j not in Q)
   if len(f)==2:assert masks==[3,4,5,6]
   else:assert len(f)==3 and len(set(masks))==4 and all(1<=m.bit_count()<=2 and (7^m)in masks for m in masks)
   cnt[len(f)]+=1
 assert cnt=={2:16,3:16}
 with tempfile.TemporaryDirectory()as t:
  td=Path(t)
  def exe(n,*args,data=None):return subprocess.run([str(td/n),*map(str,args)],input=data,capture_output=True,text=True,check=True)
  for n,s in [('graphs',a.up/'edgegraphs.cpp'),('parts',a.up/'parts.cpp'),('screen',a.up/'maskgram.cpp'),('finite',H/'finite.cpp')]:
   subprocess.run(['c++','-O3','-std=c++17',str(s),'-o',str(td/n)],check=True)
  graphs=exe('graphs',9,8,0,9).stdout;assert len(graphs.splitlines())==771
  b=exe('parts',9,3,data=graphs);assert b.stderr.strip()=='graphs 771 assignments 6005 designs 6190'
  pre=exe('screen',11,data=b.stdout)
  assert pre.stderr.split()[:5]==['total','6180','10','0','calls']
  blocks=[list(map(int,x.split())) for x in pre.stdout.splitlines()]
  assert len(blocks)==10 and all(b[0]==1 and len(b)==12 for b in blocks)
  S=[b[1:]for b in blocks];data=''.join(' '.join(map(str,b))+'\n'for b in S)
  z=exe('finite',11,data=data);assert z.stderr.split()[:5]==['total','10','0','0','calls']
  grams=[(int(i),g)for i,g in map(str.split,z.stdout.splitlines())]
  assert len(grams)==18 and all(len(g)==55 for i,g in grams)
 reps=json.loads((H/'representatives.json').read_text());assert len(reps)==3
 tables={}
 for i in range(len(S)):
  for j,v in enumerate(reps):tables[i,j]=list(iso(S[i],v['S']))
 def transfer(i,g,pe,rep,rr):
  src=extend(S[i],pe);dst=extend(rep['S'],rep['pe'])
  for full,image in rr:
   ipr=[image[t]for t,b in enumerate(S[i])if b.bit_count()==2]
   priv=[t for t,b in enumerate(rep['S'])if b.bit_count()==2]
   P=full+[9+priv.index(k)for k in ipr]
   assert sorted(P)==list(range(12)) and sorted(image)==list(range(11))
   L=lambda b:sum(1<<v for j,v in enumerate(P)if b>>j&1)
   if any(L(b)!=dst[image[t]]for t,b in enumerate(src)):continue
   if gsign(rep['gram'],image)!=g:continue
   assert all(L(b)==rep['S'][image[t]]for t,b in enumerate(S[i]))
   A=extend(S[i],range(9,12));B=extend(rep['S'],range(9,12))
   assert all(L(b)==B[image[t]]for t,b in enumerate(A))
   return True
  return False
 occ=collections.Counter()
 for i,g in grams:
  for pe in [(10,11,9),(11,9,10)]:
   found=next((j for j,rep in enumerate(reps) if transfer(i,g,pe,rep,tables[i,j])),None)
   assert found is not None;occ[found]+=1
 assert sorted(occ.values())==[2,2,32]
 num=cols=0;gap=10**12
 for j,rep in enumerate(reps):
  s,g,pe=rep['S'],rep['gram'],rep['pe'];M=mates(extend(s,range(9,12)))
  w=[json.loads(line)for line in (H/f'proof{j}.jsonl').read_text().splitlines()]
  assert len(w)==len(M)
  cc=0
  for m,a in zip(M,w):
   nc,cost=certificate(s,g,pe,m,a);cc+=nc;gap=min(cost,gap)
  num+=len(w);cols+=cc;print('type',j,'copies',occ[j],'physical mates',len(M),'columns',cc,flush=True)
 assert num==126 and gap>=1
 print('PASS 771/6005/6190 -> 10 -> 18; both private cycles -> 3 named orbits; integer prices',num,'columns',cols,'minimum gap',gap)
if __name__=='__main__':main()
