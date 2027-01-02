from math import comb
C=lambda m:m*(m-1)//2
def kmins(m):
 out=[]
 for k in range(15):
  if not m and not k:out.append(k);continue
  if not k or not m or k>4*m:continue
  q,r=divmod(4*m,k)
  if q<1 or (k-r)*C(q)+r*C(q+1)>C(m):continue
  if q+(r>0)>min(4,(k-1)//3):continue
  if 6*m>C(k)-max(0,k-7):continue
  out.append(k)
 return out
C=lambda m:m*(m-1)//2
def build(n,L,K):
 budget=2*n*n-194*n+2970;M=16*n;A=n+7
 sts=[(m,d,e) for m in range(13) for d in range(15) for e in (1,-1) if d>=min(kmins(m)) and 2*m*(d-9)+30-13*m+m*m<=budget and (56-9*m)*A+9*m*m>=0]
 H=(6237-18*K+L*L)*A-8064*n;J=11*K-L*L
 assert H>0 and J>0
 def par(m,d,e):
  q=9-d;E=e*((63-18*q)*A-504*m)+L*A;w=11*e*q-L
  zr=H*((56-9*m)*A+9*m*m)-2*E*E
  zs=42*J-2*w*w
  return E,w,zr,zs
 sts=[(m,d,e) for m,d,e in sts if min(par(m,d,e)[2:])>=0]
 ng=10;nl=24
 target=[99,M,2*n*(n+7),L,0,L*L,9*L,0,8*n,K]+[0]*(len(sts)*nl)
 cols=[]
 for k,(m,d,e) in enumerate(sts):
  g=[1,m,m*m,e,e*m,2*(9-d)**2-7*(9-d),e*(9-d),m*(d-9),0,9-d]
  b=[14,d,-4*m,4*m,-min(kmins(m)),C(m),98,M-m,2*n*(n+7)-m*m,L-e,-e*m,15*m,2*m*(m+7)-m*m,2*(n+7)*m-m*m,-e*m,m,-min(kmins(m)),0,3*e*(9-d)+L,-m*(9-d),L*L-(2*(9-d)**2-7*(9-d)),9*L-e*(9-d),-m*(d-9),K-(9-d)]
  cols.append([(i,x) for i,x in enumerate(g) if x]+[(ng+nl*k+i,-x) for i,x in enumerate(b) if x])
 for k,(m,d,e) in enumerate(sts):
  for j in range(k,len(sts)):
   mm,dd,ee=sts[j];opp=e!=ee
   zx=(56-9*m)*A+9*m*m;zy=(56-9*mm)*A+9*mm*mm
   for h in (0,1):
    if h:
     mx=max(0,min(m,mm,4,(d-1)//3,(dd-1)//3)) if opp else 0
    else:mx=min(m,mm,3 if opp else 2,d//4,dd//4)
    for l in range(max(0,m+mm-n),mx+1):
     if h and opp and d+dd<6*l+3:continue
     if not h and opp and d+dd<8*l+2:continue
     sgn=e*ee
     z=(2-18*h-9*sgn*l)*A+9*sgn*m*mm
     if z*z>zx*zy:continue
     E,w,P,Q=par(m,d,e);F,ww,PP,QQ=par(mm,dd,ee)
     if (H*z-2*E*F)**2>P*PP or ((11*h-2)*J-2*w*ww)**2>Q*QQ:continue
     def feature(yy,dz,zz):
      return [h,int(opp)*h,sgn*yy*h,l*h,-int(l>0)*h,C(l)*h,1,yy,yy*yy,zz,zz*yy,l,l*l,yy*l,zz*l,int(not opp and l==2),-int(opp)*h,0,h*zz*(9-dz),(9-dz)*l,2*(9-dz)**2-7*(9-dz),zz*(9-dz),yy*(dz-9),9-dz]
     p=feature(mm,dd,ee);q=feature(m,d,e)
     cols.append([(ng+nl*k+i,x) for i,x in enumerate(p) if x]+[(ng+nl*j+i,x) for i,x in enumerate(q) if x])
 for k in range(len(sts)):
  for i in (4,5,15,16):cols.append([(ng+nl*k+i,1)])
 cols.append([(8,1)])
 return sts,target,cols
