from pathlib import Path
import itertools as I, collections as C, json, subprocess as S, tempfile, sys
if not __debug__:raise RuntimeError("assertions required")
d=Path(__file__).resolve().parent
poles=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else d.parent/'2026-12-31-127-long-two-poles'
gu=(10,17,96,1,2,4,4)
def run(cmd,**kw):return S.run(cmd,check=True,capture_output=True,text=True,**kw)
def front(t):
 # Read the explicitly certified survivor domain from the published polar verifier's own ordering.
 mod={};exec((poles/'form.py').read_text(),mod)
 p=t/'poles';run(['g++','-O2','-std=c++17',poles/'front.cpp','-o',p]);a=run([p]);assert a.stderr.splitlines()==['2 170 128 184','3 0 0 0']
 bins={};rows=[tuple(map(int,l.split()))for l in a.stdout.splitlines()];assert len(rows)==len(set(rows))==184
 for r in rows:bins.setdefault(mod['key'](r),r)
 assert len(bins)==46
 bad={k:{j for j,_,_ in v}for i in range(5)for k,v in json.loads((poles/('prices-%d.json'%i)).read_text())}
 allrows=0;s=0;B=set()
 for k,r in enumerate(bins.values()):
  pp=list(mod['poles'](r));allrows+=len(pp)
  for j,q in enumerate(pp):
   if j in bad.get(k,()):continue
   s+=1;B.add(tuple(r[1:8]))
 assert (allrows,s,len(B))==(341,61,12)
 R=[]
 for b in sorted(B):
  for o in range(7):
   for u,v in I.combinations([j for j in range(7)if j!=o and not (gu[o]>>j&1)],2):
    for x,y in I.combinations([h for h in range(8)if b[u]&b[v]&(1<<h)],2):
     if ((b[o]>>x)&1)+((b[o]>>y)&1)!=1:continue
     R.append([len(R),o+8,u+8,v+8,*b,*[2 if h in (x,y)else 1 for h in range(8)]])
 assert len(R)==57
 for n in ('cells','groups'):run(['g++','-O2','-std=c++17',d/(n+'.cpp'),'-o',t/n])
 a=run([t/'cells']);assert a.stderr.splitlines()==['8 192 7','10 480 6']
 (t/'cells.txt').write_text(a.stdout)
 a=run([t/'groups',t/'cells.txt'],input=''.join(' '.join(map(str,r))+'\n'for r in R))
 tally=[list(map(int,l.split()))for l in a.stdout.splitlines()]
 assert len(tally)==57 and [v[0]for v in tally]==list(range(57))
 P=[(R[j],v[1])for j,v in enumerate(tally)if v[1]]
 assert sorted(n for _,n in P)==[492,1216]
 print('PASS polar 46 -> 341 -> 61 -> 12 unmarked; 57 forced marked cases -> 2, group completions 492 / 1216.',flush=True)
 return P
def columns(cnt,opts):
 # Integer rows keyed by their geometric meaning, independent of enumeration order.
 row={}
 for i,k in enumerate(cnt):
  row[('n',i)]=k
  for j in range(i,len(cnt)):row[('p',i,j)]=2*k*(cnt[j]-(i==j))
 for x,vs in enumerate(opts):
  for v in vs:
   hits=[(i,t) for i,t in enumerate(v)if t];a={('n',x):1}
   for i,p in hits:
    if i!=x:a[('e',min(i,x),max(i,x))]=p if i>x else -p
    if i>=x:a[('p',x,i)]=a.get(('p',x,i),0)+p
    for j,q in hits:
     if i<=j:key=('p',i,j);a[key]=a.get(key,0)+p*(q-(i==j))
   yield row,a
def proof(P):
 st={};exec((d/'stars.py').read_text(),st);setup,stars=st['setup'],st['stars']
 ref={};exec((d/'refine.py').read_text(),ref);refine=ref['refine']
 ps=json.loads((d/'prices.json').read_text());assert len(ps)==2
 c=setup(10,1,0)[0];assert len(c)==24
 ops=[[]for _ in c]
 for x,vs,z in stars(10,1,0):
  for br,pv in vs:ops[x].extend(tuple(br+zz)for zz in z[pv])
 for x,miss in ((20,2),(22,1),(23,0)):
  ops[x]=[v for v in ops[x]if all(v[4*i]+v[4*i+1]==(2 if i==miss else 1) and v[4*i+2]+v[4*i+3]==(2 if i==miss else 1)for i in range(3))]
  if x==22:ops[x]=[v for v in ops[x]if all(v[4*i]==v[4*i+2]==v[13+i]==1 for i in (0,2))and v[12]==0]
  else:ops[x]=[v for v in ops[x]if v[12]==1]
 old=ops[12];tot=0
 for (r,ng),pr in zip(P,ps):
  _,o,a,b=r[:4];bb=r[4:11]
  N=[sum(((v>>i)&1)<<(8+j)for j,v in enumerate(bb))for i in range(8)]+[v|(gu[j]<<8)for j,v in enumerate(bb)]
  pa,pb=sorted([i for i in range(8)if r[11+i]==2],key=lambda x:-(N[o]>>x&1))
  at=[18 if j<8 else 13 for j in range(15)]
  for j,x in [(pa,20),(pb,22),(o,12),(a,0),(b,2)]:at[j]=x
  ops[12]=[v for v in old if v[20]==v[23]==1 and v[22]==0 and v[13]==gu[o-8].bit_count()]
  cnt,vs=refine(c,ops,N,at)
  assert len(cnt)==sum(1 for i in range(24)if i not in at)+15 and sum(cnt)==99 and all(vs)
  assert pr['board']==r[1:] and all(isinstance(z[-1],int)for z in pr['y'])
  y={tuple(v[:-1]):v[-1]for v in pr['y']};assert len(y)==len(pr['y'])
  it=columns(cnt,vs);nn=0;g=0
  for n,ar in zip(cnt,vs):
   val=[]
   for _ in ar:
    rhs,col=next(it);val.append(sum(t*y.get(key,0)for key,t in col.items()));nn+=1
   g+=n*min(val)
  g-=sum(t*y.get(key,0)for key,t in rhs.items())
  assert g>0 and g==pr['gap'] and nn==pr['cols']
  tot+=len(y);print(f'PASS {ng} extensions: {nn} unrestricted full columns, {len(y)} terms, integer margin {g}.',flush=True)
 print('PASS no exterior A2 for any true 444; all ranks, all palettes.',flush=True)
if __name__=='__main__':
 with tempfile.TemporaryDirectory()as td:proof(front(Path(td)))
