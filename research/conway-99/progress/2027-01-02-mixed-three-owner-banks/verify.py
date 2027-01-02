from pathlib import Path
from collections import Counter,defaultdict
from tempfile import TemporaryDirectory
import hashlib,os,subprocess,sys,argparse
P=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--phase',choices=('all','B','mixed'),default='all');phase=ap.parse_args().phase
B=P.parent/'2027-01-02-mixed-two-disjoint-edges';C=P.parent/'2027-01-02-mixed-path-and-two-pin-disjoint';G=P.parent/'2027-01-02-mixed-path-four-unique-ordinary'
def sha(b):return hashlib.sha256(b).hexdigest()
def ck(b,k):assert sha(b)==k,(sha(b),k);return b
def read(p,k):return ck(p.read_bytes(),k)
def run(p,buf):
 ns={'__file__':str(p),'__name__':'__main__'};sys.argv=[str(p)];exec(compile(buf,str(p),'exec'),ns);return ns
def change(s,a,b):assert s.count(a)==1,a;return s.replace(a,b)
def txt(q):return ' '.join(map(str,q))
def data(s):return ('\n'.join(s)+'\n').encode()
def gpp(exe,*src):subprocess.run(['g++','-std=c++17','-O2',*map(str,src),'-o',str(exe)],check=True)
def call(exe,*vs,stdin):return subprocess.check_output([exe,*map(str,vs)],input=stdin)
bs=read(B/'verify.py','d2074ea51960036a6b0bc7b98a5cfb302d548780bdbb5e3344b8fadb0f13bd44')
hs=read(B/'high.cpp','99991cceee4cc04d7350a2c5a2e331474ad37bea3b72d9e7c0289e4701be63e8').decode()
read(B/'pairs.cpp','1dd2f628985205d531ae63552aeb659976b5aa9186f3b11ec7cb788c0c057d23')
read(B/'single.cpp','15ff23f0c4bcb483e44ac6c9ad2fe9976e077f44d19cead009183c577983e362')
gs=read(G/'geometry.cpp','2abddba2d9e94887430d30d1a96fbb6355814e8438c808b9a4a7656111668eb8').decode()
x=run(B/'verify.py',bs);stream,receipts,ordinary,F,D=x['data'],x['ls'],x['o'],x['fg'],x['dg']
ck(stream,'05365946a04eb784ac3e08f18a269964298563390f058ebf9a7fe130833eeabb')
ck(receipts,'c4b703c39ae623002d54f3a353c7ba7f6d9a1b1a857ac6515e1d37a7cf64e891')
with TemporaryDirectory()as tmp:
 t=Path(tmp)
 if phase in ('all','B'):
  keep=set();pairCt=Counter()
  for ln in receipts.decode().splitlines():
   r,*a=ln.split()
   if r=='OPEN':
    h,i,j,_=map(int,a);keep.update(((h,i),(h,j)));pairCt[h]+=1
  keys=sorted(keep);assert len(keys)==54 and sum(pairCt.values())==28
  lines=[txt(F),txt(D)]
  for h,i in keys:
   T=x['reg'][h][i];pin={-1-v for v in T if v<0};vis=0
   for v in T[:7]:vis|=v if v>=0 else D[-1-v]
   w=65535^vis
   for k in pin:w&=~(1<<k)
   assert w.bit_count()==2;lines.append(txt((0,0,i,h,w,*T,*ordinary.H[h])))
  inp=data(lines)
  (t/'allhigh.cpp').write_text(change(hs,'int maxH=(b?3:4)-max(ht[0],ht[1]),minH=b?0:3;','int maxH=8,minH=0;'))
  gpp(t/'allhigh',t/'allhigh.cpp')
  out=call(t/'allhigh',len(keys),0,2,stdin=inp).decode().splitlines()
  vals=defaultdict(list);ends=[];ct=0
  for line in out:
   tag,*a=line.split();a=list(map(int,a))
   if tag=='END':
    k,d,j,i,h,num,comp,ok,over=a;assert (h,i)==keys[k] and over==0 and comp==len(vals[h,i]) and bool(comp)==bool(ok);ends.append(k);continue
   assert tag=='LIVE';k,fp,fm,n,*gg=a;assert len(gg)==n
   h,i=keys[k];u=x['reg'][h][i];j=16;lab=[]
   for v in u:
    if v<0:lab.append(-1-v)
    else:lab.append(j);j+=1
   assert j==26;loc=[lab[u.index(v)]if v in u else -1 for v in ordinary.H[h]]
   for z,v in enumerate(loc):
    if v<0:loc[z]=j;j+=1
   assert j==n and all((gg[z]&65535)==v for z,v in zip(loc,ordinary.H[h]))
   vals[h,i].append(tuple(sum(((gg[z]>>v)&1)<<k0 for k0,v in enumerate(lab)) for z in loc))
  assert ends==list(range(54));rows=['54']
  for h,i in keys:
   rr=sorted(set(vals[h,i]));ct+=len(rr);rows.append(txt((h,i,len(rr))));rows.extend(map(txt,rr))
  assert ct==22076
  (t/'rows').write_bytes(ck(data(rows),'bd1b4d317944ab106bfb70eee3afb4c73e7a8fff9e7056aa638bbf9578a7f6d0'));(t/'plans').write_bytes(receipts)
  ge=change(gs,'static int more(','bool joinedAll=false;\nstatic int more(')
  ge=change(ge,'const U T=S|D;','const U T=joinedAll?all:(S|D);')
  pt=' int cap=0;for(auto [u,k]:cols)'
  ge=change(ge,pt,''' if(joinedAll){std::vector<std::pair<U,int>> nxt;U extra=T&~used;for(auto [v,k]:cols)for(U s=extra;;s=(s-1)&extra){U z=v|s;bool ok=true;
  for(U q=z;ok&&q;q&=q-1)if(ban[lo(q)]&z)ok=false;if(ok)nxt.push_back({z,k});if(!s)break;}cols.swap(nxt);}
'''+pt)
  (t/'geom.cpp').write_text(ge);gpp(t/'bb',P/'joint.cpp',t/'geom.cpp')
  print('54 labeled sources; complete eight-high profiles',ct,flush=True)
  out=call(t/'bb',1,t/'plans',t/'rows',stdin=stream).decode().splitlines();ids=sorted(ordinary.reps)
  assert len(out)==len(ids)==243;acc=0
  for h,l in zip(ids,out):
   tg,*r=l.split();i,n,a,b,c,plans,matched,surv=map(int,r);acc+=pairCt[h]
   assert tg=='HOST'and i==h and n==len(x['reg'][h])and (a,b,c,surv)==(pairCt[h],0,acc,0)
  assert acc==28 and plans>=matched>0
  print('PASS B/B',acc,plans,matched,0)
 if phase in ('all','mixed'):
  bs=read(C/'verify.py','e027b8cfe2494fcc3124b8a0313a140a215f88bad42c8b4ed40bc8ed740a039b')
  read(C/'cross.cpp','aed6748a18088dc593cb1d30abb68153e25cdd17554f694ea3ceff43962a2ca3')
  stop=b'with TemporaryDirectory()as td:';assert bs.count(stop)==1
  z=run(C/'verify.py',bs[:bs.index(stop)]);s=iter(stream.decode().splitlines());u=iter(z['raw'].decode().splitlines())
  n=int(next(s));assert n==243==int(next(u));l1=['243'];l2=['243'];nrs=[]
  for k in range(n):
   h,b,*hdr=map(int,next(s).split());i,a,j,*hdr2=map(int,next(u).split());assert h==i and hdr==hdr2
   BB=[next(s)for _ in range(b)];A=[next(u)for _ in range(a)];PP=[next(u)for _ in range(j)];nrs.append((h,b,a,j))
   for out,m,rr in [(l1,a,A),(l2,j,PP)]:out.append(txt((h,b,m,*hdr)));out.extend(BB+rr)
  assert next(s,None)==next(u,None)==None
  gpp(t/'mix',G/'geometry.cpp',C/'cross.cpp')
  for lines,digest,i,tot in [(l1,'cdceaa1d197185f838c441feb3689a3f51ad1b9b3044d25554cadc0ed1132c66',2,575040),(l2,'9fc3dde9597ecfab58408a35a75892b33b74c3c2fc82d9f5e70c51a196d6d497',3,33215)]:
   inp=ck(data(lines),digest);res=call(t/'mix',1,stdin=inp).decode().splitlines();assert len(res)==243
   acc=0
   for rr,li in zip(nrs,res):
    h,b,j=rr[0],rr[1],rr[i];acc+=b*j;assert li.split()==['HOST',*map(str,(h,b,j,0,acc))]
   assert acc==tot;print('PASS mixed',acc,0)
