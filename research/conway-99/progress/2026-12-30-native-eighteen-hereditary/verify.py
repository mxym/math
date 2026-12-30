from pathlib import Path
import tempfile,sys,hashlib,shutil,runpy,base64,gzip,json,math
P=Path(__file__).resolve().parent
S18=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P.parent/'2026-12-30-native-eighteen-span-fifteen'
S19=Path(sys.argv[2]).resolve() if len(sys.argv)>2 else P.parent/'2026-12-30-native-nineteen-span-fifteen'
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(S18/'verify.py')=='e3add8a4f673a6405854c5e5d054abba566c1a1b09586ed3a88e76e0160984fb'
assert sha(S19/'station.cpp')=='cf3590b47f63f2b5e6adc34f4978c006254d658fd44db143a3ed52c7dad58453'
def records(key):
 return json.loads(gzip.decompress(b''.join(base64.b64decode(p.read_text().strip(),validate=True)for p in sorted(P.glob(key+'-*.b64')))))
base=records('simple');assert len(base)==79 and sum(map(len,base.values()))==7426
hard=44527457161276848420158976287649882017783968;terminal=records('physical');assert terminal[0]=='flow'and len(terminal[2])==19
main=runpy.run_path(str(S18/'verify.py'))['main'];g=main.__globals__;oldread=g['read'];used=set()
def read(key):
 if key=='base':
  q=oldread(key)
  for name in q:
   sig=name.split('/',1)[1]
   if sig in base:q[name]=base[sig];used.add(sig)
  return q
 if key==f'tail-{hard}':return terminal
 return oldread(key)
g['read']=read
with tempfile.TemporaryDirectory()as w:
 W=Path(w);Q=W/'s';Q.mkdir();B=W/'b';B.mkdir()
 for name in ('verify.py','front17.cpp','front18.cpp','extend18.cpp','profiles.py','rulings.tsv'):shutil.copyfile(S19/name,Q/name)
 p=S19/'station.cpp';t=p.read_text();a='if(r==14 && e!=28*D){ok=false;break;}';assert t.count(a)==1;(Q/'station.cpp').write_text(t.replace(a,'/* chosen labels need not span all native sets */'))
 main(B,Q)
assert used==set(base)
n=25;dist=8
assert n-17==dist and (8*math.comb(n,2)-7*22*n//2)//7==67 and (7*n+1)//2==88
minm=[85-(18*n+45*k)//dist for k in range(1,5)]
assert minm==[24,18,12,7]and all(a>b for a,b in zip(minm,[22,8,4,4]))
mass=n*22-5*99;fac=4*n-5*18;upper=(22*n+16*math.comb(n,2)-10*22*n+25*99-mass)//14
assert (mass,fac,fac//4,upper)==(55,10,2,162)
rows=0
for five in range(100):
 for six in range(100-five):
  seven=99-five-six
  if six+2*seven!=mass:continue
  assert seven<=27 and five==44+seven and 7*10>3*10+seven
  assert five*(10-seven//7)>upper;rows+=1
assert rows==28
print('PASS any selected 18 span at least 15, any selected 25 span at least 16;',rows,'weight populations contradict singleton budget',upper)

