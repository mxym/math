from pathlib import Path
import lzma,json,base64,gzip,hashlib
def unpack(b):
 assert b.startswith(b'C99E3R38\x01');p=9
 def u():
  nonlocal p
  x=0;s=0
  while True:
   t=b[p];p+=1;x+=(t&127)<<s
   if t<128:return x
   s+=7;assert s<=77
 def v():
  t=u();return -(t//2)-1 if t&1 else t//2
 rows=[]
 for _ in range(u()):
  code=b[p];p+=1;m='sfha'[code>>1];flip=code&1;h=b[p:p+32].hex();p+=32
  if m!='s':a=[v()for _ in range(u())]
  else:
   hd=[u()for _ in range(3)];ps=[]
   for _ in range(u()):
    k=u();c=v();mask=int.from_bytes(b[p:p+84],'little');p+=84;assert mask>>666==0;ws=[]
    while mask:w=mask&-mask;ws.append([w.bit_length()-1,v()]);mask^=w
    ps.append([k,c,ws])
   a={'h':hd,'p':ps}
  rows.append([m,flip,h,a])
 assert p==len(b);return rows

