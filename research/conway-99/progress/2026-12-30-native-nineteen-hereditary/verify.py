from pathlib import Path
from fractions import Fraction as F
from math import comb
import tempfile,runpy,shutil,sys,hashlib
P=Path(__file__).resolve().parent
S=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else P.parent/'2026-12-30-native-nineteen-span-fifteen'
old='if(r==14 && e!=28*D){ok=false;break;}'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(S/'verify.py')=='7aa483427aca822deb7eec0357ebfae937d1ac1f6200b14be13bb8a28f0a6ced'
assert sha(S/'station.cpp')=='cf3590b47f63f2b5e6adc34f4978c006254d658fd44db143a3ed52c7dad58453'
with tempfile.TemporaryDirectory()as tmp:
 T=Path(tmp);Q=T/'sources';Q.mkdir();R=T/'build';R.mkdir()
 for f in ('extend18.cpp','extend19.cpp','front17.cpp','front18.cpp','prices.json','profiles.py','rulings.tsv'):shutil.copyfile(S/f,Q/f)
 text=(S/'station.cpp').read_text();assert text.count(old)==1;(Q/'station.cpp').write_text(text.replace(old,'/* Proper native subspaces allowed: never require this site in the chosen span. */'))
 m=runpy.run_path(str(S/'verify.py'))['main'];m.__globals__['P']=Q;m(R)

n=26;t=n-18;assert t==8
p_hi=(8*comb(n,2)-(t-1)*22*n//2)//7
assert p_hi==85 and n*7//2==91 and p_hi<91
mins=[85-(18*n+45*k)//t for k in range(1,5)]
assert mins==[21,16,10,4] and n-1>7*(22-mins[0])
assert 468+4*45==8*(85-4)
n2=comb(4,2)*(8-4);n1=4*22-2*n2-4*4;n0=99-4-n2-n1
assert (n0,n1,n2)==(47,24,24) and n0-2>4*(26//4)
S0=22*n-5*99;U0=22*n+16*comb(n,2)-10*22*n+25*99
assert (S0,U0,(U0-S0)//14)==(77,2527,175)
assert all(5+k-2*i<t for k in (5,6,7,8)for i in range(2+(k>=7),6))
assert S0//2==38 and 10*7>3*10+38
parts=0
for a in range(100):
 for b in range(100-a):
  for c in range(100-a-b):
   d=99-a-b-c
   if b+2*c+3*d!=S0:continue
   parts+=1
   assert a==22+c+2*d and c+d<=38
   # Every five-mark is unique, so p_u >= ceil(10-(c+d)/7).
   need=10-(c+d)//7
   assert a*need>175
assert parts;print('PASS hereditary 19 -> 15 and 26 -> 16; all',parts,'physical population profiles contradict the singleton inventory.')
