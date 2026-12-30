from pathlib import Path
import sys,json,tempfile,subprocess,hashlib,base64,gzip
from itertools import combinations
# Support CPython isolated mode without trusting cwd or site packages.
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
import station as s,block as b
def run(d):
 sr=(d/'survivors.tsv').read_bytes();mr=(d/'surv-marks.txt').read_bytes()
 assert s.sha(sr)=='70a9183348b852407c924638c5167f9658fa913545c953bac20db22a608bf923'and s.sha(mr)=='f5bce5f68fddf044b5310b5854cd22a875ce315f57269197b22e0aa6427c91b2'
 S=sr.decode().splitlines();M=mr.decode().splitlines()
 data=gzip.decompress(b''.join(base64.b64decode(f.read_text().strip(),validate=True)for f in sorted(P.glob('tails-*.b64'))))
 assert s.sha(data)=='209775f63d986065499a7b5f8029ed00848614a8fa6a278f08c5acefae5ddca9';bank=json.loads(data);base=bank.pop('base');s.run(S,M,base)
 count=0;cols=0;gap=10**20
 def acc(v):
  nonlocal count,cols,gap
  l,g=v;count+=1;cols+=l;gap=min(gap,g or gap)
 for i in (2245,1871):
  A=s.data(S[i],M[i]);H,B,L,U,*_=A;hist,post=bank[str(i)]
  for k,w in hist:
   assert 0<=k<len(B)and U[k]>0;acc(s.price(A,k,w));U[k]=0
  assert not s.contradict(A)
  keep=[j for j in range(len(B))if U[j]];A1=s.data(S[i],' '.join(M[i].split()[j]for j in keep));H,B,L,U,*_=A1
  print('PASS',i,'station propagation',len(hist),'live',len(B),flush=True)
  if i==2245:
   assert len(B)==49;cuts,w=post;X=[];R=[]
   for n in range(3):
    for J in combinations(range(14),n):
     m=sum(1<<k for k in J);X.append(([int(v&m==m)for v in B],99 if not n else 22 if n==1 else 1 if H[J[0]][J[1]]==-5 else 8))
   neg=[];upp=[];low=[]
   for J in combinations(range(14),3):
    m=sum(1<<k for k in J);v=[int(q&m==m)for q in B];a=all(H[k][l]==4 for k,l in combinations(J,2));R.append((v,4 if a else 1))
    if a:neg.append(([-t for t in v],-3))
   for k in range(len(B)):
    v=[int(k==j)for j in range(len(B))];upp.append((v,U[k]));low.append(([-t for t in v],-L[k]))
   R+=neg+upp+low
   for a,y in cuts:
    assert 0<=a<14 and len(y)==14 and all(type(v)==int for v in y)
    r=27*sum(y[q]*y[k]*H[q][k]for q in range(14)for k in range(14))+s.dot(H[a],y)**2
    v=[int(m>>a&1)*sum(y[k]*(9*(m>>k&1)-2)for k in range(14))**2 for m in B];R.append((v,r))
   acc(b.fin(B,X,R,w));print('PASS explicit full-coclique prices',len(cuts),flush=True);continue
  assert len(B)==90 and sum(H[13][j]==-5 for j in range(13))==13
  parts=b.partitions(B,L,U);assert len(parts)==39;O=b.orbits(B,H,parts)
  assert sorted(map(int,post))==sorted(O)
  for rep,orbit in sorted(O.items()):
   C,X,R,D,G,E=b.model(A1,parts[rep]);kind,receipt=post[str(rep)]
   if kind=='plain':acc(b.fin(C,X,R,receipt))
   else:
    assert kind=='star';arc,price=receipt;caps=[v[2]for v in C];mod=C,X,R,D,G,E
    for k,p in arc:
     assert 0<=k<len(caps)and caps[k]>0;acc(b.star(A1,parts[rep],mod,caps,k,p));caps[k]=0
    upper=[([int(k==i)for i in range(len(C))],u)for k,u in enumerate(caps)]
    acc(b.fin(C,X,R,price,upper))
   print('PASS',i,'partition',rep,'orbit',len(orbit),'allowed blocks',len(C),kind,flush=True)
 assert set(map(int,base))|{1871,2245}=={202,1870,1871,2050,2077,2157,2245,2729,4002,4104}
 print('PASS additional two diagrams',count,'integer certificates,',cols,'columns, min nonempty gap',gap,'; full ten-tail union empty',flush=True)
if __name__=='__main__':
 args=sys.argv[1:];front=Path(args[0]).resolve() if args else P.parent/'2026-12-30-j14-binary-front';price=Path(args[1]).resolve() if len(args)>1 else P.parent/'2026-12-30-j14-population-prices'
 if len(args)>2:run(Path(args[2]).resolve())
 else:
  with tempfile.TemporaryDirectory()as u:
   d=Path(u);subprocess.run([sys.executable,'-IBu',str(front/'verify.py'),u],check=True);subprocess.run([sys.executable,'-IBu',str(price/'verify.py'),str(front),u],check=True);run(d)

