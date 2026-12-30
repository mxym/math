from pathlib import Path
import os,tempfile,subprocess,sys,json,hashlib,runpy,itertools,shutil
P=Path(__file__).resolve().parent
def main(W,S,only=None):
 old=runpy.run_path(str(S/'verify.py'));num,fmt,bit=map(old.get,('num','fmt','bit'))
 assert hashlib.sha256((S/'front17.cpp').read_bytes()).hexdigest()=='d16a625ffb9838a9120f30fb79ad523a4bde2f3846fd3e6d8fd1eac45bf113f6'
 assert hashlib.sha256((S/'rulings.tsv').read_bytes()).hexdigest()=='72c0e1bd4e35aa3b75ef0243cea7790e6b19e7221d38981a88a9173f06ec5fb0'
 forms=runpy.run_path(str(S/'profiles.py'))['forms'];profiles=[]
 for p,words in forms(17):
  if any(k%2 for k in words)or any(s in {(1,5,5),(1,5,7),(3,3,5)} for s in old['planes'](p)):continue
  V=[old['word'](p,j)for j in range(1,8)if words[j-1]==6]
  if any(a&b for a,b in itertools.combinations(V,2)):continue
  profiles.append(''.join(map(str,p)))
 X=json.loads((P/'expected.json').read_text());assert len(profiles)==41 and set(profiles)==set(X)
 for nm in ('front17.cpp','rulings.tsv'):shutil.copy(S/nm,W/nm)
 for nm in ('split.cpp','split.hpp','exact17tri.cpp','short17.cpp','parity17.cpp'):shutil.copy(P/nm,W/nm)
 f=(W/'front17.cpp').read_text();a,b=f.rsplit(' for(U q:cur)',1);assert b.startswith('{auto R=lift');(W/'pre.cpp').write_text(a+(P/'pre.inc').read_text())
 for nm in ('front17','pre','split','exact17tri','short17','parity17'):
  subprocess.run([os.environ.get('CXX','c++'),'-O3','-std=c++17','-fsanitize=signed-integer-overflow,shift','-fno-sanitize-recover=all',W/(nm+'.cpp'),'-o',W/nm],check=True)
 def proc(args,buf=None):return subprocess.run(args,input=buf,capture_output=True,check=True)
 by={n:set()for n in range(14,18)}
 for s in sorted(profiles,key=lambda x:(x!='01131335',x)):
  if only is not None and s!=only:continue
  z=int(s[0]);n=17-z
  if s=='01131335':
   f=proc([W/'pre',s,W/'rulings.tsv']);assert len(f.stdout.splitlines())==200
   tmp=W/'split.pre';tmp.write_bytes(f.stdout);B=set()
   for i in range(199):
    r=proc([W/'split',s,tmp,str(i),str(i+1)]);assert r.stderr.splitlines()[-1].startswith(f'DONE {i} {i+1} '.encode());B.update(map(num,r.stdout.splitlines()))
    if i%25==24:print('wide split parts',i+1,'of 199',flush=True)
   assert len(B)==3795;buf=''.join(map(fmt,sorted(B))).encode()
  else:
   r=proc([W/'front17',s,W/'rulings.tsv']);assert r.stderr.splitlines()[-1].startswith((b'DONE',b'impossible'))
   G=[num(v)for v in r.stdout.splitlines()];assert len(set(G))==len(G);buf=''.join(fmt(sum(bit(g,i+z,j+z)<<(j*(j-1)//2+i)for j in range(n)for i in range(j)))for g in G).encode()
  for exe in [['exact17tri',str(n),str(int(n==17)),'1']]+([['short17',str(n),'1'],['parity17']]if n==17 else []):
   buf=proc([W/exe[0],*exe[1:]],buf).stdout
  ls=sorted(set(map(num,buf.splitlines())));assert len(ls)==len(buf.splitlines());text=''.join(map(fmt,ls));assert [len(ls),hashlib.sha256(text.encode()).hexdigest()]==X[s],s
  by[n].update(ls);(W/(s+'.rows')).write_text(text);print('PASS profile',s,n,len(ls),flush=True)
 sizes=[len(by[n])for n in sorted(by)]
 if not only:assert sizes==[5,1,204,2570];print('PASS 41 complete binary profiles, necessary active diagrams by 14..17 labels',sizes,flush=True)
if __name__=='__main__':
 S=Path(sys.argv[1]).resolve()if len(sys.argv)>1 else P.parent/'2026-12-30-native-nineteen-span-fifteen'
 if len(sys.argv)>2:
  W=Path(sys.argv[2]);W.mkdir(parents=True,exist_ok=True);main(W,S,sys.argv[3]if len(sys.argv)>3 else None)
 else:
  with tempfile.TemporaryDirectory()as w:main(Path(w),S)
