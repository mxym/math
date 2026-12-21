import itertools as I,base64,zlib,json
def comp(m,S):
 if m<0:return
 if len(S)==1:
  if m<=S[0]:yield(m,)
 else:
  for j in range(min(m,S[0])+1):
   for p in comp(m-j,S[1:]):yield(j,)+p
def cl1(t,c,ret=False):
 # P,h,z,Mh,Mz,Bh[0,Y], Bz[00,Y,U,YU], A[00,X,T,XT], D[0,L]
 S=[2,1,1,2,2,6,4,2+c,4-c,4-c,c,2+t,8-t,10-t,t,46,5]
 G=len(S);profiles=[]
 for g,s in enumerate(S):
  if not s:continue
  if g==0:
   for a in comp(10,S[11:15]):
    if a[1]+a[3]==4 and a[2]+a[3]==5:profiles.append((g,(0,1,1,1,1)+(0,)*6+a+(0,)*2))
   continue
  if g==1:profiles.append((g,(2,0,0,2,0,6,4)+(0,)*10));continue
  if g==2:profiles.append((g,(2,0,0,0,2,0,0)+tuple(S[7:11])+(0,)*6));continue
  if g==3:profiles.append((g,(1,1,0,0,0,0,0,1,0,0,0,1,0,0,0,10,0)));continue
  if g==4:profiles.append((g,(1,0,1,0,0,1,0,0,0,0,0,0,0,1,0,10,0)));continue
  A=11<=g<15;Bh=5<=g<=6;Bz=7<=g<=10;D=g>=15
  X=g in (12,14);Y=g in (6,8,10);neg1=g in (9,10,13,14,16)
  # difference = clean-positive-minus-new encoding: new negative but clean zero=−shore; clean negative but new zero=+shore.
  for kh,kz in I.product(range(3),repeat=2):
   k=kh+kz
   if (A and(kh>1 or kz>1 or (kh and (X or neg1))or (kz and (X or not neg1)))) or (Bz and (kz or(kh and (Y or neg1)))) or (Bh and(kh or(kz and Y))) or (D and neg1 and k):continue
   aa=(3 if A else 4 if D else 2)-k
   b1=1 if Bh else (1 if A else 2)-kh;b2=1 if Bz else (1 if A else 2)-kz
   dd=(6 if D else 8)+k
   if min(aa,b1,b2,dd)<0:continue
   for a in comp(aa,[x-int(g==11+j)for j,x in enumerate(S[11:15])]):
    nx=a[1]+a[3]
    for h in comp(b1,[x-int(g==5+j)for j,x in enumerate(S[5:7])]):
     for z in comp(b2,[x-int(g==7+j)for j,x in enumerate(S[7:11])]):
      ny=h[1]+z[1]+z[3]
      if D:
       if nx!=ny:continue
      elif (nx,ny)!=((0,2)if X or (Bh or Bz) and not Y else(2,0)):continue
      l=(5 if A else 3 if Bh else 4)-4*neg1-k-a[2]-a[3]-z[2]-z[3]
      if not 0<=l<=min(5-int(g==16),dd):continue
      p=(int(A),int(Bh),int(Bz),kh,kz)+h+z+a+(dd-l,l)
      if g in (14,9,16) and sum(p[j]for j in [1,9,14,16]):continue
      if g in (6,8,11) and sum(p[j]for j in [6,8,11]):continue
      profiles.append((g,p))
 return S,profiles
def o11(a,d,ret=False):
 # P,h,z,Mh,Mz, A[4]5:9, Bh[2]9:11 (field2), Bz[2]11:13(field1), D13:17
 S=[2,1,1,2,2]+[8-a,2+a,2+a,8-a]+[6,4]*2+[46-d,d,d,5-d]
 G=len(S);profiles=[]
 for g,s in enumerate(S):
  if not s:continue
  if g==0:
   for v in comp(10,S[5:9]):
    if v[1]+v[3]==v[2]+v[3]==5:profiles.append((g,(0,1,1,1,1)+v+(0,)*8))
   continue
  if g==1:profiles.append((g,(2,0,0,2,0)+(0,)*4+(6,4,0,0)+(0,)*4));continue
  if g==2:profiles.append((g,(2,0,0,0,2)+(0,)*4+(0,0,6,4)+(0,)*4));continue
  if g==3:profiles.append((g,(1,1,0,0,0)+(0,0,1,0)+(0,0,1,0)+(10,0,0,0)));continue
  if g==4:profiles.append((g,(1,0,1,0,0)+(0,1,0,0)+(1,0,0,0)+(10,0,0,0)));continue
  A=5<=g<9;Bh=9<=g<=10;Bz=11<=g<=12;D=g>=13
  ubit=(g-5)%4 if A or D else 2 if g==10 else 1 if g==12 else 0
  for kh,kz in I.product(range(3),repeat=2):
   k=kh+kz
   if (A and (kh>1 or kz>1 or (kh and ubit!=2)or (kz and ubit!=1))) or (Bz and (kz or (kh and ubit))) or (Bh and (kh or (kz and ubit))) or (D and ubit and k):continue
   aa=(3 if A else 4 if D else 2)-k
   b1=1 if Bh else (1 if A else 2)-kh
   b2=1 if Bz else (1 if A else 2)-kz
   dd=(6 if D else 8)+k
   if min(aa,b1,b2,dd)<0:continue
   for v in comp(aa,[x-int(g==5+j) for j,x in enumerate(S[5:9])]):
    for w1 in comp(b1,[x-int(g==9+j) for j,x in enumerate(S[9:11])]):
     for w2 in comp(b2,[x-int(g==11+j) for j,x in enumerate(S[11:13])]):
      ll=[(5 if A else 4)-int(Bh if q==1 else Bz)-4*int(bool(ubit&q))-k-v[q]-v[3]-(w2[1] if q==1 else w1[1]) for q in (1,2)]
      if min(ll)<0:continue
      for z in range(min(*ll,S[16]-int(g==16))+1):
       l=(dd-sum(ll)+z,ll[0]-z,ll[1]-z,z)
       if min(l)<0 or any(x>v-int(g==13+i)for i,(x,v)in enumerate(zip(l,S[13:17]))):continue
       profiles.append((g,(int(A),int(Bh),int(Bz),kh,kz)+v+w1+w2+l))
 return S,profiles
def a12(a,ol,ret=False):
 # 0P,1h,2z,3Mh,4Mz,5Bh, A6:10, Bz10:12,D12:16
 S=[2,1,1,2,2,10]+[10-a,2+a,a,8-a]+[6,4]+[36+ol,5-ol,10-ol,ol]
 G=len(S);profiles=[]
 for g,s in enumerate(S):
  if not s:continue
  if g==0:
   for ar in comp(10,S[6:10]):
    if ar[1]+ar[3]==5 and ar[2]+ar[3]==4:profiles.append((g,(0,1,1,1,1,0)+ar+(0,)*6))
   continue
  if g==1:profiles.append((g,(2,0,0,2,0,10)+(0,)*10));continue
  if g==2:profiles.append((g,(2,0,0,0,2,0)+(0,)*4+(6,4)+(0,)*4));continue
  if g==3:profiles.append((g,(1,1,0,0,0,0)+(1,0,0,0)+(1,0)+(10,0,0,0)));continue
  if g==4:profiles.append((g,(1,0,1,0,0,1)+(0,1,0,0)+(0,)*2+(10,0,0,0)));continue
  A=6<=g<10;B=10<=g<12;D=g>=12;bh=g==5
  ubit=(g-6)%4 if A else g-12 if D else int(g==11)
  for kh,kz in I.product(range(3),repeat=2):
   k=kh+kz
   if (A and (kh>1 or kz>1 or (kh and ubit)or (kz and ubit!=1))) or (B and (kz or kh and ubit)) or (bh and kh)or (D and ubit and k):continue
   aa=(3 if A else 4 if D else 2)-k
   b1=1 if bh else (1 if A else 2)-kh;b2=1 if B else (1 if A else 2)-kz
   dd=(6 if D else 8)+k
   if min(aa,b1,b2,dd)<0:continue
   for ar in comp(aa,[x-int(g==6+j) for j,x in enumerate(S[6:10])]):
    for w in comp(b2,[x-int(g==10+j) for j,x in enumerate(S[10:12])]):
     ll=[(5 if A else 3 if bh or (q==2 and B) else 4)-4*int(bool(ubit&q))-k-ar[q]-ar[3]-(w[1] if q==1 else 0) for q in (1,2)]
     if min(ll)<0:continue
     for z in range(min(*ll,S[15]-int(g==15))+1):
      lm=(dd-sum(ll)+z,ll[0]-z,ll[1]-z,z)
      if min(lm)<0 or any(x>v-int(g==12+i)for i,(x,v)in enumerate(zip(lm,S[12:16]))):continue
      profiles.append((g,(int(A),int(bh),int(B),kh,kz,b1)+ar+w+lm))
 return S,profiles
data=json.loads(zlib.decompress(base64.b64decode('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')))
remain={'cl1':[(3,2),(4,1),(4,2)],'o11':[(1,3),(1,4),(2,3),(2,4),(2,5),(3,4),(3,5),(4,4),(4,5),(5,5),(6,5),(7,5)],'a12':[(3,1),(3,2),(3,3),(4,0),(4,1),(4,2),(4,3),(5,0),(5,1),(6,0),(6,1),(7,0)]}
def check(name,func,rng):
 d=data[name];assert {tuple(map(int,tag.split(','))) for tag in d}==set(rng)-set(remain[name]);cnt=0
 for tag,pairs in d.items():
  par=tuple(map(int,tag.split(',')));S,C=func(*par);n=len(S)
  rows=[(('n',i),S[i])for i in range(n)]+[(('e',i,j),0)for i,j in I.combinations(range(n),2)]+[(('s',i,j),2*S[i]*S[j]+12*S[i]*(i==j))for i,j in I.combinations_with_replacement(range(n),2)]
  q={rows[i][0]:v for i,v in pairs};target=sum(rows[i][1]*v for i,v in pairs);assert target>0
  for g,p in C:
   z=q.get(('n',g),0)
   for i,v in enumerate(p):
    if i!=g:z+=(1 if g<i else -1)*v*q.get(('e',min(g,i),max(g,i)),0)
    if g<=i:z+=v*q.get(('s',g,i),0)
   for i,vi in enumerate(p):
    for j in range(i,n):z+=vi*p[j]*q.get(('s',i,j),0)
   assert z<=0,(name,par,g,p,z)
  cnt+=len(C)
 print('PASS',name,len(d),'integer separators;',cnt,'original columns;',len(remain[name]),'residual margins')
check('cl1',cl1,[(t,c)for t,c in I.product(range(9),range(5))if 10+t-c>=11])
check('o11',o11,[(a,d)for a,d in I.product(range(9),range(6))if 7+a+d>=11])
check('a12',a12,[(a,k)for a,k in I.product(range(9),range(6))if 11+a-k>=11])
