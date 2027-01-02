"""Recheck genuine-cost endpoint using pinned original 221 prices. Run with --local first to use the local sibling aliases."""
from pathlib import Path
from hashlib import sha256
import sys
here=Path(__file__).resolve().parent;root=here.parent
if sys.argv[1:2]==['--local']:
 del sys.argv[1];old=root/'ready-339-saturated-mark-windows';small=root/'ready-339-two-mark-triangles'
else:
 old=root/'2027-01-02-native339-saturated-mark-windows';small=root/'2027-01-02-native339-two-mark-triangles'
def t(p,h):
 b=p.read_bytes();assert sha256(b).hexdigest()==h,p;return b.decode()
def sub(s,p,r):
 assert s.count(p)==1,p
 return s.replace(p,r)
s=t(old/'replay.py','a0c1197908775c333af0b8c8bec4e5f1691496e89189a5082ba741411f07cf0b')
cut=t(old/'cut.inc','f82c58b6de325e7db5d1bf47e5901e274c2fea4f41f6647a51740b89b7e137c7')
c2=t(small/'cut2.inc','eccc5d81049ca5595fc05d3251e74b239dd0e05fb3a338b594311226494f1521')
c2=sub(c2,'LL xb=min(smax,(g*(Q*Q/4)+Q*((Q-1)*(Q-1)/4))/2);','LL xb=0; if(g*(Q*Q/4)+Q*((Q-1)*(Q-1)/4)<2)continue;')
cut=sub(cut,'local_survives=true;',c2+'\n local_survives=true;')
# Only certify the x>=1 subcase, with the weakest uniform guaranteed four actual new losses.
cut=sub(cut,'LL v=g-t+ug, m=v+uq, l=k-t+ug;', '''LL v=g-t+ug, m=v+uq, l=k-t+ug;
 if(rem<ug+uq+4 || smax<1)continue;
 const LL b=max(0LL,I+g+k+2*Q-d+ug+uq+3);
 if(b>ec(m)+ec(l))continue;''')
s=sub(s,"(here/'cut.inc').read_text()",repr(cut))
s=sub(s,'old=[712,710,707,704,702,699,697,694,692]','old=[713,711,708,705,702,700,697,696,693]')
s=sub(s,'assert ans==[713,711,708,705,702,700,697,695,693]','assert ans==[714,712,709,707,704,702,700,698,695]')
exec(compile(s,str(old/'replay.py'),'exec'),{'__file__':str(old/'replay.py'),'__name__':'__main__'})

