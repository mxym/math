"""Replay only the proved weak cut d>=I+g+k+2Q; the ten-field bank implies a stronger inequality."""
from pathlib import Path
from hashlib import sha256
import sys
here=Path(__file__).resolve().parent
if sys.argv[1:2]==['--local']:
 del sys.argv[1];old=here.parent/'ready-339-saturated-mark-windows'
else:old=here.parent/'2027-01-02-native339-saturated-mark-windows'
def text(p,h):
 b=p.read_bytes();assert sha256(b).hexdigest()==h,p;return b.decode()
def sub(s,a,b):
 assert s.count(a)==1,a;return s.replace(a,b)
z=text(old/'replay.py','a0c1197908775c333af0b8c8bec4e5f1691496e89189a5082ba741411f07cf0b')
tag=" a=rep(a,'any=true;flags++;',(here/'cut.inc').read_text()"
z=sub(z,tag," a=rep(a,'if(Q>-p(3,f,n,U,D,I))continue;', 'if(d<I+2*Q || Q>-p(3,f,n,U,D,I))continue;')\n a=rep(a,'LL c=2*a+k;', 'if(d<I+g+k+2*Q)break; LL c=2*a+k;')\n"+tag)
z=sub(z,'old=[712,710,707,704,702,699,697,694,692]','old=[713,711,708,705,702,700,697,695,693]')
z=sub(z,'assert ans==[713,711,708,705,702,700,697,695,693]','assert ans==[721,718,716,714,711,709,706,703,701]')
exec(compile(z,str(old/'replay.py'),'exec'),{'__file__':str(old/'replay.py'),'__name__':'__main__'})

