#!/usr/bin/env python3
"""N=123 exact Delta cap proof component. Four deletion-quota triples, no external solver."""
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

def search(L,edge_weights,D,caps):
 P=[sum(1<<(36*b+x) for b,x in enumerate(e)) for e in L]
 debt=[D]*108
 for ix,w in edge_weights:
  for b,x in enumerate(L[ix]): debt[36*b+x]-=w
 assert min(debt)>=0
 slack=sum(caps)*D-sum(w for ix,w in edge_weights)
 Q=[((1<<36)-1)<<(36*b) for b in range(3)]
 PP=[(P[ix],w) for ix,w in edge_weights]
 visited=0
 def rec(T,F):
  nonlocal visited
  visited+=1
  while True:
   if T&F:return False
   before=T,F
   for A,q in zip(Q,caps):
    c=(T&A).bit_count()
    if c>q:return False
    if c==q:F|=A&~T
   S=slack-sum(debt[i] for i in bits(T))
   for e,w in PP:
    if (c:=(e&T).bit_count()):
     S-=w*(c-1)
   if S<0:return False
   for j,v in enumerate(debt):
    if v>S and not((1<<j)&T):F|=1<<j
   for e,w in PP:
    if (e&T) and w>S:F|=e&~T
   u=0
   for e in P:
    if e&T:continue
    A=e&~F
    if not A:return False
    if A&(A-1)==0:T|=A
    elif not u or A.bit_count()<u.bit_count():u=A
   if before==(T,F):break
  if not u:return True
  for j in bits(u):
   if rec(T|(1<<j),F):return True
   F|=1<<j
  return False
 res=rec(0,0);assert not res
 return visited
for (q,sg),C in [((0,1),[(10,10,8)]),((40,2), [(12,8,8),(11,9,8),(10,10,8),(10,9,9)])]:
 L=[(a,b,I[z]) for a,x in enumerate(A) for b,y in enumerate(A) if (z:=scale(sg,add(add(x,y),V[q],-1))) in I]
 if q==0:w,E=D0[q,sg];D=1024
 else:
  n="013200000200011201221300100010000310300010200011100030000000031030001000000000310000000004002000001140022000003100000004000200020001001201000040040000301101020001300200200"
  assert len(n)==len(L)
  E=[(i,int(c)) for i,c in enumerate(n) if c!='0'];D=4
 for caps in C:print(q,sg,caps,search(L,E,D,caps),flush=True)

# For any T that hits every edge, weights m_e and quotas c_i imply
# sum m_e <= sum_{v in T} w_v <= sum_i c_i lambda_i + sum_v (w_v-lambda_i)_+.
# Inputs here are integers, so a positive difference is a Farkas certificate.
import base64,zlib,struct,hashlib
BLOB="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"
b=zlib.decompress(base64.b64decode(BLOB,validate=True))
assert hashlib.sha256(b).hexdigest()== "028bfec5b19770d4a5482d90557e8c24325d2efc3ed30715d3cd4e6ceb33f3fe"
capslist=[(12,8,8),(11,9,8),(10,10,8),(10,9,9)]
want={(q,sg,j) for q,w in reps for sg in (1,2) for j in range(4)}
assert len(want)==72
skip={(0,1,2),(40,2,0),(40,2,1),(40,2,2),(40,2,3)}
seen=set();n=0;minmargin=10**9
while n<len(b):
 q,sg,j,a,c,d,rees=struct.unpack_from('<HBB4H',b,n);n+=12
 key=(q,sg,j)
 assert key in want-skip and key not in seen
 seen.add(key);g=(a,c,d);caps=capslist[j]
 L=[(x,y,I[z]) for x,u in enumerate(A) for y,v in enumerate(A) if (z:=scale(sg,add(add(u,v),V[q],-1))) in I]
 dg=[0]*108;wt=0;edges=set()
 for t in range(rees):
  i,w=struct.unpack_from('<2H',b,n);n+=4
  assert 0<=i<len(L) and i not in edges and w>0
  edges.add(i);wt+=w
  for p,x in enumerate(L[i]):dg[36*p+x]+=w
 margin=wt-sum(g[i]*caps[i] for i in range(3))-sum(max(0,d-g[i//36]) for i,d in enumerate(dg))
 assert margin>0
 minmargin=min(minmargin,margin)
assert n==len(b) and seen==want-skip
print('N123 Delta four physical quota triples: exact Farkas',len(seen),'minimum integer gap',minmargin,'plus exact branch',len(skip),flush=True)
