from pathlib import Path
import hashlib,json,sys
base_file,p2_file=map(Path,sys.argv[1:3]);Y=sys.argv[3] if len(sys.argv)>3 else '1'
src=base_file.read_text().split('def confirm_bound')[0]
assert hashlib.sha256(src.encode()).hexdigest()=='3b3877e663850c41d615e4e7c808a33a1095f01a432e5bd338e6040731433921'
ix=src.index('def capprice(');pre,body=src[:ix],src[ix:]
for old,new in [[" LAM,tau,local,eta,z,th,xi=json.loads(zlib.decompress(base64.b64decode(pck)))"," pkt=json.loads(zlib.decompress(base64.b64decode(pck)))\n bx=pkt.pop(0) if len(pkt)==9 else [0]*316;assert len(bx)==316 and all(v==0 for j,v in enumerate(bx)if j!=313) and bx[313]>=0;ref=F(bx[313],SC)\n avd=[F(v,SC)for v in (pkt.pop(0)if len(pkt)==8 else [0]*52)];assert len(avd)==52 and min(avd)>=0\n LAM,tau,local,eta,z,th,xi=pkt"],[" c=RATE-z-xi/7+lam"," dr=[rawc[k]-5*M[91][k]-2*M[67][k]-sum((x+F(1,9))*M[j][k]for aa,nn,x,j in ORDER if (aa,nn)==(1,23))for k in range(17)]\n dr[0]+=168-F(4*MM0,3)+2*YV;dr[1]-=F(8,9);dr[2]+=2;dr[3]+=15\n rr=[-M[6][k]-M[5][k]+2*(M[29][k]-14*int(k==0))-2*(M[67][k]-7*int(k==0))for k in range(17)]\n c=RATE-z-xi/7+lam"],["v[k]+=a*(lam*rawc[k]-K[k])","v[k]+=a*(lam*rawc[k]-K[k])+avd[a]*dr[k]+ref*(a*rr[k]+int(k==0)*(a*a-a**3))"],["-2*(th[p]+th[b-p])for p","-2*(th[p]+avd[p]+th[b-p]+avd[b-p])for p"],["C1[b]=t0+t1-xi*b","C1[b]=t0+t1-xi*b+(5*ref-7*lam)*b"],["(21+F(28*MM0,3))*r","F(28*MM0,3)*r"],["    return v-lam*bound+mc(t,W,E)-offs+inc","    eK=MM0*(MM0-1)//2-T;l,h=divmod(2*T,MM0);l2=MM0*l*l+h*(2*l+1)\n    upper=-(2*MM0+42)*T-7*l2-4*eK-24*MM0*f+4*MM0*E\n    return v-lam*bound-ref*upper+mc(t,W,E)-offs+inc"],[" for W in range(99,630):"," for W in range(99,630):\n  if (W+int(t+YV))%2!=1:continue"]]:
 assert body.count(old)==1;body=body.replace(old,new)
sys.argv=['check.py','51',Y];exec(compile(pre+body,str(base_file),'exec'),globals())
p0,p1,p2,p3=json.loads(''.join(p2_file.with_suffix('.prices'+str(i)).read_text().strip()for i in range(4)))
p3+=json.loads(base_file.with_suffix('.extra-prices').read_text())
try:more=PRICES
except NameError:more=json.loads(''.join(Path(__file__).with_suffix('.prices'+str(i)).read_text().strip()for i in range(2)))
p3+=more
fs=[price_one(x)for x in p1]+[capprice(x)for x in p3]+[old(x)for x in p0];ce=[capedge(x)for x in p2]
assert (MM0,YV,len(R))==(51,1,13);out=[summary(F(t))for t in range(7)]
assert out==[(v,0)for v in (1573,1497,1401,1317,1231,1139,1060)];print('VERIFIED entire no-Fano M51/Y8:',sum(n for n,_ in out))