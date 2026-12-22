#!/usr/bin/env python3
"""Exact replay for four physical six-double 569 root-path subcases."""
from itertools import product,combinations,combinations_with_replacement
from math import comb
import base64, gzip, hashlib, json
from collections import Counter
def run(hp,flags,n0,hash0,cert):
 ell=sum(flags);sat=hp+ell==4; Pedge=int(sat);xp=hp+ell+2;yp=13-xp
 assert hp+ell in (3,4)
 pS=[4+hp-sum(hp+flags[j]for j in range(3)if j!=i)for i in range(3)]
 N=16;D=[0,1,2];R=[3,4,5];t=6;p=7;S=[8,9,10];T0=11;T1=12;X=13;Y=14;Z=15
 P=(X,Y)
 sizes=[4]*3+[1]*5+[6]*3+[6-hp,hp,xp,yp,45]
 cols=[]
 def adds(root,L,tag=(),pc=None):
  if pc is None:
   assert sum(L.values())==14,(root,L,tag)
   assert all(0<=L.get(i,0)<=sizes[i]-int(root==i)for i in range(N)),(root,L)
   cols.append((root,[L.get(i,0)for i in range(N)],tag));return
  for i in range(min(pc,xp-(root==X))+1):
   if pc-i>yp-(root==Y):continue
   Q=L.copy();Q[X]=i;Q[Y]=pc-i
   adds(root,Q,tag)
 rd=lambda i,j:int(abs(i-j)==1)
 for i in range(3):
  for q,b in product((0,1),range(1+flags[i])):
   if sat and q and b:continue
   dP=2+q+b
   adds(D[i],Counter({R[i]:q,p:b,S[i]:4-q,Z:10-b-dP}),pc=dP)
  nr=1 if i!=1 else 2
  adds(R[i],Counter({D[i]:2,**{R[j]:rd(i,j)for j in range(3)if j!=i},
      **{S[j]:2-rd(i,j)for j in range(3)if j!=i},Z:4-nr}),pc=4+nr)
  for k in (2,3):
   other=[j for j in range(3)if j!=i];ds=4-k
   for qs in product((0,1),repeat=2):
    nr=sum(qs)
    if nr>1:continue
    for b in range(1+int(pS[i]>0 and (not sat or nr==0))):
     dP=k+nr+b-2
     adds(S[i],Counter({D[i]:k,**{R[j]:u for j,u in zip(other,qs)},p:b,
       **{S[j]:ds-u for j,u in zip(other,qs)},Z:8-nr-2*b}),('S',i,k),pc=dP)
 if sat:adds(t,Counter({X:2,Y:4,Z:8}))
 else:adds(t,Counter({Z:8}),pc=6)
 adds(p,Counter({**{S[i]:pS[i]for i in range(3)},**{D[i]:flags[i]for i in range(3)},T1:hp,X:xp,Z:14-hp-ell-sum(pS)-xp}),('Z',hp,()))
 adds(T0,Counter({Z:12}),pc=2)
 adds(T1,Counter({p:1,Z:10}),pc=3)
 for h in range(4):
  if h==0 and not n0:continue
  opts=(2,)if h==0 else ((1,)if n0 else(1,2))if h==1 else(0,1)if h==2 else(0,)
  for dd in product(opts,repeat=3):
   if h==1 and sum(k==2 for k in dd)>1:continue
   aa=[h+k for k in dd];ns=[4+h-sum(aa[j]for j in range(3)if j!=i)for i in range(3)]
   for rr in product(*(range(min(1,k)+1)for k in ns)):
    nr=sum(rr)
    for root in (X,Y,Z):
     pp=int(root==X)
     if root==Z and nr>1:continue
     if root!=Z and nr not in(1,2):continue
     if sat and root==X and nr!=1:continue
     for tt in (0,1):
      if tt>h or tt and nr!=(0 if root==Z else 1):continue
      if sat and root==Y and not tt and nr!=2:continue
      dP=h+tt+sum(dd)+nr+pp-(2 if root==Z else 6)
      if dP<0 or (root!=Z and dP>Pedge):continue
      dZ=14-h-sum(dd)-pp-sum(ns)-dP
      if dZ<0:continue
      for hx in range(max(0,h-tt-(6-hp)),min(hp,h-tt)+1):
       bbs=(0,)if root==Y else(1,)if root==X else (0,1)
       for b in bbs:
        if root==Z and b:
         if sat and (tt or nr):continue
        # A zero adjacent to p counts p as one old negative.
        nv=dP+b-pp if root==Z else dP
        qZ=dZ-b+pp if root==Z else dZ
        if nv<0 or qZ<0:continue
        # Correct the row signs: v-zero with p0 neighbor needs one further v-positive (and one fewer v-zero).
        L=Counter({**{D[i]:dd[i]for i in range(3)},**{R[i]:rr[i]for i in range(3)},t:tt,p:b,
              **{S[i]:ns[i]-rr[i]for i in range(3)},T0:h-tt-hx,T1:hx,Z:qZ-(b-pp if root==Z else 0)})
        adds(root,L,('Z',h,tuple(i for i in range(3)if h==1 and dd[i]==2)),pc=nv)
 rhs={('N',i):sizes[i]for i in range(N)}
 rhs.update({('Smark',i,k):4 if k==2 else 2 for i in range(3)for k in (2,3)})
 rhs.update({('h',i):o for i,o in enumerate((0,23,33,3)if not n0 else(1,20,36,2))})
 rhs.update({('Ddouble',i):1-n0 for i in range(3)});rhs['Pedge']=2*Pedge
 for a,b in combinations(range(N),2):rhs['bal',a,b]=0
 for a,b in combinations_with_replacement(range(N),2):rhs['pair',a,b]=4*sizes[a]*sizes[b]if a!=b else sizes[a]*(sizes[a]-1)*2
 ids={k:i for i,k in enumerate(rhs)}

 def ikeys(root,a):
  f=[i for i in R+[t,p] if a[i]]
  yield from (('tri',x)for x in combinations(f,3))
  if root in P and sum(a[i]for i in P)==1:
   yield from (('end',x)for x in combinations(f,2))
 tc={}
 for root,a,tag in cols:
  for k in ikeys(root,a):tc.setdefault(k,len(tc))
 blob=gzip.decompress(base64.b64decode(cert))
 assert hashlib.sha256(blob).hexdigest()==hash0
 ch,fl,no,nc,nt,price,minimum,dual=json.loads(blob)
 assert (ch,tuple(fl),no,nc,nt)==(hp,flags,n0,len(cols),len(tc))
 assert len(dual)==len(rhs)+len(tc)and all(isinstance(q,int)for q in dual)
 d=dict(zip(rhs,dual[:len(rhs)]));u=dict(zip(tc,dual[len(rhs):]))
 assert min(u.values(),default=0)>=0
 assert sum(d[k]*v for k,v in rhs.items())+sum(u.values())==price<0
 mn=None
 pairs=list(combinations_with_replacement(range(N),2))
 for root,a,tag in cols:
  z=d['N',root]
  if tag and tag[0]=='S':z+=d['Smark',tag[1],tag[2]]
  if tag and tag[0]=='Z':
   z+=d['h',tag[1]]+sum(d['Ddouble',i]for i in tag[2])
  if root in P:z+=d['Pedge']*sum(a[i]for i in P)
  for j,q in enumerate(a):
   if j<root:z-=d['bal',j,root]*q
   if j>root:z+=d['bal',root,j]*q
  for m,n in pairs:
   z+=d['pair',m,n]*(2*a[m]*a[n]+(2*a[n]if root==m else 0)if m!=n else a[m]*(a[m]-1)+(a[m]if root==m else 0))
  z+=sum(u[k]for k in ikeys(root,a))
  assert z>=0
  mn=z if mn is None else min(mn,z)
 assert mn==minimum==0
 print(hp,flags,n0,'PASS',nc,price,mn)
 return nc
records=[[[2,[1,0,0],1],"8e5316b3b8ebb8d284445382790b7260e57eec841837d7f19fc6ea890ac755dc","H4sIAAAAAAACA7VWWa7iQAy8kJG8L2dB3P8aUw3zSMQyA3oQPjpyvFbZbo5KRyEmPpGQiDElHVrYXCCk42HwRJMwHtfr+SO/PW/1np3/s7/KzwJmevW8Mzg09+gDhbdefmf9oVDfijQ+3Pb9wNdzRBYx2uHznnMVrS4qKw55oNAqXrb02Mzp05heEn+n1Be8/oX/y6x+NunnXzziPM8WZvYGAcWs9SlIX3jJcc7Z06A5k1TtKQ+CuKIueyGd29PDvZNUrPQekPZu1v22ujTwU/ed4aJrSYe3UwM3602tyiebMt38gRsMT2FwUlGqUpVmOUXkCtk+4kzWE4UA5pXI7FAGYFZmeImtgLTkCKilOhtp6JqN23hWBuDIUmRtdVwwqb0nwcSGXKca4pBB/TQcbHuqDMg7TZdIbsiJTigAGIFNQ8XAm5n6/KN7UCPK2/BAyQtNkKQIOVpIkOBXcysVgUvQm+FZWfc+gzFoueMAZcpun4ah+FrydsDdgLd3lGVWx71XVQQTtI9ybc6tgTp8u8U4ZUUrPEoHEjhILTQ33EJ9LVgQ10KxVmPTYCuALyzfCZg4HkZuniEIc0j3XKSzrvHNc39I2sD9VMBoqxqUx1CAhlrpm5b7mhP0GByVWyJRwIpVgH7ELQytKctew4Y+LYRN6dVrjqtAYz+Ml1i4I/K8G5FGAyTUwzv2Bk4GWsYDCGAenbpmtcoABDZgDMTeqBxGdr4zkOCFjYiSlWhMCBKXjBl8r0QjrbulGpoE6NDh6y/Sz+90+gMt7HDCNgkAAA=="],[[2,[1,1,0],0],"242554076d9fa389095da1da02271bfcf47be51a543fe61f446d3a823a7c376c","H4sIAAAAAAACA8VWW3IaQQy80GyV3o+zUL7/NdIiAcaA7XJMKvAxO7uzLam7JTjJOvHiRW+LVnYtpnVwUJIH4daJCR+NdTQ+Yet+/9X9j9bL+Y/wr/fPF0Trsj7ceHjw+Ep7i9WTE8fXIN+6eA3cX71kJCbxQ5D/R9CL8B/w2pkkXwZ7u7AOhaW6gvlVlrhP9uVJv54FL1Zf/7pHfoLGUpS9ODHT5N4X1+6paKclxW6GnTTGn2u1NHZN8bR4IwbyIY3e03UotmRXzBCymmOsnZh8kt2MkELqejulXIDvdr2MvXMQE1hrLFE9MzmrUgUx1Fp8S0K7TPgTHnCAcvJvIVRzADjqJtld4A7PG1ppCoOBOXRORmsfoyLJoitMY4N4TKGAyu+M/juoitrGLErM2mprpXOt7u2+97AL1JJt9rXyzl1DzvNa6rUQXXb5Wos346QVSjyijJ7NidIo6tkr9MgMdsYiAQ0P1nL3zy0cUBDxRXOY3XRRpoIPLMcVRj5mgaO6BEtE79mkgoR5OwXtdpiS1PCQeAGubRbkhAqAh3AGBaEITWYFV+4ZClyrgHaTErhSK8e89+KBDEy2peDubHXYbv81rogCDZrjB4UeMLihoFFZwRAPMpP5EMw96nSKY0HC6LtGQcMGCpXpHGiUPqvTjNMwx9nDE8YZ/6CypQSR+dFEoA3NvLclp49iaJgc6sxRn5gL4+9NWNfEFdaYZqCap1nz8PjT/ujUqBFDPHUoSxFUYCIyLSgYClSL3n0v0fF9e/sF7t2L5VYJAAA="],[[2,[1,0,1],0],"ba997b71a26398580cb65bed56ad1b0242cc6282edc2468dc0a33dfb85f0f9a6","H4sIAAAAAAACA8VWSXLjMAz8EF2FfXmLy///xjRlx9JYjpM4qhkd2CREQlgaoM4yzjxo8AVDdg2mceImy0qD6MyER22cGk/E+Gr9iJ/uF3Uh271PiI1X8TIhGo942k12ArfofLXhc13vTZjc1MbPjrzt3n+eqGrwzwzN1Mrb+A9NfSO2RyTsIKsPU5worD7evOoQiaNc+pX3v6k3NWrVodbaszuJohnegahTnjE6wi3HyY20YtlP5TvtJeWODKCrtg4val43ncw7+Ynnpk21dyqY0dlWuVM0+cY4CSu48mVIrStwzh0tN1aMRmFjyVniQyp0vgyjrJFe1blXKREcQAC6ONZNXTxcGPuHWGU8izmZ5j436sSMj7DTS75mmdf1tvLeaK12RPkDvaXkGwRA/kl5Wy9ob7mYIQvNtbx2xwxtsLZWhknP8FUlqDDmHaf1zAvxFIHCAHNqZpFSP4BjUmSzGUEnnrehu9PGGwmWGW+jINGJAgHEMnvsDViUdWujRyTVX65aIOJmnL0lShcU31F86obhGg7+FTn44RCCbNAl4EmGxDyhjorgFZkLurdhCM/SEc5LriL5um9PdocPL8oWvcdjg2yWSzmzIE5YlNms6qo74OMaM1oF7YELCRzn24jfEtLl/LUP3FCoaNb3w5IF+ZWB8CA9+FtaDaPH1eXyB3cg0oVrCQAA"],[[1,[1,1,1],0],"0d4da0f7a042918c344a285aba48d13149def7da00a6d03ab104d84b6c53f2e1","H4sIAAAAAAACA71WCW7iMBS9kC39fTkL4v7XmGcmSRmgLbRoYinPif++JSceJx5Y50EjUgfTmFwRnEV4dWLCxTFucTausju8Pf+Of3/OMPYHZJcN0djxrS/mCyS/Yn6C6XcWVLXnf1P8VkdfEibtXTKEJPs19V9KRfGFvk/esSkl9R5vl/vW9P5w4+wsa2BEpz9hgHdTgVBw6TMMIpkuL0j+SVSEynpYsAT6R1y6DrglNk1P+zSyYZhYMpqpEJZqIswvt0iJEVruAxOvyT/sFk/pHaZS6HVg2lIzPlXnJW0yTFoZXMpmVpijAXXTgsLuTRWV5N4BY8MW1fctKuHBK9V+YaMkcLkTIUzcYfXAPDDBmw3gnHPYlzkycXwBZmV71FD4Dp1Zam6jOrNqwOzSHlqcqiOTEq5vMOFKKT8zv5o0O4abWudxXFDZirBbrgTeMndiezV0XJRz9Xiqqxx0uczIIY6owFIiV1QO84pcQjG82AAGR+UDOxFXx3trp0vUny3mKVWi9+eZsarvIEtUJIaSabCNxiQV2gFJDUONwytJFDPsj+UzS8sqTfZcOdpQCjK2+4y8/lwLquLS7GjO1VhiTRAHyu4dpgPWrwC6IpZfynSxX7qlhuMwtjur18ccBT1TPBy49k8FbA03j8ZDifXqjr/tfrR9UXbfPYvbykMbGcyhq7UrwDqf/wAs8yhARAkAAA=="]]
assert {(h,tuple(f),n)for (h,f,n),s,c in records}=={(2,(1,0,0),1),(2,(1,1,0),0),(2,(1,0,1),0),(1,(1,1,1),0)}
assert sum(run(h,tuple(f),n,s,c)for (h,f,n),s,c in records)==3399
