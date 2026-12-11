#!/usr/bin/env python3
"""Integer certificate for the PG(6,3) bound 134. Python 3.10+, stdlib.
External geometric theorems are enumerated in the accompanying proof.
Do not run with -O: successful replay checks exact assertions.
"""
from itertools import product, combinations, combinations_with_replacement
from math import comb
from collections import Counter
from functools import lru_cache

n = 135
V = list(product(range(3), repeat=5))
S6 = list(product(range(3), repeat=6))
def scale(a, u): return tuple(a*x % 3 for x in u)
def add(u, v, a=1): return tuple((x+a*y) % 3 for x,y in zip(u,v))
def dot(u, v): return sum(x*y for x,y in zip(u,v)) % 3
def norm(u): return scale(next(x for x in u if x), u)
def projective(s): return [a for a in s if any(a) and next(x for x in a if x)==1]
def cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(
        norm(add(a,b,s)) in Z for a,b in combinations(X,2) for s in (1,2))
def affine_cap(X):
    Z=set(X)
    return len(Z)==len(X) and not any(scale(2,add(a,b)) in Z for a,b in combinations(X,2))
def rank3(rows):
    A=[list(v) for v in rows]; k=0
    for j in range(len(A[0])):
        r=next((l for l in range(k,len(A)) if A[l][j]),None)
        if r is None: continue
        A[r],A[k]=A[k],A[r]
        A[k]=scale(A[k][j],A[k])
        for l in range(k+1,len(A)):
            if A[l][j]: A[l]=add(A[l],A[k],-A[l][j])
        k+=1
    return k
def quadratic_rows(X):
    return [tuple(a[i]*a[j]%3 for i in range(5) for j in range(i,5)) for a in X]
T=set("123 124 245 345 135 146 156 236 256 346".split())
def supp(a):return ''.join(str(i+1) for i,x in enumerate(a) if x)
P6=projective(S6)
Hill=[a for a in P6 if supp(a) in T or all(a) and a.count(1)%2==0]
assert len(Hill)==56 and cap(Hill) and all(dot(a,a)==0 for a in Hill)


# Normalize a quadric with the literal q restriction; V coordinates omit p's first nonzero index.
def model(p):
 j=next(i for i,a in enumerate(p) if a)
 strip=lambda a:a[:j]+a[j+1:]
 ins=lambda y,t:y[:j]+((t-dot(p[:j]+p[j+1:],y))%3,)+y[j:]
 X=sorted({norm(strip(a)) for a in Hill if not dot(p,a)})
 A=sorted({strip(scale(dot(p,a),a)) for a in Hill if dot(p,a)})
 U=sorted(u for u in V if not dot(ins(u,1),ins(u,1)))
 assert len(X)==20 and len(A)==36 and set(A)<=set(U)
 return X,A,U
def bits(s):
 while s:
  b=s&-s;s^=b
  yield b.bit_length()-1



from itertools import permutations
p=(0,0,0,0,0,1);X,A,U=model(p); I={a:i for i,a in enumerate(A)};IV={v:i for i,v in enumerate(V)}
M=set()
for perm in permutations(range(5)):
 for s in product((1,2),repeat=5):
  f=lambda v:tuple(v[j]*t%3 for j,t in zip(perm,s))
  if {f(a) for a in A}==set(A) and {norm(f(x)) for x in X}==set(X):
   M.add(tuple(IV[f(v)] for v in V))
assert len(M)==160
seen=set(); reps=[]
for j in range(243):
 if j in seen:continue
 U={f[j] for f in M};assert not seen&U and j in U
 seen|=U;reps.append((j,len(U)))
assert len(seen)==243


old_data="0 1 xpl3jgv3s4txs0vbztm8iidurrepymg4kdnz5581120gj221qqf6syu7weernbhoodffqccpaa7h6n994\n0 2 fffqqquuussshhhzzz222kkkmmmvvv000444eee777tttbbbgggcccdddxxxiii111ooo666jjj888999\n1 1 mmtngpjq7vn0549lluysfopdsk38a6xvedjvkir7wqzzgwfauulaekt5xgdsccohx2pthqby985iy1e7i\n1 2 ecfsozze67fwmx84tibrgq7llq7js4yi2k0soytgbrv3nwvoxka3nvcmhr6m8891hxajqngc6zeh4ui2y\n4 1 0462654hk6817kc80aa29bngclwddrffphcsiy0jr7kiql7enezovippfqxlrbystntj8vqjxauyzhzom\n4 2 b04t5j9lzcffrro3iy870ks1eddpqp628ajrfbtuuv286xwwlz904bjt5nmm7pk4a2hggy3i1ksiy3z9l\n12 1 5lebclvqhmiqqf3du6xg17mc0ddw0wazuuk21efr9y6jm9pz4wpgo5enxfx9lr8thao4vnaipvg267z8s\n12 2 do00pcggjp5kifmt9fl2s805ku15lrwzw1qexblyc7biosd9e1qfmiryu7thury9sdm7p2kto8g6a2cw4\n13 1 0541oq2464pv5ru7hm8gc908bjec9ndblf1dgiyhvbinrjdsks0nz5ok9p7trc2s8pvyfwxhx2zywizfa\n13 2 pib8pgusto4knjcklmsc8yh0fz7zvo0dpxanjbr5fxb24v6h905qyv782tushr94wdc5w1ofmklined7y\n37 1 zbrj5hvtif9jun9431qqnggt78aehop2wdms3fkiamxibyyf6dcrk48jl240s7u968trenx25zxhs6avz\n37 2 2vd4zi55a69574b8779rkbmrdp6ex9geehlji3pjhlk6vljhmcnn1xoyzpi3rbmswuun4vd2wusyk0zoy\n40 1 0942b53kj4nk6qp8pv9rubyocczdv0egqfu1gfrhxaj4gk8dn6moebponr2xsthtwlusivh7x0tyd6zzc\n40 2 j8vybdegfuf2w9cilg2xk8dwvj84333uetqqoe6f2uky1avh909pzzgil1kyh7xsooxh7z5j\n121 1 gjjjknuhv5d3ktxrz6pgpxvbnos9xec71al08wc7i4yfto6fz5kvamsmyhroterluzw9de8714qd08f19\n121 2 dhrgod97io6q0d51bl2g1e8aq3u41fla3nczzv472cru2fqgyx0pfhwp8czntee5ib3n96m68wpi97x0y\n122 1 ww04k8b4xvv5k6acry55v38si13sfro3kmmet7i1bu00wea47d1dgcpqbgpor2l9ojftpan2hefncg6i7\n122 2 dznxgikjs51fia602he9atik95gsdcmmrwp94c0an1fse6qpzem3wwqv2bttv8vc0427dhkup6qghy1f5".splitlines()
DATA="0 1 28648 0:955,3:68,5:853,7:170,10:443,12:307,14:273,15:682,18:170,19:170,20:853,24:170,25:853,28:170,30:170,32:170,34:682,35:512,36:512,40:819,41:204,45:1024,53:1024,55:341,56:68,57:614,60:170,61:853,65:1024,70:512,72:512,75:853,78:170,84:341,85:170,87:853,92:512,106:204,107:648,109:170,113:853,114:170,120:1024,127:375,128:648,130:1024,135:170,139:853,140:68,143:955,146:170,156:170,159:853,167:375,168:68,170:580,175:341,177:682\n0 2 36864 0:1024,1:1024,2:1024,3:1024,4:1024,5:1024,6:1024,7:1024,8:1024,9:1024,10:1024,11:1024,12:1024,13:1024,14:1024,15:1024,16:1024,17:1024,18:1024,19:1024,20:1024,21:1024,22:1024,23:1024,24:1024,25:1024,26:1024,27:1024,28:1024,29:1024,30:1024,31:1024,32:1024,33:1024,34:1024,35:1024\n1 1 31704 0:1024,6:399,7:416,10:763,13:17,14:242,16:260,18:381,19:260,20:121,21:624,24:399,26:173,27:676,28:173,30:260,31:607,32:156,36:138,37:416,38:468,42:1024,47:833,50:190,54:538,56:485,57:520,58:17,60:485,63:833,66:190,72:381,74:642,78:242,79:781,82:173,83:624,85:225,87:781,89:242,93:295,96:208,97:520,99:242,100:138,101:642,107:642,108:381,111:1024,117:208,123:260,125:763,127:607,129:156,131:260,134:781,135:242,139:381,141:34,142:607,144:190,146:17,149:815,153:642,155:381,156:260,160:34,162:728,163:381,164:242,167:399,168:242,170:381,171:399,174:590,177:138,179:295\n1 2 30720 0:1024,3:1024,5:1024,7:1024,8:512,9:512,20:512,23:1024,33:1024,37:512,38:512,49:512,55:1024,61:1024,66:512,67:512,78:512,85:1024,87:1024,101:1024,111:1024,134:1024,147:1024,149:1024,159:512,160:512,171:512,174:1024,181:1024,188:1024,205:1024,215:1024,222:1024,229:1024,239:1024,246:1024\n4 1 28648 3:614,5:136,7:273,10:1024,16:204,18:819,24:1024,36:819,37:204,41:1024,47:204,50:682,51:136,53:409,55:614,61:1024,67:1024,74:614,75:409,79:1024,82:204,83:273,84:273,86:273,88:204,89:682,93:136,94:409,96:136,97:341,100:136,103:68,107:955,112:204,114:819,117:136,118:887,121:273,123:750,129:1024,133:819,135:204,141:1024,142:204,143:273,145:68,147:477,149:136,152:887,159:1024,165:1024,167:750,171:68,172:204,176:204,178:136,179:682\n4 2 30720 1:1024,4:1024,8:1024,10:1024,12:1024,16:1024,32:1024,35:1024,36:1024,43:1024,48:512,51:512,52:512,57:512,60:512,61:512,66:512,67:512,68:512,74:1024,80:1024,86:1024,88:1024,93:512,94:512,95:512,96:512,101:512,102:512,105:512,110:512,111:512,114:1024,120:1024,126:512,127:512,128:512,129:512,130:512,131:512,132:1024,141:1024\n12 1 36830 0:1024,38:950,39:73,42:731,43:292,45:438,47:73,48:512,51:73,52:658,53:219,55:73,59:512,62:512,64:292,68:219,70:512,73:365,76:658,78:219,81:438,83:365,86:512,88:219,90:292,92:731,96:292,101:365,103:658,107:73,109:365,110:512,111:73,114:219,116:292,117:512,120:73,122:731,124:219,129:804,131:219,134:438,135:219,136:73,137:146,138:146,142:438,143:585,147:365,150:658,154:365,156:658,159:512,160:512,167:73,169:146,170:804,172:512,175:219,177:292,179:512,180:219,181:219,182:73,185:292,186:146,189:585,192:73,194:658,195:292,198:950,204:73,206:292,209:365,210:365,213:512,214:292,215:219,221:658,222:365,225:512,229:512,232:292,233:292,235:438,237:73,238:365,241:585,245:512,246:146,247:219,248:146,254:1024,258:512,260:512\n12 2 32256 4:128,9:384,12:384,16:128,22:1024,34:1024,49:1024,51:384,53:640,59:1024,67:1024,69:384,73:640,76:256,79:768,82:1024,89:1024,94:640,96:384,99:128,100:640,102:256,107:1024,112:1024,119:896,120:128,126:1024,134:1024,137:256,141:384,143:640,151:1024,154:1024,159:128,160:128,162:128,163:640,166:1024,172:1024,181:1024,186:896,190:128,195:1024,202:1024,203:256,207:640,211:384,214:1024,222:1024\n13 2 32256 1:384,4:128,7:128,11:384,13:512,14:512,16:384,17:256,18:384,23:384,24:512,29:128,32:512,33:256,34:256,36:1024,40:512,43:512,44:384,45:256,47:384,52:384,57:640,59:1024,60:640,61:384,66:768,73:256,74:640,78:384,82:256,83:256,85:512,89:256,91:768,95:384,96:512,97:128,101:896,102:128,105:256,114:1024,118:1024,121:1024,124:384,126:640,134:384,136:640,141:640,142:384,151:512,153:512,160:1024,163:1024,164:1024,173:512,174:512,176:256,177:768,184:896,185:128,187:512,191:512,194:256\n37 1 30720 1:512,4:512,7:512,13:512,15:512,17:512,18:256,20:256,24:512,27:768,28:256,31:256,34:512,36:256,40:1024,43:256,44:256,45:512,51:256,53:768,54:512,55:512,61:768,65:256,67:512,69:512,72:512,76:512,78:256,79:768,85:1024,90:768,91:256,96:512,98:512,107:1024,110:512,113:512,115:1024,122:256,125:768,127:512,131:512,133:1024,137:256,139:512,141:256,144:256,145:256,146:512,150:1024,156:256,160:768,166:1024,172:1024,174:512,177:512\n37 2 29696 0:256,1:512,3:768,9:1024,11:512,14:512,17:512,18:512,28:1024,33:512,34:512,46:1024,50:512,53:512,59:512,60:256,63:256,66:256,67:256,68:1024,76:512,79:256,82:256,85:768,90:1024,94:512,97:512,104:1024,111:768,113:256,114:1024,117:512,119:512,122:1024,132:256,136:512,137:512,142:512,146:512,157:1024,167:1024,169:512,172:256,173:256,174:1024,177:512,180:256,181:256,191:1024,195:256,196:768\n40 1 29667 1:534,2:466,3:22,9:715,10:308,11:800,12:223,18:223,19:154,20:534,21:111,26:22,30:1001,31:163,34:489,36:371,38:1024,46:449,47:420,48:154,53:909,56:114,58:446,60:577,65:1024,70:577,71:446,76:577,78:446,80:151,81:389,82:148,83:334,85:534,86:334,88:154,93:57,94:966,97:557,98:466,106:603,107:420,110:909,111:114,117:869,118:154,123:757,125:266,126:57,127:534,128:409,129:22,131:489,134:534,136:326,140:603,142:94,146:1024,151:57,153:114,154:57,156:489,157:306,159:466,162:429,163:128,172:1024,179:1024\n121 1 32735 3:45,5:978,7:128,9:824,12:70,17:495,19:528,21:148,25:895,28:77,30:51,31:1024,41:38,42:753,43:231,44:528,45:495,52:875,55:148,59:528,61:45,62:450,66:528,68:77,69:418,71:495,72:51,74:122,75:495,77:528,84:122,87:901,88:875,89:148,95:895,99:128,118:399,133:624,137:450,146:540,148:483,156:1024,161:1024,167:1024,171:528,173:495,176:399,177:276,179:122,184:148,185:875,193:70,194:953,197:495,199:528,204:1024,207:148,218:270,221:528,222:148,225:354,229:669,233:747,239:276,241:483,244:83,245:457,247:128,248:540,251:148,252:70,253:45,254:528,258:347,260:148\n121 2 32224 3:204,6:512,7:307,13:1024,14:102,16:102,18:819,28:1024,33:204,35:307,36:512,38:204,40:819,44:102,49:307,50:102,51:512,52:307,54:307,55:409,60:204,61:102,63:716,66:204,68:307,70:512,74:716,78:307,80:307,84:716,91:102,92:102,94:512,96:204,97:102,99:512,101:512,104:512,105:204,106:307,112:102,113:614,115:307,119:512,123:512,140:819,141:204,143:716,144:307,146:307,149:307,150:512,151:204,152:204,157:512,158:512,162:614,163:204,164:204,166:512,169:204,171:204,173:102,177:614,179:409,181:204,184:819,193:512,195:512,199:614,202:409,204:716,205:102,206:204,207:512,208:102,211:204,212:204,215:512,216:512,219:409,221:409,224:204\n122 1 30426 0:487,4:536,7:511,10:290,11:222,14:92,15:175,16:118,18:636,21:161,22:247,24:614,26:491,27:469,29:63,32:69,36:862,37:92,40:197,41:826,45:42,47:487,48:42,50:451,51:145,53:512,55:366,57:614,60:409,67:536,68:487,70:776,73:247,77:123,78:81,79:657,80:161,85:161,87:862,89:161,90:749,91:113,94:61,96:535,97:366,100:59,102:387,103:326,104:188,106:614,107:274,109:536,111:487,113:511,114:512,117:21,118:419,119:95,120:488,123:116,126:190,127:717,129:878,131:145,135:614,139:409,142:536,143:451,146:36,148:409,149:205,150:409,153:580,154:33,156:409,159:443,160:68,161:512,164:491,165:145,167:387,173:1024\n122 2 30720 3:1024,11:1024,15:1024,20:512,21:1024,27:1024,39:1024,46:1024,49:512,52:1024,58:1024,62:512,64:1024,69:1024,78:1024,86:1024,102:1024,112:1024,119:1024,127:1024,134:512,137:512,142:512,147:512,148:512,155:512,156:512,159:512,164:1024,167:1024,172:512,179:512,182:512,186:512,191:512,197:512,201:512,204:512,209:512,212:512,214:512".strip().splitlines()

def weight(L,rows,den,target):
 s=[0]*108;r=0
 for e,w in rows:
  assert 0<=e<len(L) and w>0
  for b,x in enumerate(L[e]):s[b*36+x]+=w
  r+=w
 assert r>=target and max(s)<=den
 return s,r

def no_tight(L,rows,den):
 # Equality at total27 forces every selected point to have full capacity
 # and every positive-weight edge to be hit exactly once.
 p,r=weight(L,rows,den,27*den);assert r==27*den
 P=[sum(1<<(36*k+x) for k,x in enumerate(e)) for e in L]
 N=list({(1<<i)|(1<<j) for e,w in rows for i,j in combinations(bits(P[e]),2)})
 denied=sum(1<<i for i,x in enumerate(p) if x<den)
 def run(T,F):
  global nodes
  nodes+=1
  while True:
   st=T,F
   for k in range(3):
    Q=((1<<36)-1)<<(36*k);n=(T&Q).bit_count();m=(F&Q).bit_count()
    if n>11:return False
    if n==11:F|=Q&~T
   for W in P:
    if W&T:continue
    U=W&~F
    if not U:return False
    if U.bit_count()==1:T|=U
   for W in N:
    if W&F:continue
    U=W&~T
    if not U:return False
    if U.bit_count()==1:F|=U
   if st==(T,F):break
  pos=[W&~F for W in P if not W&T]
  neg=[W&~T for W in N if not W&F]
  if not pos and not neg:
   print("tight satisfying",tuple(bits(T)),flush=True);return True
  a=min(pos,key=int.bit_count) if pos else 0
  b=min(neg,key=int.bit_count) if neg else 0
  if not b or a and a.bit_count()<=b.bit_count():
   for i in bits(a):
    z=1<<i
    if run(T|z,F):return True
    F|=z
  else:
   for i in bits(b):
    z=1<<i
    if run(T,F|z):return True
    T|=z
  return False
 assert not run(0,denied)
 return len(P),len(N),denied.bit_count()
D0={}
for d in DATA:
 q,sg,w,T=d.split()
 D0[int(q),int(sg)]=int(w),[tuple(map(int,z.split(':'))) for z in T.split(',')]
assert len(D0)==len(DATA)
for q,w in reps:
 for sg in (1,2):
  L=[(a,b,I[z]) for a,x in enumerate(A) for b,y in enumerate(A) if (z:=scale(sg,add(add(x,y),V[q],-1))) in I]
  if (q,sg) in D0:
   w,E=D0[q,sg]
   assert len(set(i for i,j in E))==len(E)
   _,v=weight(L,E,1024,27*1024+1)
   assert v==w
  else:
   assert (q,sg) in [(13,1),(40,2)]
   if (q,sg)==(13,1):
    P=next(c for a,b,c in (x.split() for x in old_data) if (a,b)==('13','1'))
    B="0123456789abcdefghijklmnopqrstuvwxyz"
    E=[(L.index(tuple(B.index(c) for c in P[i:i+3])),1) for i in range(0,len(P),3)]
    den=1
   else:
    n="013200000200011201221300100010000310300010200011100030000000031030001000000000310000000004002000001140022000003100000004000200020001001201000040040000301101020001300200200"
    assert len(n)==len(L)
    E=[(i,int(c)) for i,c in enumerate(n) if c!='0'];den=4
   nodes=0
   print("N125 no exact 27-cover",q,sg,no_tight(L,E,den),nodes,flush=True)
assert len(D0)==16
print("N125 all actual signed triples require at least28 deletions when each deleted shore ≤11",len(reps),len(D0),flush=True)
