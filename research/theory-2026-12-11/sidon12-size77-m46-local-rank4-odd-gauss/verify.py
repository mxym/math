#!/usr/bin/env python3
"""Exact Farkas proof for restricted local polar ranks in maximum-46 S77."""
N=2048
sg=lambda a,b:1-2*((a&b).bit_count()&1)
def model2(aType,ell,phase):
 e=max(2,ell.bit_length());hb=1<<e;S=2*hb;n=N//S
 def qA(x):
  y=x&3
  return ((y&1)*((y>>1)&1))^(aType*(int(bool(y&1))^int(bool(y&2))))^(int(bool(x&hb))*(phase^((x&ell).bit_count()&1)))
 def transfer(f,y):return sum(((y&f[1<<i]).bit_count()&1)<<i for i in range(e+1))
 GF=[];GP=[]
 from itertools import permutations
 for pp in permutations((1,2,3)):
  g=(0,)+pp
  L=tuple((x&~3)^g[x&3] for x in range(S))
  if any(qA(y)!=qA(x) for x,y in enumerate(L)):continue
  inv=[0]*S
  for z,y in enumerate(L):inv[y]=z
  D=tuple(transfer(inv,x) for x in range(S))
  GF.append(L);GP.append(D)
 assert GF
 def parts(H):
  seen=set();p={}
  for j in range(S):
   if j in seen:continue
   x=sorted({g[j] for g in H});assert j in x and not set(x)&seen
   p[j]=x;seen.update(x)
  return p
 O=parts(GF);P=parts(GP);G=list(O);X=list(P);D=len(X)
 FT={k:[sum(sg(k,j) for j in P[l]) for l in X] for k in G}
 XT={k:[sum(sg(k,j) for j in O[l]) for l in G] for k in X}
 V=[]
 for k in G:
  q0=qA(k);h=int(bool(k&hb))
  if not h:
   U=[-10,-2,6] if not q0 else [-6,2,10]
   if (k&3)==0:U=U+[14]
   for a in U:
    for b in range(-13,14,4):
     if b+abs(a)<=13 and b-abs(a)>=-15:V.append((k,a,b))
  else:
   U=[-12,-4,4,12] if not q0 else [-8,0,8]
   for a in U:
    for b in range(-11,14,4):
     if b+abs(a)<=13 and b-abs(a)>=-15:V.append((k,a,b))
 L=len(V);J=L+8*D;zero=[0]*J
 def moment(k,pa,pb,kind):
  return [((XT[k][G.index(z)] if kind=='x' else int(z==k))*a**pa*b**pb) for z,a,b in V]+[0]*(J-L)
 def target(k,t):return L+t*D+X.index(k)
 M=[];rhs=[]
 def ub(a,b):M.append(a);rhs.append(b)
 def eq(a,b):ub(a,b);ub([-x for x in a],-b)
 for k in G:
  x=k;eq(moment(k,0,0,'f'),n-(x==0))
  for e,n0 in ((0,46),(1,31)):
   for power in range(1,5):
    v=moment(k,power if e==0 else 0,power if e==1 else 0,'f')
    for j,b in zip(X,FT[k]):
     if power==1:v[target(j,e)]=-n*b
     if power==2:v[target(j,e+2)]=-2*n*b
     if power==3:v[target(j,e)]=-(3*n0-2)*n*b;v[target(j,e+4)]=-6*n*b
     if power==4:v[target(j,e+2)]=-(12*n0-16)*n*b;v[target(j,e+6)]=-24*n*b
    cons=n0 if power==2 else 3*n0*n0-2*n0 if power==4 else 0
    eq(v,n*cons-(n0**power if x==0 else 0))
 for k in X:
  x=k
  v=moment(k,2,2,'x')
  ub(v,N*1426-46**2*31**2);ub([-a for a in v],46**2*31**2-N*(804 if x else 1426))
  for e,d0 in ((0,31),(1,46)):
   v=moment(k,1 if e==0 else 2,2 if e==0 else 1,'x')
   p0=46*31**2 if not e else 46**2*31
   ub(v,N*d0-p0)
   v=[-a for a in v];v[target(k,e)]=N*d0;ub(v,p0)
   v=v[:];v[target(k,e)]=N*(d0-2);v[target(k,e+4)]=-2*N;ub(v,p0-2*N)
   v=zero[:];v[target(k,e)]=(46 if not e else 31)//3;v[target(k,e+4)]=1;ub(v,(46 if not e else 31)//3)
   v=zero[:];v[target(k,e+2)]=2*((46 if not e else 31)-2);v[target(k,e+6)]=6;ub(v,1035 if not e else 465)
  v=zero[:];v[target(k,2)]=v[target(k,3)]=1;ub(v,0 if x==0 else 1)
  if x==0:
   for i in (6,7):
    v=zero[:];v[target(k,i)]=1;ub(v,0)
 for k in X:
  for e in (0,1):
   v=zero[:];v[target(k,e)]=1;ub(v,1)
 return len(GF),len(G),len(X),M,rhs


def model4(aType,ell,phase):
 e=max(4,ell.bit_length());hb=1<<e;S=2*hb;n=N//S
 def Q(y):return ((y&1)*((y>>1)&1))^(((y>>2)&1)*((y>>3)&1))^(aType*(((y>>2)&1)^((y>>3)&1)))
 def qA(x):
  y=x&15
  return Q(y)^(int(bool(x&hb))*(phase^((x&ell).bit_count()&1)))
 def transfer(f,y):return sum(((y&f[1<<i]).bit_count()&1)<<i for i in range(e+1))
 GF=[];GP=[]
 from itertools import product
 for a in product(range(1,16),repeat=4):
  g=[0]*16
  for x in range(1,16):
   b=x&-x;g[x]=g[x^b]^a[b.bit_length()-1]
  if len(set(g))!=16 or any(Q(x)!=Q(g[x]) for x in range(16)):continue
  L=tuple((x&~15)^g[x&15] for x in range(S))
  if any(qA(y)!=qA(x) for x,y in enumerate(L)):continue
  inv=[0]*S
  for z,y in enumerate(L):inv[y]=z
  D=tuple(transfer(inv,x) for x in range(S))
  GF.append(L);GP.append(D)
 assert GF
 def parts(H):
  seen=set();p={}
  for j in range(S):
   if j in seen:continue
   x=sorted({g[j] for g in H});assert j in x and not set(x)&seen
   p[j]=x;seen.update(x)
  return p
 O=parts(GF);P=parts(GP);G=list(O);X=list(P);D=len(X)
 FT={k:[sum(sg(k,j) for j in P[l]) for l in X] for k in G}
 XT={k:[sum(sg(k,j) for j in O[l]) for l in G] for k in X}
 V=[]
 for k in G:
  q0=qA(k);h=int(bool(k&hb))
  if not h:
   U=[-10,-2,6] if not q0 else [-6,2,10]
   if (k&15)==0:U=U+[14]
   for a in U:
    for b in range(-13,14,4):
     if b+abs(a)<=13 and b-abs(a)>=-15:V.append((k,a,b))
  else:
   U=[-12,-4,4,12] if not q0 else [-8,0,8]
   for a in U:
    for b in range(-11,14,4):
     if b+abs(a)<=13 and b-abs(a)>=-15:V.append((k,a,b))
 L=len(V);J=L+8*D;zero=[0]*J
 def moment(k,pa,pb,kind):
  return [((XT[k][G.index(z)] if kind=='x' else int(z==k))*a**pa*b**pb) for z,a,b in V]+[0]*(J-L)
 def target(k,t):return L+t*D+X.index(k)
 M=[];rhs=[]
 def ub(a,b):M.append(a);rhs.append(b)
 def eq(a,b):ub(a,b);ub([-x for x in a],-b)
 for k in G:
  x=k;eq(moment(k,0,0,'f'),n-(x==0))
  for e,n0 in ((0,46),(1,31)):
   for power in range(1,5):
    v=moment(k,power if e==0 else 0,power if e==1 else 0,'f')
    for j,b in zip(X,FT[k]):
     if power==1:v[target(j,e)]=-n*b
     if power==2:v[target(j,e+2)]=-2*n*b
     if power==3:v[target(j,e)]=-(3*n0-2)*n*b;v[target(j,e+4)]=-6*n*b
     if power==4:v[target(j,e+2)]=-(12*n0-16)*n*b;v[target(j,e+6)]=-24*n*b
    cons=n0 if power==2 else 3*n0*n0-2*n0 if power==4 else 0
    eq(v,n*cons-(n0**power if x==0 else 0))
 for k in X:
  x=k
  v=moment(k,2,2,'x')
  ub(v,N*1426-46**2*31**2);ub([-a for a in v],46**2*31**2-N*(804 if x else 1426))
  for e,d0 in ((0,31),(1,46)):
   v=moment(k,1 if e==0 else 2,2 if e==0 else 1,'x')
   p0=46*31**2 if not e else 46**2*31
   ub(v,N*d0-p0)
   v=[-a for a in v];v[target(k,e)]=N*d0;ub(v,p0)
   v=v[:];v[target(k,e)]=N*(d0-2);v[target(k,e+4)]=-2*N;ub(v,p0-2*N)
   v=zero[:];v[target(k,e)]=(46 if not e else 31)//3;v[target(k,e+4)]=1;ub(v,(46 if not e else 31)//3)
   v=zero[:];v[target(k,e+2)]=2*((46 if not e else 31)-2);v[target(k,e+6)]=6;ub(v,1035 if not e else 465)
  v=zero[:];v[target(k,2)]=v[target(k,3)]=1;ub(v,0 if x==0 else 1)
  if x==0:
   for i in (6,7):
    v=zero[:];v[target(k,i)]=1;ub(v,0)
 for k in X:
  for e in (0,1):
   v=zero[:];v[target(k,e)]=1;ub(v,1)
 return len(GF),len(G),len(X),M,rhs


CERT=[[2,[0,0,0],[491520,[[1,8400],[3,3040],[4,680],[6,40],[9,5],[18,2400],[20,2240],[22,400],[25,80],[27,10],[36,1200],[39,1120],[40,200],[42,40],[45,5],[55,11520],[58,800],[63,5],[73,23040],[76,1600],[81,10],[94,320],[99,5],[135,983040],[141,245760],[180,262144],[187,491520],[192,245760]]]],[2,[0,0,1],[5898240,[[1,8400],[3,3040],[4,680],[6,40],[9,5],[18,2400],[20,2240],[22,400],[25,80],[27,10],[36,1200],[39,1120],[40,200],[42,40],[45,5],[58,320],[63,5],[76,640],[81,10],[91,11520],[94,800],[99,5],[141,245760],[148,491520],[174,983040],[180,262144],[192,245760]]]],[2,[0,4,0],[2211840,[[1,8400],[3,3040],[4,680],[6,40],[9,5],[18,2400],[20,2240],[22,400],[25,80],[27,10],[36,1200],[39,1120],[40,200],[42,40],[45,5],[55,8400],[57,3040],[58,680],[60,40],[63,5],[72,2400],[74,2240],[76,400],[79,80],[81,10],[90,1200],[93,1120],[94,200],[96,40],[99,5],[109,11520],[112,800],[117,5],[127,23040],[130,1600],[135,10],[148,320],[153,5],[166,320],[171,5],[184,640],[189,10],[199,11520],[202,800],[207,5],[243,491520],[249,262144],[256,245760],[269,245760],[282,491520],[321,491520],[327,262144],[334,245760],[373,245760]]]],[2,[0,4,1],[2211840,[[1,8400],[3,3040],[4,680],[6,40],[9,5],[18,2400],[20,2240],[22,400],[25,80],[27,10],[36,1200],[39,1120],[40,200],[42,40],[45,5],[55,8400],[57,3040],[58,680],[60,40],[63,5],[72,2400],[74,2240],[76,400],[79,80],[81,10],[90,1200],[93,1120],[94,200],[96,40],[99,5],[112,320],[117,5],[130,640],[135,10],[145,11520],[148,800],[153,5],[163,11520],[166,800],[171,5],[181,23040],[184,1600],[189,10],[202,320],[207,5],[243,491520],[249,262144],[256,245760],[295,245760],[321,491520],[327,262144],[334,245760],[347,245760],[360,491520]]]],[2,[1,0,0],[5898240,[[1,8400],[3,3040],[4,680],[6,40],[9,5],[18,3600],[21,3360],[22,600],[24,120],[27,15],[37,11520],[40,800],[45,5],[58,960],[63,15],[77,245760],[99,1474560],[105,262144],[126,245760]]]],[2,[1,0,1],[491520,[[1,8400],[3,3040],[4,680],[6,40],[9,5],[18,3600],[21,3360],[22,600],[24,120],[27,15],[40,320],[45,5],[55,34560],[58,2400],[63,15],[77,245760],[105,262144],[125,1474560],[126,245760]]]],[2,[1,4,0],[2211840,[[1,8400],[3,3040],[4,680],[6,40],[9,5],[18,3600],[21,3360],[22,600],[24,120],[27,15],[37,8400],[39,3040],[40,680],[42,40],[45,5],[54,3600],[57,3360],[58,600],[60,120],[63,15],[73,11520],[76,800],[81,5],[94,960],[99,15],[112,320],[117,5],[127,34560],[130,2400],[135,15],[149,245760],[171,737280],[197,737280],[203,262144],[223,737280],[236,245760],[250,245760]]]],[2,[1,4,1],[2211840,[[1,8400],[3,3040],[4,680],[6,40],[9,5],[18,3600],[21,3360],[22,600],[24,120],[27,15],[37,8400],[39,3040],[40,680],[42,40],[45,5],[54,3600],[57,3360],[58,600],[60,120],[63,15],[76,320],[81,5],[91,34560],[94,2400],[99,15],[109,11520],[112,800],[117,5],[130,960],[135,15],[149,245760],[171,737280],[184,245760],[203,262144],[223,737280],[249,737280],[250,245760]]]],[4,[0,0,1],[491520,[[1,3024],[3,960],[4,280],[9,1],[19,6480],[21,1728],[22,792],[27,9],[37,4320],[38,1152],[40,528],[45,6],[58,64],[63,1],[76,576],[81,9],[91,13824],[94,960],[99,6],[148,294912],[174,442368]]]],[4,[1,0,0],[491520,[[1,3024],[3,960],[4,280],[9,1],[19,3600],[21,960],[22,440],[27,5],[37,7200],[38,1920],[40,880],[45,10],[55,2304],[58,160],[63,1],[73,11520],[76,800],[81,5],[94,640],[99,10],[148,491520],[174,245760]]]]]
if __name__=="__main__":
    for rank,k,(gap,cert) in CERT:
        validate={2:model2,4:model4}[rank]
        ord0,a,b,rows,rhs=validate(*k)
        assert all(0<=i<len(rhs) and type(c)==int and c>0 for i,c in cert)
        assert len({i for i,c in cert})==len(cert)
        out=[0]*len(rows[0]); val=0
        for i,c in cert:
            out=[a+c*b for a,b in zip(out,rows[i])]
            val+=c*rhs[i]
        assert min(out)>=0 and val==-gap and gap>0
        print(rank,k,"group",ord0,"frequency and physical orbits",a,b,
              "rows",len(rhs),"variables",len(out),"used",len(cert),"exact gap",gap)
    assert len(CERT)==10
    print("eight local rank-2 cases and two local rank-4 negative-coset cases certified exactly")
