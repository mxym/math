from pathlib import Path
import itertools as I, tempfile, subprocess as S, sys, json
if not __debug__:raise RuntimeError("assertions required")
d=Path(__file__).resolve().parent
poles=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else d.parent/'2026-12-31-127-long-two-poles'
gu=(10,17,96,1,2,4,4)
def run(c,**kw):return S.run(c,check=True,**kw)
def unmarked(tmp):
 form={};exec((poles/'form.py').read_text(),form)
 exe=tmp/'polar';run(['g++','-std=c++17','-O2',poles/'front.cpp','-o',exe])
 rr=run([exe],capture_output=True,text=True)
 assert rr.stderr.splitlines()==['2 170 128 184','3 0 0 0'];rows=[tuple(map(int,l.split()))for l in rr.stdout.splitlines()];assert len(rows)==len(set(rows))==184
 bins={}
 for a in rows:bins.setdefault(form['key'](a),a)
 bad={k:{j for j,_,_ in rec}for u in range(5)for k,rec in json.loads((poles/('prices-%d.json'%u)).read_text())}
 B=set();total=ok=0
 for i,a in enumerate(bins.values()):
  for j,item in enumerate(form['poles'](a)):
   total+=1
   if j not in bad.get(i,()):ok+=1;B.add(a[1:8])
 assert (len(bins),total,ok,len(B))==(46,341,61,12)
 return sorted(B)
def boards(bs):
 for B in bs:
  N=[sum((v>>i&1)<<(8+j)for j,v in enumerate(B))for i in range(8)]+[v|(gu[j]<<8)for j,v in enumerate(B)]
  for o in range(7):
   for ins in I.combinations([i for i in range(7)if i!=o and not(gu[o]>>i&1)],4):
    rem=tuple(sorted(set(range(7))-set(ins)-{o}))
    for s in I.combinations(ins,2):
     t=tuple(sorted(set(ins)-set(s)))
     if s>t or any(gu[a]>>b&1 for a,b in (s,t)):continue
     if any(sum(gu[i]>>j&1 for j in T)>1 for i in rem for T in (s,t)):continue
     for Q in I.combinations(range(8),3):
      ma=sum(1<<j for j in Q)
      if any((B[i]&ma).bit_count()>mx for g,mx in ((ins,2),(rem,1))for i in g):continue
      at=[17 if j in Q else 16 for j in range(8)]+[10 if j==o else 11 if j in rem else 4 if j in s else 6 for j in range(7)]
      yield N,at
def main():
 with tempfile.TemporaryDirectory()as folder:
  t=Path(folder);B=unmarked(t);b=list(boards(B));assert len(b)==4129
  m={};exec((d/'stars.py').read_text(),m);C=m['atoms'](1,0,0,0)
  assert len(C)==18 and [r[0]for r in C]==[2,5,2,5,2,5,2,5,5,5,1,2,2,12,31,5,5,3]
  allstars=[]
  for rr,bs,zs,i,ops,h in m['gen'](1,0,0,0):
   assert i==len(allstars);v=[u+zz for u,k in ops for zz in h[k]];assert len(set(v))==len(v) and all(len(u)==18 and sum(u)==14 for u in v);allstars.append(v)
  assert sum(map(len,allstars))==1873;print('front: 46 -> 341 -> 61 -> 12; 4129 marked boards; 1873 full stars',flush=True)
  with (t/'front').open('w')as f:
   print(len(C),*(r[0]for r in C),file=f)
   for z in allstars:
    print(len(z),file=f)
    for v in z:print(*v,file=f)
   print(len(b),file=f)
   for j,(nb,at)in enumerate(b):print(j,*nb,*at,file=f)
  a=json.loads((d/'prices.json').read_text());assert len(a['rays'])==31 and len(a['use'])==930 and sum(map(len,a['rays']))==2984
  with (t/'prices').open('w')as f:
   print(len(a['rays']),file=f)
   for y in a['rays']:print(len(y),*(u for k in y for u in k),file=f)
   print(len(a['use']),file=f)
   for row in a['use']:print(*row,file=f)
  exe=t/'proof';run(['g++','-O3','-std=c++17',d/'proof.cpp','-o',exe]);run([exe,t/'front',t/'prices'])
def quartic():
 from fractions import Fraction as R
 for k,lim,n in ((8,R(2200,51),43),(7,R(1155,37),31)):
  j=R(81,576);c=R(3,k*(k+2))-j/k
  assert R(6,k+4)>j and c>0 and (1-j)/c==lim and int(lim)==n
 print('quartic: 2200/51, 1155/37 -> at most 43/31 lines.')
if __name__=='__main__':main();quartic()

