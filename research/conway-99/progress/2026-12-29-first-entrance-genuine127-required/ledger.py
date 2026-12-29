"""Certify audited domain coverage from actually forwarded charts only--never from circular promises about other jobs."""
import ast,json,hashlib,sys
from pathlib import Path
def audit(dom,orbits,front,logs,progress=False,choice_file=None):
 dom=Path(dom);assert hashlib.sha256(dom.read_bytes()).hexdigest()=='5f578af4c722de352592de6b69557799b2e6c72feea42b409f8881921272ba29'
 R=[int(l.split()[0])for l in Path(orbits).read_text().splitlines()];size=len(R)
 assert size==454414 and len(set(R))==334233 and all(r<=i and R[r]==r for i,r in enumerate(R))
 sb={};choice={};seen=set();covered=set();st={};sha=hashlib.sha256()
 for i in range(227207,len(R)):sb.setdefault(R[i],i)
 for l in Path(front).read_text().splitlines():
  try:j=json.loads(l)
  except ValueError:
   if progress:continue
   raise
  k=j['lo'],j['n'];assert k not in st or st[k]==j;st[k]=j
 counts=[];nrun=nsame=nold=0
 for nm,lo0 in [('a',0),('b',227207),('c',365000),('d',420000),('e',400000),('f',444000)]:
  f=Path(logs)/('signed-'+nm+'.log')
  if not f.exists():continue
  prev=lo0;stat=[0]*9
  for l in f.read_text().splitlines():
   if not l.startswith('checkpoint '):continue
   try:_,end,arr=l.split(' ',2);hi=int(end);cs=ast.literal_eval(arr)
   except (ValueError,SyntaxError):
    if progress:continue
    raise
   assert len(cs)==9 and cs[-1]==0 and cs[0]==cs[1]==hi-lo0 and hi>prev
   assert all(x<=y for x,y in zip(stat,cs))
   ids=list(range(prev,hi));j=st.get((prev,hi-prev))
   if j:
    A,B,C=j['A'],j['B'],j.get('C',365000)
    incl=[];within=prior=0;t=set()
    for i in ids:
     r=R[i]
     if r<A or sb.get(r,size)<B or 365000<=i<C or 420000<=i<j.get('D',420000) or 400000<=i<j.get('E',400000) or 444000<=i<j.get('F',444000):prior+=1;continue
     if r in t:within+=1;continue
     t.add(r);incl.append(i)
    assert (len(incl),prior,within)==(j['run'],j['prior'],j['within'])
    h=hashlib.sha256(json.dumps(incl).encode()).hexdigest()
    assert h==j['forward_sha'];nold+=prior;nsame+=within
   else:incl=ids
   for i in incl:choice[R[i]]=min(i,choice.get(R[i],i))
   nrun+=len(incl);seen.update(R[i]for i in incl);covered.update(ids)
   sha.update((nm+' '+str(prev)+' '+str(hi)+' '+' '.join(map(str,incl))+'\n').encode())
   prev=hi;stat=cs
  counts.append((nm,lo0,prev,stat))
 print('literal interval union',len(covered),'of',size,'; distinct physically checked orbits',len(seen),'of',len(set(R)),'; all final tests empty.')
 print('forwarded',nrun,'prior_not_counted',nold,'within_not_counted',nsame,'; forwarded cumulative SHA',sha.hexdigest())
 print('remaining orbit classes',len(set(R)-seen),'remaining labelled charts',sum(r not in seen for r in R))
 for c in counts:print(*c)
 if not progress:assert set(R)==seen,'cover incomplete'
 if choice_file:
  assert not progress and set(choice)==set(R) and all(R[v]==r for r,v in choice.items())
  mask=bytearray((len(R)+7)//8)
  for v in choice.values():mask[v//8]|=1<<(v%8)
  import zlib,base64,textwrap
  Path(choice_file).write_text('\n'.join(textwrap.wrap(base64.b64encode(zlib.compress(bytes(mask),9)).decode(),96))+'\n')
  print('oriented representatives',len(choice),'using alternate verified labels',sum(r!=v for r,v in choice.items()),'physical bit mask SHA',hashlib.sha256(mask).hexdigest())
 return seen
if __name__=='__main__':audit(*sys.argv[1:5],progress='--progress'in sys.argv,choice_file=(sys.argv[sys.argv.index('--pick')+1]if '--pick'in sys.argv else None))
