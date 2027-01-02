"""Run the previous original-221 proof with the extra exact small graph charges."""
import hashlib,sys
from pathlib import Path
here=Path(__file__).resolve().parent; root=here.parent
old=root/'2027-01-02-native339-saturated-mark-windows'
def read(n,sha):
 b=(old/n).read_bytes();assert hashlib.sha256(b).hexdigest()==sha;return b.decode()
s=read('replay.py','a0c1197908775c333af0b8c8bec4e5f1691496e89189a5082ba741411f07cf0b')
cut=read('cut.inc','f82c58b6de325e7db5d1bf47e5901e274c2fea4f41f6647a51740b89b7e137c7')
assert cut.count('local_survives=true;')==1;cut=cut.replace('local_survives=true;', (here/'cut2.inc').read_text()+'\n local_survives=true;')
def rep(a,b,c):assert a.count(b)==1;return a.replace(b,c)
s=rep(s,"(here/'cut.inc').read_text()",repr(cut))
s=rep(s,'[712,710,707,704,702,699,697,694,692]','[713,711,708,705,702,700,697,695,693]')
s=rep(s,'assert ans==[713,711,708,705,702,700,697,695,693]','assert ans==[713,711,708,705,702,700,697,696,693]')
exec(compile(s, str(old/'replay.py'),'exec'),{'__file__':str(old/'replay.py'),'__name__':'__main__'})
