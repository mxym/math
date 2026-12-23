"""Exact column coverage for three true129s with the same five signed positive stars.
Zhang, Yongxian. Standard-library only, no optimizer or input other than this file."""
from itertools import product

def coarse(c0,ext=0):
 sizes=[5,16,c0,33-3*c0,3+3*c0,7-c0,16,16,12,12]
 output=[]
 for k in range(2,10):
  if not sizes[k]:continue
  h=(k in [6,8])-(k in [7,9])
  up=[0,1,2,3,3,0,2,3][k-2];um=[0,1,2,3,0,3,3,2][k-2];du=up+um
  for col in ([0,1,-1] if k==2 else [0] if k>=8 else [0,-1]):
   z=[int(col==1),int(col==-1)]+[int(i==k) for i in range(2,10)]
   for d in range(0,1 if col==1 or k>=8 else 6):
    n=d+2+4*col+h
    if n<0:continue
    for cp,cm in ([(t,t) for t in range(8)] if k<8 else [(4,0)] if k==8 else [(0,4)]):
     y=14-up-um-cp-cm; w=48+12*(k>=8)-du-5*du-3*(cp+cm)
     for t3 in range(min(y,sizes[5]-z[5])+1):
      for t2 in range(min(y-t3,sizes[4]-z[4])+1):
       t1=(w-6*t3-4*t2)//2
       if 2*t1!=w-6*t3-4*t2 or t1<0 or t1>sizes[3]-z[3]:continue
       t0=y-t3-t2-t1
       if t0<d or t0>sizes[2]-z[2] or k>=8 and t0:continue
       v=[d,n,t0,t1,t2,t3,cp,cm,up,um]
       if d+n>14-du:continue
       output.append((z,v,[z[1]*(z[6]-z[7])]))

 return sizes,[8],output

def fine(n,w,zmark=True,mrk=None):
 u=sum(n);r=4-u+w
 # 0 D, 1..3 L_i, 4..6 M_i, 7 Z, 8..9 charged+/-, 10..15 C+-,16 N
 sz=[5,6,6,6,6,6,6,2,16,16]+[4]*6
 ns=[0,*n,*[e-w for e in n],w,8+r,r]+[0]*6
 output=[]
 if mrk is None:mrk=[7] if zmark else []
 for k in range(16):
  s=k-10;sign=1 if k in [8,10,12,14] else -1 if k in [9,11,13,15] else 0
  am=[int(k==0 or k==1+i) for i in range(3)];aq=[int(k==7 or k==4+i) for i in range(3)];ass=[int(s>=0 and s//2!=i) for i in range(3)]
  ri=[1-3*am[i]+3*aq[i]-3*ass[i] for i in range(3)]
  if s>=0:cs=[3 if j//2==s//2 and j!=s else 1 if j//2!=s//2 and (j-s)%2==0 else 0 for j in range(6)]
  elif sign:cs=[int((1 if j%2==0 else -1)==sign) for j in range(6)]
  else:cs=[int(k==7 or k==1+j//2 or k in range(4,7) and k!=4+j//2) for j in range(6)]
  for col in ([1] if k==0 else [0,-1] if ns[k] else [0]):
   z=[int(j==k) for j in range(16)]+[int(col==-1)]
   for a,t in product(range(1 if k==0 or s>=0 else 6),range(1 if k in [4,5,6,7] else 3)):
    nn=a+2+4*col+sign
    if nn<0:continue
    for cp,cm in ([(4,0)] if s>=0 and sign==1 else [(0,4)] if s>=0 else [(x,x) for x in range(8)]):
     wt=14+sum(ri)-4*a+2*t-cp-cm-sum(cs)
     if wt<0 or wt%2:continue
     for l1,l2 in product(range(min(6,wt//2)+1),repeat=2):
      ls=[l1,l2,wt//2-l1-l2]
      ms=[a+ll-t-R for ll,R in zip(ls,ri)]
      if any(aq[i] and ms[i] for i in range(3)):continue
      v=[a,*ls,*ms,t,cp,cm,*cs]
      if any(x<0 or x>sz[i]-z[i] for i,x in enumerate(v)):continue
      l=[max(0,x-(sz[i]-ns[i]-(k==i and col!=-1))) for i,x in enumerate(v)];h=[min(x,ns[i]-(k==i and col==-1)) for i,x in enumerate(v)]
      if sum(l)>nn or sum(h)<nn:continue
      # If pair n_i=2, its two B-neg marks touch no other B except D, and no N outside its Q (partner is a true448).
      # At a B-negative mark, every negative neighbor lies in Q_i (M_i or Z); each Q_i not in N sees at least one mark.
      for j in range(3):
       if n[j]==2:
        if k==j+1 and col==-1:
         if ls[j]:break
         for i in range(16):
          if i not in [4+j,7]:h[i]=0
        if col==-1 and k not in [4+j,7]:h[1+j]=0
        if (k==4+j or k==7) and col!=-1:l[1+j]=max(1,l[1+j])
        if k==j+1:h[1+j]=0
      else:
       if any(x>y for x,y in zip(l,h)) or sum(l)>nn or sum(h)<nn:continue
       for tp in product(*(range(l[i],h[i]+1) for i in mrk)):
        if sum(tp)+sum(l[i] for i in range(16) if i not in mrk)>nn or sum(tp)+sum(h[i] for i in range(16) if i not in mrk)<nn:continue
        output.append(([*z,*[int(k==i and col==-1) for i in mrk]],[*v,nn,*tp],[z[16]*z[i] for i in range(10)]))

 return [*sz,16,*[ns[i] for i in mrk]],ns[:10],output

P=[{0:486,1:-20000,3:-15701,6:-26662,9:17941,10:18401,21:5000,42:-5000,56:5000,58:-374,59:2103,62:1916,63:-3061,65:1812,67:-1626,73:319,74:1376,76:4953,77:-1916,78:1572,80:-1011,86:-319,87:6736,91:-134,96:-1135,98:-8278,99:-1942,100:848,101:1942,104:13264,107:344},{0:3,1:-1167,3:389,4:-260,5:-56,7:-292,8:208,9:123,10:491,21:500,23:167,25:-361,27:-139,28:-69,33:-319,34:-69,35:181,40:111,42:-250,43:28,56:500,59:-233,60:-24,65:-208,67:69,73:9,78:19,79:23,80:19,90:-14},{0:6,2:4,3:-1,4:-53,8:-2689,9:-6,17:19,36:-85,39:-92,40:-94,41:-178,43:-148,44:-127,46:-4,50:27,52:-2,54:-4,56:-34,57:1,58:-262,59:185,62:-3,76:29,80:-1,82:1,83:-3,84:1,85:-3,87:-5,89:-55,110:-3,111:1,112:-4,116:-2,118:-1,119:46,120:1,141:-1,143:-6,144:1,145:-51,167:1,168:-2,172:2,174:2,188:-27,191:-6,194:-46,197:1,211:-27,215:-1,216:6,218:5,219:1,232:-27,235:-179,237:97,239:-47,241:-49,243:91,245:89,247:-50,249:-50,251:359,268:-27,273:-1,286:-11,288:5,300:-7,301:-16,304:-13,305:-28,320:-27,328:-31,329:29},{0:9,1:-2553,4:939,8:-2505,9:1444,17:-2445,18:2089,39:-272,45:-1393,46:808,47:69,48:-8,50:375,52:233,56:-520,58:-322,60:-713,61:468,71:623,78:766,80:-357,81:-687,84:11,86:51,88:9,89:-27,91:-141,92:-106,93:222,97:31,98:-8,113:-320,115:-34,118:-1,120:-340,121:61,122:-52,123:19,135:122,144:-442,145:11,146:26,147:-65,148:-72,149:-146,151:-75,152:-8,153:115,154:-27,157:-51,173:-128,174:19,176:-213,178:-83,179:134,181:-35,182:12,184:-19,198:-501,203:46,207:187,209:80,223:-479,230:52,232:102,246:-501,251:-475,253:78,254:-46,257:-215,259:-541,261:-359,263:-12,265:-195,270:-131,286:-521,288:-944,306:34,313:-427,314:2206,320:-378,328:-665,329:1148,331:377,333:-177,338:-1970,344:-401,348:903,349:-907,353:-200,356:118,360:-417,365:-215,368:1712,369:170},{8:-60,17:30,39:-30,40:-30,41:-30,43:-30,58:-30,59:-15,89:-30,90:-15,171:15,234:30,235:-30,243:45,245:45,247:45,249:45,251:30},{0:328,1:-14331,2:-365,3:23992,4:-12893,8:-17025,14:-10814,18:47890,40:8247,41:2073,45:3208,46:-1247,48:-2835,52:2611,53:-1439,54:2377,55:-180,56:-1751,57:-1801,58:-2191,59:1845,61:3019,78:2340,80:3732,81:-2693,83:3006,85:-2040,87:-107,88:67,89:-1724,91:2634,93:-1532,113:3899,116:-1530,117:-270,119:31,120:-5028,121:-1247,122:-1404,124:-772,125:1471,128:-3057,144:5452,145:-103,147:349,148:-247,149:1905,152:478,153:-3905,157:2871,171:109,173:6695,174:-1362,176:1654,184:-5,198:-112,202:1389,203:2422,207:-1432,209:1482,219:236,223:-250,229:434,230:-226,232:-2990,233:-270,234:8519,246:1292,252:-364,253:1440,255:3330,257:-2652,259:1920,261:4456,263:-5388,265:-4166,267:2927,270:-1909,272:53,288:5957,305:4757,306:185,314:11291,319:-43,320:1909,329:-4157,331:570,333:1170,338:-6509,344:2116,348:2085,349:15795,351:-3203,353:1377,360:4633,365:3895,368:1708},{0:15625,1:-110625,2:-12500,3:-5625,8:-120000,9:156250,14:-2208750,17:50000,18:240000,41:30000,42:30000,45:-30000,48:-4375,49:-8125,52:-25625,54:4375,55:5000,56:3125,58:13750,60:20000,61:1875,63:-3125,78:10000,80:10000,83:-3125,91:-11875,92:-1875,93:3125,116:-31875,120:6250,121:3125,122:26875,124:35000,128:3125,147:28125,149:-6875,152:5000,153:-5625,155:15625,157:12500,173:30000,176:-3125,178:23750,179:1875,202:-3125,203:-11875,206:-3125,207:3125,229:6875,230:-7500,232:-4375,246:10000,249:-10000,251:-15625,253:-15625,255:13125,257:13125,259:1250,261:1250,263:6250,265:6250,267:10000,313:13125,314:-218125,320:10000,328:125000,329:-88750,331:50000,333:10000,338:-442500,344:10000,348:178750,349:2135625,351:50000,353:10000,355:-156250,356:-846250,368:10000},{1:-10,11:20,14:20,38:-30,39:-10,40:-30,48:-10,52:5,53:-5,54:10,58:-5,59:5,60:5,94:5,153:-10,181:-5,192:10,234:10,255:20,257:10,259:-5,261:5,263:-5,265:-5}]
def rows(z,v,t):
 yield 1
 yield from z;yield from v;yield from t
 for i in range(len(z)):
  for j in range(i,len(z)):
   if i!=j:yield z[i]*v[j]-z[j]*v[i]
   yield v[i]*v[j]+z[i]*v[j]-12*z[i]*z[j]
def rhs(sz,et):
 yield 99
 yield from sz;yield from (14*x for x in sz);yield from et
 for i in range(len(sz)):
  for j in range(i,len(sz)):
   if i!=j:yield 0
   yield 2*sz[i]*sz[j]
def verify(pack,price,want):
 sz,e,columns=pack
 dot=lambda it:sum(price.get(i,0)*x for i,x in enumerate(it))
 L=dot(rhs(sz,e));M=min(dot(rows(*args)) for args in columns)
 assert L<0 and M>=0 and (len(columns),L)==want,(len(columns),L,M)
 print('columns',len(columns),'min-column',M,'target',L)
def main():
 sources=[coarse(c) for c in [6,7]]
 for n,w in [([1,1,1],0),([1,1,1],1),([2,1,1],0),([2,1,1],1),([2,2,1],1),([2,2,2],2)]:
  sources.append(fine(n,w,mrk=[7] if w else []))
 for s,p,v in zip(sources,P,W):verify(s,p,v)
 print('PASS: three true129 fields sharing five literal signed stars are impossible in the stated face')

W=((515,-8074),(214,-343),(1532,-360),(1492,-147),(1493,-60),(1675,-324),(1754,-10000),(1082,-30))
if __name__=='__main__':main()
