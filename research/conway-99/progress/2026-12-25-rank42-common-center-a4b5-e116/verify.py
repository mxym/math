'''Exact full replay. Inputs: pinned 5196-boards directory, and both-optional proof directory.'''
import argparse,hashlib,os,re,runpy,json,subprocess,sys
from pathlib import Path
from tempfile import TemporaryDirectory
from concurrent.futures import ThreadPoolExecutor
src=Path(__file__).resolve().parent
sys.path.insert(0,str(src))
import domain,coarse,core
def sha(x):return hashlib.sha256(x.read_bytes()).hexdigest()
def call(argv,sin=None,sout=None):
 with (open(sin,'rb')if sin else open(os.devnull,'rb'))as i,(open(sout,'wb')if sout else open(os.devnull,'wb'))as o:
  p=subprocess.run(list(map(str,argv)),stdin=i,stdout=o,stderr=subprocess.PIPE,check=True);return p.stderr.decode()
def lines(p):return Path(p).read_text().splitlines()
def wit(l):
 a=l.split();assert a[0]=='WITNESS';n,*v=map(int,a[1:]);M=v[:35]+[0];c=v[35:];assert len(c)==n<=36
 assert all(0<=x<1<<35 and not(M[j]>>j&1)for j,x in enumerate(M));assert all((M[i]>>j&1)==(M[j]>>i&1) and ((M[i]&M[j]).bit_count()+(M[i]>>j&1)<=2)for i in range(35)for j in range(i))
 E=sum(m.bit_count()for m in M)//2;assert E==116;val=sum(c[i]*c[j]*(27*(i==j)+1-9*(M[i]>>j&1)) for i in range(n)for j in range(n));assert val<0;return n,val
def main():
 ap=argparse.ArgumentParser();ap.add_argument('boards',type=Path);ap.add_argument('predecessor',type=Path);ap.add_argument('--jobs',type=int,default=2);args=ap.parse_args();boards=args.boards.resolve();prev=args.predecessor.resolve();assert 1<=args.jobs<=8
 assert sha(prev/'prepare.py')=='a7cd8e930ee1072b0ec559cfd9ac4d570dbb45b8d64f7f0e38b3d988d36a1b00' and sha(prev/'excluded-ids.txt')=='9c477550f0bceabd3f42b401bbe9ad8b2ef78ebecf5368ff3b9561e8a310982c'
 prep=runpy.run_path(str(prev/'prepare.py'));p=prep['read'](boards/'block22.in',prep['I0']);bd=prep['read'](boards/'boards.txt',prep['I1']);bad=set(map(int,(prev/'excluded-ids.txt').read_text().split()));assert len(bd)==5196 and len(bad)==759
 with TemporaryDirectory()as td:
  t=Path(td);os.chdir(t);P={i:a for i,*a in p[1:]};m={s:t/s for s in ('joint45field','joint45sites','joint45pairs','core116boards','support','pair','glue')}
  def build(s):subprocess.run(['c++','-std=c++17','-O3',str(src/(s+'.cpp')),'-o',str(m[s])],check=True)
  with ThreadPoolExecutor(max_workers=args.jobs)as ex:list(ex.map(build,m))
  with open('pair45boards','w')as f:
   print(len(bd)-len(bad),file=f)
   for idx,(k,*bb)in enumerate(bd):
    if idx not in bad:print(*prep['mat'](k,bb,P),file=f)
  assert sha(t/'pair45boards')=='3b0d5494cba39f8dbf387fa83860e59b1769a19aade4f640ed3b363003d34c0b'
  r=domain.domain();assert len(r)==169;domain.emit(r,'full.in');se,pr=domain.profiles()
  with open('profile45.def','w')as f:
   print(len(pr),file=f)
   for k,v in zip(se,pr):print(k,*v,file=f)
  st=call([m['joint45field']],'full.in','field.out');r=[tuple(map(int,l.split()))for l in lines('field.out')];assert len(r)==6;domain.emit(r,'six.in')
  call([m['joint45sites']],'six.in','joint45site.ok');ff={tuple(map(int,v[:-1])):list(map(int,v[-1]))for l in lines('joint45site.ok')if(v:=l.split())}
  keep=coarse.prove(r,ff,src/'coarse-prices.json');z=(0,0,1,2,1,1,10,14,1,2,3,116);assert set(keep)=={z,(0,0,2,1,1,1,10,14,2,1,3,116)};print('parameter rows 169 -> 6 -> 2 exchanged orientations',flush=True)
  domain.emit([z],'one.in');call([m['joint45pairs']],'one.in','joint45pairs.ok');pp=list(map(int,lines('joint45pairs.ok')[0].split()[-1]));call([m['core116boards']],sout='core116-boards.txt');assert len(lines('core116-boards.txt'))==1164
  print(core.verify(z,ff[z],pp,src/'core-prices.json.gz','support116.def'),flush=True)
  logs=call([m['support'],0,4437,'support116.records'],sout='support.dat');L=lines('support.dat');ar=[list(map(int,v.split()))for v in L];assert len(ar)==101 and sum(r[1]>0 and r[2]>0 for r in ar)==88 and sum(r[3]*r[4]for r in ar)==4471855 and sum(r[3]+r[4]for r in ar)==45187;print('complete 22-site records: 45187; joined candidates: 4471855;',logs.splitlines()[-1],flush=True)
  logs=call([m['pair'],0,649],sout='suppjoin.pairs');assert len(lines('suppjoin.pairs'))==79021;print(logs.splitlines()[-1],flush=True)
  logs=call([m['glue'],0,649],sout='terminal');assert logs.splitlines()[-1]=='FINALCSP 79021 46147 371 561 1 0 1 0',logs.splitlines()[-1];v=lines('terminal');assert len(v)==1;print(logs.splitlines()[-1],'terminal signed form',wit(v[0]),flush=True)
  print('PASS common-center 4/5 edge layer 116 excluded, hence E <= 115. No whole-interface exclusion.')
if __name__=='__main__':main()
