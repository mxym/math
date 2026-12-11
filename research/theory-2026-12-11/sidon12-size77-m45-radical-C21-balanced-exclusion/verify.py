#!/usr/bin/env python3
"""Exact integer checker: q_S balanced and exterior rank6 with radical-trivial q_B."""
import json
assert __debug__
CERT=json.loads(r'''{"E":[["e+0",49491],["e-1",270],["e+2",600],["e-3",170],["e-5",1],["e+6",1336257],["e-7",7290],["e+8",16200],["e-9",4590],["e-11",27],["e+18",606636],["e-19",14040],["e+20",21600],["e-21",6120],["e-23",36],["e+384",30720],["e-385",34560],["e-386",30],["u253",60],["v496",1228800]],"H":[["e+0",1635048],["e-1",2977],["e-2",20832],["e+3",6592],["e-5",72],["e+6",63456120],["e-7",219555],["e+8",655200],["e-11",2520],["e+18",20418720],["e-19",474684],["e+20",801024],["e-21",90048],["e-23",2016],["e+384",2523136],["e-385",1509120],["e-386",1449],["u1",43581440],["u253",2682],["v528",45932544]]}''')
def verify(typ):
    S=64; N=2048//S
    sg=lambda a,b:1-2*((a&b).bit_count()%2)
    q=lambda z: (((z&1)*((z>>1)&1)) + ((z>>2&1)*(z>>3&1)) + ((z>>4&1)*(z>>5&1)) + (0 if typ=='H' else ((z>>4)&1)+((z>>5)&1)))%2
    K=[sum(sg(i,z)*(-1)**q(z) for z in range(S))//(S//8) for i in range(S)]
    assert K[0]==(1 if typ=='H' else -1) and set(K)=={-1,1}
    WA={0:(-11,-7,-3,1,5,9,13),4:(-7,-3,1,5,9),8:(-3,1,5),12:(1,)}
    C=[(z,b,w) for z in range(S) for b in ([0,8] if not q(z) else [4,12]) for w in WA[b]]
    L=len(C)
    AA=[];BB=[];UU=[];VV=[]
    def eq(v,b):
     AA.append(v);BB.append(b)
    def ubw(v,b):
     UU.append(v);VV.append(b)
    for z in range(S):
     freq=[int(t==z) for t,b,w in C]+[0]*(5*S)
     eq(freq,N-(z==0))
     v=[b*b if t==z else 0 for t,b,w in C]+[0]*(5*S)
     v[L+4*S:L+5*S]=[-2*N*sg(x,z) for x in range(S)]
     eq(v,N*32-1024*(z==0))
     for j in range(1,5):
      a=[w**j if t==z else 0 for t,b,w in C]+[0]*(5*S)
      if j==1:a[L:L+S]=[-N*sg(x,z) for x in range(S)]
      if j==2:a[L+S:L+2*S]=[-2*N*sg(x,z) for x in range(S)]
      if j==3:a[L:L+S]=[-133*N*sg(x,z) for x in range(S)];a[L+2*S:L+3*S]=[-6*N*sg(x,z) for x in range(S)]
      if j==4:a[L+S:L+2*S]=[-524*N*sg(x,z) for x in range(S)];a[L+3*S:L+4*S]=[-24*N*sg(x,z) for x in range(S)]
      eq(a,(45*N if j==2 else 5985*N if j==4 else 0)-(45**j if z==0 else 0))
    for x in range(S):
     a=[0]*(L+5*S);a[L+S+x]=a[L+4*S+x]=1;ubw(a,1)
     a=[0]*(L+4*S)+[K[x^y]+12*(x==y) for y in range(S)];v=40-48*(x==0)-4*K[x]
     if x==0:eq(a,v)
     else:ubw(a,v)
    c=[(-1 if q(z) else 1)*int(w%8==1) for z,b,w in C]+[0]*(5*S)
    eq(c,1024-N*sum(q(z) for z in range(S)))
    for x in range(1,S):
     c=[sg(x,z)*w*w*b*b for z,b,w in C]+[0]*(5*S)
     const=45**2*32**2
     ubw(c,2048*1440-const);ubw([-a for a in c],const-2048*832)
    eq([w*w*b*b for z,b,w in C]+[0]*(5*S),2048*45*32-45**2*32**2)
    for x in range(S):
     c=[sg(x,z)*w*b*b for z,b,w in C]+[0]*(5*S)
     principal=45*32**2
     ubw(c,2048*32-principal)
     d=[-t for t in c];d[L+x]=2048*32
     ubw(d,principal)
    limits=[(0,None)]*L+[(0,1)]*S+[(0,0)]+[(0,1)]*(S-1)+[(0,None)]*S+[(0,0)]+[(0,None)]*(S-1)+[(0,0)]+[(0,1)]*(S-1)
    qcat=lambda x:0 if x==0 else 2 if q(x) else 1
    kcat=lambda x:0 if x==0 else 2 if K[x]<0 else 1
    tags=[('c',qcat(z),b,a) for z,b,a in C]+[(t,kcat(x)) for t in range(5) for x in range(S)]
    unique={tuple(x):i for i,x in enumerate(dict.fromkeys(tags))}
    J=len(unique)
    maps=[unique[t] for t in tags]
    def red(v):
     z=[0]*J
     for i,x in enumerate(v):z[maps[i]]+=x
     return z
    rows={}
    def add(n,a,b):rows.setdefault((tuple(red(a)),int(b)),n)
    for i,(v,b) in enumerate(zip(AA,BB)):
     add(f'e+{i}',v,b);add(f'e-{i}',[-x for x in v],-b)
    for i,(v,b) in enumerate(zip(UU,VV)):add(f'u{i}',v,b)
    for i,l in enumerate(limits):
     if l[1] is not None:
      v=[0]*(L+5*S);v[i]=1;add(f'v{i}',v,l[1])
    M=list(rows);V=[[-v[j] for v,b in M] for j in range(J)]; b=[b for v,b in M]
    f=red([int(a%8==1) for z,b,a in C]+[0]*(5*S))
    print(typ,'reduced',J,len(M),flush=True)
    swap=lambda x: ((x&21)<<1)|((x&42)>>1)
    gs=[]
    for x in range(1,S):
        if not q(x):continue
        z=swap(x)
        phy=[t^(x if (z&t).bit_count()%2 else 0) for t in range(S)]
        fre=[t^(z if (x&t).bit_count()%2 else 0) for t in range(S)]
        assert len(set(phy))==len(set(fre))==S
        assert all(K[t]==K[phy[t]] and q(t)==q(fre[t]) for t in range(S))
        assert all(sg(x0,z0)==sg(phy[x0],fre[z0]) for x0 in range(S) for z0 in range(S))
        gs.append((phy,fre))
    def orbit(j,t):
        todo=[t];seen={t}
        while todo:
            x=todo.pop()
            for g in gs:
                y=g[j][x]
                if y not in seen:
                    seen.add(y);todo.append(y)
        return seen
    for j,ci in enumerate([kcat,qcat]):
        for i in range(3):
            target={x for x in range(S) if ci(x)==i}
            assert target and target==orbit(j,min(target))
    C0={n:(v,b) for (v,b),n in rows.items()}
    co=[0]*J
    rhs=0
    for n,x in CERT[typ]:
        assert type(x) is int and x>0
        a,b=C0[n]
        rhs+=x*b
        for j,v in enumerate(a): co[j]+=x*v
    assert min(co)>=0 and rhs==({'E':-1210368,'H':-46465024}[typ])
    print(typ,'orbits checked; reduced variables',J,'rows',len(rows),'strict gap',-rhs)
if __name__=='__main__':
    verify('E');verify('H')
