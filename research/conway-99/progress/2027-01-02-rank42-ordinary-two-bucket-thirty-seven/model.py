"""Integer rows for normalized x and every possible ordered second site."""
def sites(a,b):
    A,B=a+7,b+7
    return [(u,v) for u in range(a+1) for v in range(b+1) if u+v<=12 and (56-9*(u+v))*A*B+9*(B*u*u+A*v*v)>=0]
def row(r,t,i,j,h):
    w=(r,t,i,j)
    return (1,abs(r)+abs(t),abs(r),abs(i),abs(j),h)+w+tuple(w[k]*w[l] for k in range(4) for l in range(k,4))+tuple(h*x for x in w)
def dat(a,b,u,v,allowed=None,give=False):
    A,B=a+7,b+7;D=A*B
    diag=lambda r,t:(56-9*(abs(r)+abs(t)))*D+9*(B*r*r+A*t*t)
    z=diag(u,v)
    target=(99,16*(a+b),16*a,16*u,16*v,14)+(0,)*4+(2*a*A,0,2*A*u,0,2*b*B,0,2*B*v,2*u*(u+7),0,2*v*(v+7))+(-4*u,-4*v,-4*u,-4*v)
    target=tuple(t-c for t,c in zip(target,row(u,v,u,v,0)))
    def cols():
      for s,o in sites(a,b) if allowed is None else sorted(allowed):
       zy=diag(s,o)
       for r in ((s,-s) if s else (0,)):
        for t in ((o,-o) if o else (0,)):
         for h in (0,1):
          for p in range(max(0,s+u-a),1+min(s,u,(0 if h else 2) if r>=0 else (4 if h else 3))):
           i=p if r>=0 else -p
           for q in range(max(0,o+v-b),1+min(o,v,(0 if h else 2) if t>=0 else (4 if h else 3))):
            j=q if t>=0 else -q
            if (i>0 and j>0) or (h and p+q>4): continue
            g=(2-18*h-9*(i+j))*D+9*(B*u*r+A*v*t)
            if g*g<=z*zy:yield ((r,t,i,j,h) if give else row(r,t,i,j,h))
    return target,cols()
def global_dat(a,b,S):
    return (99,16*a,16*b,2*a*(a+7),2*b*(b+7)),[(1,u,v,u*u,v*v) for u,v in S]
