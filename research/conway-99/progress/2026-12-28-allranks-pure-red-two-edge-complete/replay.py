"""Portable exact replay of selected or all two-edge pure-red marked pairs."""
import argparse,base64,collections,concurrent.futures,hashlib,json,lzma,os,pathlib,runpy,subprocess,sys,tempfile
SHA='e8d0e9504706db6b47a35f3080ba3ca5f737ec33715d6104bbd478c978ee09fd'
D=pathlib.Path(__file__).resolve().parent
mate=runpy.run_path(str(D/'exchange.py'))['mate']
TAG='onhdtpfxyg';CON={'o':('single','5','160','1'),'n':('single-inverse','5','160','1'),'d':('single-f7','8','900','1'),'t':('single-f7','6','180','1'),'h':('two',),'p':('price',),'f':('plain','full'),'x':('projected','6','250','1','0'),'y':('projected','6','250','1','1'),'g':('gate','3','20')}
def runbatch(args):
 exes,part=args;procs={};cnt=collections.Counter()
 try:
  for ix,b,tag,extra in part:
   cmd=[exes[CON[tag][0]],*CON[tag][1:]]
   if tag=='g':
    raw='B '+b;v=subprocess.run(cmd,input=raw+'\n',capture_output=True,text=True,check=True).stdout.splitlines()
    v=[list(map(int,l.split()))for l in v];assert len(v)==2 and all(len(x)==x[2]+3 for x in v)
    cnt['g_tested_sleeves']+=sum(x[0]for x in v);cnt['g_remaining_sleeves']+=sum(x[2]for x in v)
    if min(x[2]for x in v):
     inp=raw+' '+' '.join(str(k)for x in v for k in x[2:])+'\n'
     q=subprocess.run([exes['free'],'both'],input=inp,text=True,capture_output=True,check=True).stdout.splitlines();z=list(map(int,q[-1].split()))
     assert z[:2]==[x[0]for x in v]and len(q)-1==z[6]and sum(z[10::3])==z[5];cnt['g_panels']+=z[5]
     if z[6]:
      lines=[l.split()for l in q[:-1]];assert all(len(l)==43 and l[0]=='U'for l in lines)
      inp=''.join('B '+' '.join(l[1:])+'\n'for l in lines)
      t=subprocess.run([exes['free'],'deep'],input=inp,text=True,capture_output=True,check=True).stdout.splitlines()
      states=[list(map(int,s.split()))for s in t];assert len(states)==len(lines)and all(len(s)==4 and not s[0]for s in states)
      cnt['g_deep_panels']+=len(states);cnt['g_deep_nodes']+=sum(s[2]for s in states)
    cnt[tag]+=1;continue
   if extra is not None:
    assert tag in 'pf'and len(extra)==2;flip,expected=extra
    if flip:b=' '.join(map(str,mate(tuple(map(int,b.split())))))
   if tag=='p':
    assert len(expected)==466
    z=subprocess.run(cmd,input='1 '+' '.join(map(str,expected))+' '+b+'\n',text=True,check=True,capture_output=True)
    x=list(map(int,z.stdout.split()));assert len(x)==5 and x[:2]==[1,1] and min(x[2:])>0
    cnt['price_columns']+=x[2];cnt[tag]+=1;continue
   if tag not in procs:procs[tag]=subprocess.Popen(cmd,stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
   p=procs[tag];p.stdin.write('B '+b+'\n');p.stdin.flush();a=list(map(int,p.stdout.readline().split()))
   if tag in 'hf':
    k={'h':9,'f':3}[tag];assert len(a)>=k+3 and not a[k+1] and len(a)==k+3+3*a[k+2] and sum(a[k+5::3])==a[k],(ix,a)
    if tag=='f':assert a==expected
    cnt[tag+'_panels']+=a[k]
   else:
    assert len(a)==8 and a[0]==1 and a[1]in(0,3),(ix,tag,a)
    cnt[tag+'_sleeves_in_successful_root']+=a[2+a[1]//3];cnt[tag+'_nodes']+=a[4]+a[6]
   cnt[tag]+=1
  for p in procs.values():p.stdin.close();assert p.wait()==0
 finally:
  for p in procs.values():
   if p.poll()is None:p.kill();p.wait()
 return cnt
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--roots');ap.add_argument('--jobs',type=int,default=1);ap.add_argument('--shard',default='0/1');ap.add_argument('--allow-partial',action='store_true');ap.add_argument('--ids',help='optional comma-separated literal representative indices');p=ap.parse_args()
 si,sn=map(int,p.shard.split('/'));assert 0<=si<sn and 1<=p.jobs<=64
 with tempfile.TemporaryDirectory()as td:
  t=pathlib.Path(td)
  if p.roots:raw=pathlib.Path(p.roots).read_bytes()
  else:
   sub=t/'roots.txt';subprocess.run([sys.executable,'-IB',str(D/'census.py'),'--out',str(sub)],check=True);raw=sub.read_bytes()
  assert hashlib.sha256(raw).hexdigest()==SHA;bs=raw.decode().splitlines()
  packed=lzma.decompress(base64.b64decode((D/'routes.b64').read_bytes()))
  assert hashlib.sha256(packed).hexdigest()==(D/'routes.sha256').read_text().strip()
  rules,extra=json.loads(packed);assert len(rules)==len(bs)==53914 and set(rules)<=set('onxgp'+('?'if p.allow_partial else ''))
  assert {int(k)for k in extra}=={i for i,k in enumerate(rules)if k in 'pf'}
  sub=[(i,b,tag,extra.get(str(i)))for i,(b,tag)in enumerate(zip(bs,rules))if i%sn==si and tag!='?']
  if p.ids is not None:
   use=set(map(int,p.ids.split(',')));assert use and all(0<=i<53914 for i in use);sub=[q for q in sub if q[0]in use];assert len(sub)==len(use)
  sources={CON[tag][0]for i,b,tag,extra in sub};ex={}
  if 'gate' in sources:
   def function_body(f,n):
    src=f.read_text();i=src.index(n);j=src.index('{',i)+1;k=j;depth=1
    while depth:
     depth+=int(src[k]=='{')-int(src[k]=='}');k+=1
    return src[i:k]
   for name,fingerprint in [('vector<Sleeve> sleeves','97367afa452a9fa8'),('vector<U> core_bank','eb57249a753f06e4'),('vector<U> cells(','f24112a6c626e676')]:
    a=function_body(D/'gate.cpp',name);b=function_body(D/'free.cpp',name);assert a==b and hashlib.sha256(a.encode()).hexdigest().startswith(fingerprint)

  if 'gate'in sources:sources.add('free')
  for src in sorted(sources):
   ex[src]=str(t/src);subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17',str(D/(src+'.cpp')),'-o',ex[src]],check=True)
  batches=[(ex,sub[i:i+32])for i in range(0,len(sub),32)];ct=collections.Counter()
  with concurrent.futures.ThreadPoolExecutor(max_workers=p.jobs)as pool:
   for k,rez in enumerate(pool.map(runbatch,batches),1):
    ct.update(rez)
    if k%50==0:print('verified',sum(ct[x]for x in TAG),'of',len(sub),flush=True)
  assert sum(ct[x]for x in TAG)==len(sub);print('PASS:',len(sub),'of',len(bs),'(shard %d/%d)'%(si,sn),dict(ct),flush=True)
  if len(sub)==53914 and '?'not in rules:print('Every representative and therefore every 2-edge labelled board is excluded without an F7 rank assumption.')
  else:print('This run is a shard/partial check; it does not certify the whole domain by itself.')
if __name__=='__main__':main()
