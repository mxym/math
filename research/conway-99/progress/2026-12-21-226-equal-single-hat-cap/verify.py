import itertools as I,base64,zlib,json
def comp(m,S):
 if m<0:return
 if len(S)==1:
  if m<=S[0]:yield(m,)
 else:
  for j in range(min(m,S[0])+1):
   for p in comp(m-j,S[1:]):yield(j,)+p
def charts(a,b,d,ret=False):
 # P,h,z,Mh,Mz,Bh,A[4],Bz[4],D[4]
 S=[2,1,1,2,2,10]+[10-a,a,a,10-a]+[6-b,b,b,4-b]+[46-d,d,d,5-d]
 G=len(S);profiles=[]
 for g,s in enumerate(S):
  if not s:continue
  if g==0:
   for v in comp(10,S[6:10]):
    if v[1]+v[3]==v[2]+v[3]==5:profiles.append((g,(0,1,1,1,1,0)+v+(0,)*8))
   continue
  if g==1:profiles.append((g,(2,0,0,2,0,10)+(0,)*12));continue
  if g==2:profiles.append((g,(2,0,0,0,2,0)+(0,)*4+tuple(S[10:14])+(0,)*4));continue
  if g==3:profiles.append((g,(1,1,0,0,0,0)+(1,0,0,0)+(1,0,0,0)+(10,0,0,0)));continue
  if g==4:profiles.append((g,(1,0,1,0,0,1)+(0,0,0,1)+(0,)*4+(10,0,0,0)));continue
  A=6<=g<10;B=10<=g<14;D=g>=14;bh=g==5
  ubit=0 if bh else (g-6)%4
  for kh,kz in I.product(range(3),repeat=2):
   k=kh+kz
   if (A and (kh>1 or kz>1 or (kh and ubit)or (kz and ubit!=3))) or (B and (kz or kh and ubit)) or (bh and kh)or (D and ubit and k):continue
   aa=(3 if A else 4 if D else 2)-k
   b1=1 if bh else (1 if A else 2)-kh
   b2=1 if B else (1 if A else 2)-kz
   dd=(6 if D else 8)+k
   if min(aa,b1,b2,dd)<0:continue
   for v in comp(aa,[x-int(g==6+j) for j,x in enumerate(S[6:10])]):
    for w in comp(b2,[x-int(g==10+j) for j,x in enumerate(S[10:14])]):
     ll=[(5 if A else 3 if bh else 4)-4*int(bool(ubit&q))-k-v[q]-v[3]-w[q]-w[3] for q in (1,2)]
     if min(ll)<0:continue
     for z in range(min(*ll,S[17]-int(g==17))+1):
      l=(dd-sum(ll)+z,ll[0]-z,ll[1]-z,z)
      if min(l)<0 or any(x>v-int(g==14+i)for i,(x,v)in enumerate(zip(l,S[14:18]))):continue
      profiles.append((g,(int(A),int(bh),int(B),kh,kz,b1)+v+w+l))
 return S,profiles
D=json.loads(zlib.decompress(base64.b64decode((__import__('pathlib').Path(__file__).with_name('duals-a.txt').read_text().strip()+__import__('pathlib').Path(__file__).with_name('duals-b.txt').read_text().strip()))))
surv={(5,3,5),(6,3,5),(6,4,5)}
assert {tuple(map(int,k.split(','))) for k in D}=={(a,b,d)for a,b,d in I.product(range(9),range(5),range(1,6))if a+b+d>=11}-surv
ncol=0;mins=[]
for tag,ss in D.items():
 a,b,d=map(int,tag.split(','));S,C=charts(a,b,d);n=len(S)
 rows=[(('n',i),S[i])for i in range(n)]+[(('e',i,j),0)for i,j in I.combinations(range(n),2)]+[(('s',i,j),2*S[i]*S[j]+12*S[i]*(i==j))for i,j in I.combinations_with_replacement(range(n),2)]
 q={rows[i][0]:v for i,v in ss};target=sum(rows[i][1]*v for i,v in ss)
 assert target>0
 for g,p in C:
  z=q.get(('n',g),0)
  for i,v in enumerate(p):
   if i!=g:z+=(1 if g<i else -1)*v*q.get(('e',min(g,i),max(g,i)),0)
   if g<=i:z+=v*q.get(('s',g,i),0)
  for i,vi in enumerate(p):
   for j in range(i,n):z+=vi*p[j]*q.get(('s',i,j),0)
  assert z<=0,(tag,g,z)
 ncol+=len(C);mins.append(target)
print('PASS',len(D),'infeasible margins;',ncol,'integer colored-star columns; minimum positive target',min(mins))

