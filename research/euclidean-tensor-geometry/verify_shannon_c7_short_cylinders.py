"""Finite variable-length seven-cycle certificates. Standard Python 3.9+, no solver."""
from fractions import Fraction
from itertools import combinations
from math import prod,comb
from pathlib import Path
import hashlib,json,re
from functools import lru_cache

ABC='BNADOHV'
FAR=set('BO BH BV NA ND NO NH NV AD AH DV'.split())
FAR|={v[::-1]for v in FAR}
FIVE={"B":"ABH AHD AHN BBB BVA DBV DVD DVN HDD HDN HND NAH NDV NHD VAB VDA VNA","N":"AHD AHN DNV DVD DVN NHA NHD NNN","A":"AAH ABB AVA DDH NAN NBA","D":"ADV ANV DAV DBB DHA NBD NDN","H":"HNN HVV NHN NNH","V":"NNV NVN VNN VVV"}
PENT={"I":"AHD AHN DVD DVN","B":"ABH BBB BVA DBV HDD HDN HND NAH NDV NHD VAB VDA VNA","A":"AAH ABB AVA DDH DNV N*A NAN","D":"ADV ANV DAV DBB DHA N*D NDN NNN","H":"HNN HVV NHN NNH","V":"NNV NVN VNN VVV"}
SIG=lambda p:(*p[:4],p[5],p[4])
PHI=lambda p:(p[0]-p[1],p[3],p[5],p[4],p[1],p[1],p[1])
def ck(t,msg):
    if not t:raise ValueError(msg)
def far(a,b):
    return any(x+y in FAR for x,y in zip(a,b))
def het(L,R,N,H,V):
    a,t,s,o,h,v=R;A,T,S,O,_,_=L
    z,n,p,q=N;u,uu=H;w,ww=V
    return ((A-T)*(a-t)+T*s+S*t,T*o+O*t,z*o+u*h+w*v,
            n*o+uu*h+ww*v,p*o+(w-ww)*v,q*o+(u-uu)*h)
def forms(f):
    two={l:list(sw)for l,sw in f['S3b'].items()}
    two['N']=['DVN'if w=='DHN'else w for w in two['N']]
    cert=[]
    for mode,T in enumerate((two,{l:sw.split()for l,sw in FIVE.items()})):
        J=set(T['B'])&set(T['N']);S={l:set(sw)-J for l,sw in T.items()}
        aux=S['N']|S['A']|S['D']
        switches=[(('BVD','HVD'),'*VD'),(('NVA','NBA'),'N*A')] if mode==0 else [(('NHA','NBA'),'N*A')]
        for old,new in switches:
            ck(set(old)<=aux,'cylinder scope');aux-=set(old);aux.add(new)
        a={w for w in aux if all(far(w,h)for h in S['H'])}
        cert.append({'I':J,'B':S['B'],'A':a,'D':aux-a,'H':S['H'],'V':S['V']})
    cert.append({l:set(sw.split())for l,sw in PENT.items()})
    for T in cert:
        for l,sw in T.items():
            ck(all(len(w)==3 and set(w)<=set(ABC+'*')for w in sw)and all(far(u,v)for u,v in combinations(sw,2)),'within '+l)
            for m,ww in T.items():
                if l!=m and ('I'in(l,m)or l+m in ('BH','BV','AD','AH','DV')or m+l in ('BH','BV','AD','AH','DV')):
                    ck(all(far(u,v)for u in sw for v in ww),'across '+l+m)
    return cert
def build_rows(c,g0):
    P=c['patterns'];book=lambda k:tuple(map(int,c['books'][str(k)]))
    ref={'G5':g0,'G10':P['P10'][0],'sG15AX':SIG(P['P15A8'][0]),'sG15Ah':SIG(P['P15A8'][0][:2]+P['P15A8'][1])}
    assign={'g1':[('5','5'),('4','4'),('3','3')],'g3':[('9','9'),('6','6'),('3','-')],'g5':[('-','H')],'g7':[('9m','9m'),('-','-'),('3','3')]}
    dleft={'g1':5,'g3':9,'g5':2,'g7':9};nodes={s['name']:s for s in c['tree']}
    def pattern(n,g,i):
        L,N,H,V=P[n];inside=None
        if n.startswith('N<'):
            inside,child=n[2:-1].rsplit('>,',1);inside+='>'
        if n.startswith('S<') :_,child,inside=n[2:-1].split(',')
        if inside:
            z,b,s,t=pattern(inside,g,i+1);N=het(z,ref[child],b,s,t)[2:]
        pick=lambda key,fallback:fallback if key=='-'else H if key=='H'else book(key)
        x,y=assign[g][i];return L,N,pick(x,H),pick(y,V)
    @lru_cache(None)
    def row(tag):
        if tag.startswith('SP:'):return row(tag[3:])
        if tag.startswith('FROZEN') or tag=='frozen g0':
            w=7 if tag=='frozen g0'else int(tag[6:]);i=(7,15,12).index(w)
            z=tuple(map(int,c['child_rows'][i]));b,o,v,h,t,_,_=z;return w,(b+t,t,o+h+v,o,h,v)
        if ':'in tag:
            left,right,sw=tag.split(':');w,R=row(right);L,N,H,V=pattern(nodes[left]['pattern'],left,0)
            a=het(L,R,N,H,V);ck(sw in ('0','1'),'orientation');return w+dleft[left],SIG(a) if sw=='1'else a
        if tag.startswith('swap '):
            w,R=row(tag[5:]);return w,SIG(R)
        if tag=='G':return 1,g0
        mt=re.fullmatch(r'(P10A?|P15A8|P15A5|P15X) (main|spine (\d+) final flip ([01]))',tag)
        ck(mt,'base row '+tag);name,which,d,flip=mt.groups();k=2 if name.startswith('P10')else 3
        L,N,H,V=P[name]
        if which=='main':return k,tuple(L)
        d=int(d);ck(k<d<=7,'spine width')
        for j in range(k,d):
            side=tuple(H)if j==2 else book(j)
            if j==d-1:return d,het(L,SIG(g0) if flip=='1'else g0,N,side,side)
            ctx=het(L,g0,N,side,side)[2:];own=(L[2],L[2]-L[3])
            L,N=het(L,g0,L[2:],own,own),ctx
        raise ValueError('spine end')
    return row
def getprofile(T,rd,A):
    dims,rows=zip(*rd);R=list(map(PHI,rows))
    v={l:sum(prod(A[d]if a=='*'else r[ABC.index(a)]for a,r,d in zip(w,R,dims))for w in sw)for l,sw in T.items()}
    j,b,a,d,h,vv=(v[l]for l in 'IBADHV');ck(h==vv,'balanced endpoints')
    return sum(dims),j,b,a+d,h,max(b+h,a+d,a+h,d+h)
def rates(cert,c):
    g0=(365,8,365,320,26,19)
    row=build_rows(c,g0);A=[1]
    for k,s in enumerate(cert['short'],1):
        if s[0]=='p':
            _,i,j=s;ck(0<i<k and 0<j<k and i+j==k,'short concatenation');v=A[i]*A[j]
        elif s[0]=='s':
            d,p=row(s[1]);ck(d==k,'single width');r=PHI(p);v=max(r[0]+r[5],sum(r[1:4]))
        else:
            ck(s[0]=='t','short operation');sw=cert['words'][s[1]].split()
            rr=[row(t)for t in s[2:]];ck(len(rr)==3 and sum(x[0]for x in rr)==k,'triple width')
            ck(all(len(w)==3 and set(w)<=set(ABC)for w in sw)and all(far(u,v)for u,v in combinations(sw,2)),'terminal separation')
            v=sum(prod(PHI(a)[ABC.index(c)]for (d,a),c in zip(rr,w))for w in sw)
        A.append(v)
    T=forms(FIRST);ps=[]
    for mode,*tags in cert['types']:
        rd=[row(t)for t in tags];ck(len(rd)==3 and all(1<=d<len(A)for d,_ in rd),'finite child width');ps.append(getprofile(T[mode],rd,A))
    ps.sort();dmax=max(max(p[0]for p in ps),len(A)-1);base=A+[0]*(dmax+1-len(A))
    for d,j,b,x,h,p in ps:base[d]=max(base[d],j+p)
    for d in range(2,len(base)):base[d]=max([base[d]]+[base[i]*base[d-i]for i in range(1,d)])
    m=len(ps);Q=[[b*B+x*H+h*X for _,_,B,X,H,_ in ps]for _,_,b,x,h,_ in ps]
    F=[1];U=[[p[-1]for p in ps]]
    for k in range(1,1+max(int(v)for v in cert['endpoints'])):
        v=max(base[d]*F[k-d]for d in range(1,min(k,dmax)+1))
        uu=[max(base[d]*U[k-d][i]for d in range(1,min(k,dmax)+1))for i in range(m)]
        for t,(d,j,*rest)in enumerate(ps):
            if d>k:break
            pre=U[k-d];fk=F[k-d];v=max(v,j*fk+pre[t]);uu=[max(a,j*b+q*fk)for a,b,q in zip(uu,pre,Q[t])]
        F.append(v);U.append(uu)
    for n,(lo,nd,h)in cert['endpoints'].items():
        n=int(n);k=5*n;v=sum(comb(n,i)*2**(n-i)*F[i]for i in range(n+1))
        s=str(v);ck(len(s)==nd and hashlib.sha256(s.encode()).hexdigest()==h,'integer witness')
        ck(lo**k<v*10**(15*k)<(lo+1)**k,'integer-power interval')
        if k==285:ck(v**680>int(FIRST['tang_M680'])**285,'direct comparison with the 680-coordinate Tang integer')
        print('finite',k,'digits',nd,'floor(rate * 10^15)',lo)
    rd=[row(t)for t in cert['asymptotic']];ds,rows=zip(*rd);ds=list(ds);rows=list(map(PHI,rows));ck(ds==[1,16,13],'recirculating widths')
    A0=[1]*17;j,b,x,h,_p=getprofile(T[2],rd,A0)[1:];A1=A0[:];A1[16]=2
    c16=getprofile(T[2],rd,A1)[3]-x;x-=c16
    ck(c16>0 and x>0 and all('*'not in w or w[1]=='*'and w.count('*')==1 for sw in T[2].values()for w in sw),'one recirculated width')
    old=Fraction('3.258840558337903')**5-2;pt=lambda t:(t**30-j)**2-b*b-2*h*(x+c16*t**16)
    ck(old**30>j and 60*old**14*(old**30-j)>32*h*c16,'monotonicity')
    lo=3258840890111856;ck(pt(Fraction(lo,10**15)**5-2)<0<pt(Fraction(lo+1,10**15)**5-2),'capacity signs')
    print('asymptotic Theta(C7)>3.258840890111856')
if __name__=='__main__':
    dr=Path(__file__).resolve().parent
    def read(n,h=None):
        a=(dr/n).read_bytes();ck(h is None or hashlib.sha256(a).hexdigest()==h,'pinned bytes '+n);return json.loads(a)
    PAR=read('shannon_c7_parity_sidebooks.json','932c2cf2558eef6eaa4e6aedbbb84b42aea1f6ac99c3ad790809b7c373d2ec98')
    FIRST=read('shannon_c7_isolated_tang_certificate.json','eebbea7ec476edee899e684fbedffa362022483b8d94173981470a669623417a')
    C=read('shannon_c7_short_cylinder_certificate.json')
    rates(C['reduced'],PAR)
