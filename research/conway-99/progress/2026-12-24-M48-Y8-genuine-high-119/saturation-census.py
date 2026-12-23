"""Run: python verify.py published-high120-verify.py angular.cache ordinary.log (no numerical solver)."""
import hashlib, json,zlib,base64,sys
from pathlib import Path
assert __debug__ and len(sys.argv)==4
assert hashlib.sha256(zlib.decompress(Path(sys.argv[2]).read_bytes())).hexdigest()=='cfdf43a2ff2a540c19388d01753264039a512490a1e538944adc5a5ccf7c8608'
expected=json.loads(zlib.decompress(base64.b64decode('eNrFl1mOwyAMhi/Ew5ApHXyWKPe/xrDjrdkorRRVVRxjf/mNcdZ1tX8mXs90uXTF/5tZ119nloex3tjFpB9rw41gCXeLzXabD4bwbLbFJasNoiE5h7vZ72Gcic/3VZPTTzDYJT+eTI94r4aK98uaLlhqoJxPzBJalinQtkWIr/AVmyQsbgiRuiFG6neC8okuSYlJMCUhKZSSpOUsUAgldaOUyC2/SU7SsuKK6JR5LTdfy5yp0LKGw5Qe2YiWYFC4Iy2fRrsKZcvWYi1JtjViyaBTtoiF0nOdkwchERUL7OUILRklyXU6JXqvrkHiEnCDjA4XQEN0hqx4iZBUq7LvFB3lnpzfeYjtuo53KeMGf9Fgg0pugDOtrINCMk4grTEV1BLzrqKNRqIimk9p2kOeJm3GQgrCdEy6K+oEUtz3lC5Eq5f2IVS9sNOJvlG9oPTbXU39/iB0SMoT7qi4zX+I9JWmGqjnoP6AUyrqT2H62+fnRUoyQ+mFu4xSLuoRymeoj1CO7M99TrY/MWir2jukaN1LTffMSSp6ypktOrEbAf1euTHjgjLj9pOUqQpjM26tlOmUfMYFOeOOMb6accle+CKh12WsXhiR2JiM/r2MaMi6O/iBMvi1nSlHPxgd/ajnGVqmmuff2Pj14m9s4qc0XK+fnvgbG5RvbH56Ckml3Bcoob4gHbMaFU7o3RaMZuzdVqteEliWrzBiWGoMtNs/LJYccQ==')))
CERT={int(k):v for k,v in {"0":"eNptz80NwCAIBtBVjOea8CdqV2k6iXH3qj00VTxwePlAuKqPSYo/XdJCDLPi4bpm7YoYOYu+dXLBPawgYijBGPz1Yxzan6lp0Xa46pGhc1jSyLyPIDI2IyILo9VejHtJrJ/mteGXbfcD6/BAhw==","1":"eNptz7sNwCAMBNBVEHWQsPnYzipRJkHZPQaKRIbmilecz1fzICj+dFAS5zoTD6dMoExVMMWRoIqIeaNcWPUrgDJVdlqj0edwzXNce3lzi2k12SyVpBYs9sIA/1/7pDzYDs1kd94vNa47Ow==","2":"eNptz8ENwCAIBdBVDOc2sYAgXaXpJMbdq7WpiXrh8PL5gStB0ChwuoMxBv3m5kA8c2HtLlVFsCj9SaamtFQeNG8ugVXdh7DpXICIi8MQ3/2ZbRWmxRPIrcF3t3w/ang0RQ==","3":"eNpt0FEOgCAIBuCrOJ918wcT7Cqtk7TunlarTXnh4Rsw+LfDk2r2q0MmXeStwXmqhMbye2nKkGqoojTlbz7zo2KqDnoGd3ikZV4MZAuNE0BsYd8ZJy1GK6feivR77Snc2cThB9LxsXO/AJDWQCg=","4":"eNptz0sKwCAMRdGtiGMLPs3PbqV0JeLeq9CRcXrIJcnTI1q8A6q2ilyJrFgKkWWiWBNmaCHQNIG3CvLYKJ9wz0cKPR5y84TDarC3suz6/1A2KViToov3Xvcrx/sBJCg0/w==","5":"eNptz8sNgDAMA9BVqp5BwombpKyCmKRidz7iBLk+WXayjaqhva4F6l2xKBkSU7nY7WKLbq3BheCjgb8SykSdLdVv7zGVUeXOzp+wxL8AlAyTY2FLhszQ7/X3fW9hgmM/AUZPN+o=","7":"eNptVlmKXDEMvMrQ32nQvuQqIScZ5u6x9TIDtvTVUKifquTS8ufzhfn6/UHICezCjPbr46W2MKRgIRLNyIUZbgzdxEEjSBbGKBt0RKJMMaUFrp8FmnzDurBkOLJQYThgsT8IlorhaJtMivQ40Y55kUlSZLbI2AwRELuWhZbCH9G6SSJZdjkoBE0PrgI0AhhpE+gdTJCmczHf6V3CjDdDKNA3/4CfDyyQlpINqhpKOtP+O7HvmjDBN15g9OyrFtayU0gOoOoE2vDNxx9XZEhTREldEaNnU8RcrjkVMQ92YE9o2ReIU2RMkV07B8IETpGc3Xmr8oPHOGLwoyBPjbQqvVAhD3hquEGXbKrEFSaQG1dxsyHSYgB9+nsOTSbBk6j/NjsLoBBDkylJbzJ16KoWiBPYX1UddYhEG0DyAaxCn+7Tx1OneQ2kt6Nh9nY0gp7ITLunzAyGSNMh0mEAoz/eCuztaC6DoszejusrvfPcagWcMhfYebqRTOAYaUMivv7+9evj89UL3wu8rZEr0SqKSNb8xWH6n0Q0anj3QbfD3k/5ns6sQTcMmlZqoWbxMs776jHri/aZzWd/Xd1dhDW6ZXMgbH17lYve3wWB2IyjO6v23lt5TZdkje2WGvI/NHzzqK3zE0SbbrX9+xxm1UxnWG5V7+t6eKpUrIq01LrvGxS0MUHIRhhx2L7PHWS+loGtLq/jgbbYsyRI3DjjY4rrRCgT34HRi4C15W55a7x2juWg+5aZ/IIK3VhYI+W6L4ybY54+v1vBfPAROgwXDwyEnnl0UQ8fEiV1RnVYXXdE7YGz5gTcZROMLQtDb9eld3qFygOnp6je+xwpVM99vizVQXdagGpVXl6hmm2n0Ui6AUimTiDprUBPhx92ptoeVxbrLqW6Bm6KNmip2/SyM9XZcBXMvRe2Jkk7Qid9l03s6+8/gIJo9Q==","8":"eNptVltuJDEIvMpovtOSeRhwrhLtSaLcfW1aM4ld/FbjpkwV4K/vJ43n54ODbDTSFto/Hs9uEyO31k0kGsfEjBAT0nVYTT3ChWVMUK2vyHcc+QSH7MclsUBMO2JdJiadidjmF1uYr8z9l/fEqNHiPSykjeiD1lXmkYF0SLnheRWG5BRRgaNVoCM4GlfgYh9JZ+VPjJNnnwo0b8qc7IelFKQqZjScFlFmXudvuTJ4/ZVDDFJx6CjATnD7CdpJisO4OG1SgKEgEg8u8gw2iBTygaBnlQFEJ0lI4WIJL3wsEYWTlaSy8izKVhNdoHcUf4IBXNXNikiLAnQpwKGY/VbZxzRIZluRvUVh8u4NiU6QKtAqME5DdKcq8LbjCRpo310Lk3ePwuTWtDD5/Nzht2bWTqYTQ6YT8wL0VoCBgsxANLm5oskniCa3MdDkbtwr8CD/8/H4fipqvMKunWVg1SglH6/qSg6cXsQN/F3Su1TbOzbbHXvQTwlylLO9U+RuAO+mIw6bLLrXXpLcAbdl8sOCktneHtmFf8guKC/F7be3V91wrqULru0GsSCjV9XWzXMbXPutAts0bmF2scJRwGzc4xI54fY1lpPgYnF7cc6Fh71AhPOemMFixFJg2DIkWZa98iTYHHOlFiZLwU+X5fw8bEbZwueaTpkgspgLlI192pS8WtMoKgW6i3L0X0d1U8ITG0WFUsPDJ3ObQ0dwMY65CViRU+vTxtywETmX7pElHbC77H5EnB5lLl5vzI4u5Xyw7DZlKZirQMFZKz9z9dowHI9sVmDFOyeX6vnMUVSL41gLP//+A0h/GC0=","9":"eNptztsJwCAMBdBVxG8FY6LRrlI6ibh7Y1sqaH5CONw8zmaxYLWHAYol8VedES4gzNOzKAGSokxJFP95wlezqrxod6bZODb4JRzLvkD6/QN4Tm04xv2qKSnRHDQkDcf7HsL02q8bF2s/1w==","10":"eNpt0EkOwCAIBdCrGNeayCBqr9L0JMa712HRRtmweIEP4a6WMhV7GYiUWVZFZzpn6JykIIVZoSsDsaKJY9cvAOJSUTVt2pypFkeC35oxnwHAeF4Ac9WBY9zvKkFpFdZwXOrh/5r2vB7KO/Q=","11":"eNptz7ENwCAMBMBVEHWQeAMGskqUSRC7x5AikaH54vS27KtZVHsapFAiv0mHsQzBzJWCnwmxgLhijV7wG0aaiB2Swn6YZjc7y0rY3IO0sSzmFNIoOvx/HFWeXXUlsv6n3w/DRDkK","12":"eNpt0EsOwyAMBNCrRFkXyRh/e5WqJ4ly92IStRV448WTNZh5HXt19P25VUAWuudj66y1M1c0hDFDEZESNY6IvwAYKrAqK/mawOp13RUgSlQEuzYjqXzNS1t84xsLt9Kk52M7doP1Bkt+ZrqaJ714vF1mjMBirtR4TAnU9crealIfcoZZ0S0uKrNSS1ZHoeVnKEN1Wj3fH/asZl0=","13":"eNpt0UEOxCAIBdCrGNc18QsizlWaOUnTu4/STJoom794EQE9r4geP6GiaMmWOEIUDCtVGPnJYQTesXMeSMqC+qThLH9vzA+WHUlpdv9faGms2IdiEDvaWPa5hrZF7yNc0VlBd4KzPqpjs0dasMyD6aUiE70u9iLLOrBtNpzlaVXJzlFhD21Q7Y2pWopNn5cfub8/fHNkKQ==","14":"eNptz7ENwCAMBMBVEHWQeAMGskqUSRC7x5AikaH54vS27KtZVHsapFAiv0mHsQzBzJWCnwmxgLhijV7wG0aaiB2Swn6YZjc7y0rY3IO0sSzmFNIoOvx/HFWeXXUlsv6n3w/DRDkK","15":"eNptVktuWDEIvEqUdZ7E/9OrVD1JlLsX8xatjbcjGzMwA/79/Yn5+esDkShS1Mni6+PTsLBkdVFxJy6IUdY5dhIyy0wpUEwLdAlN40Bfd5OhMJJUJqQK2BheMF8BSdwMjI0bi4WFoySkii5MeN71lUw4s5FUjlgYAq5HEAwUUQVinUSynHmjEIzEMWIFMOJgYAx6MRqvY8IV5MGnQBmEMCkviaa/6VMyAazghRKR7FEXVWJfdVdDEacwXpwo2MZbFBI3MC+grpiMmKioCfGCNpjWg3i5HjJJUdKFFKPnJMXcwtlJsSeMrAqccipwMi1wMq1+30C++IBfSexOEOSbFapWQ1LiXf4902KtN9AuoNPQVIE80hdPmelL8ExfIS6OUJLpCHWYSRU4jVvgrL466uU63mKSX0C5+ETf5h+SMpCLT8x0+qTAHJKyujUSKFAHKbOYPSlw9sQc5pQyF7zM28yLI6p80xFuNEdKgdO8Bc5Ku/Fx/efr4/tTJvlCnp3l6rCFETJLpq+hNeWFqxDPcUz/n6vYQ3D1+zkm+KrBcwwbbayKLg5sAe8Euth/GoWmTbpKLpQ1A8oHvcKma1f4J+tMeRoS+ubKLRCyjIZssJS4yD97d5TnsZms5oWUzZ3iq/2PgEpkWTFWuIDBqgX5/GvDglp5QuhQ20ZXdcNHaj0Inr0x7a69fcmzVz1uHmLOKrbVzu/V73PZgY5MKoeRML66OS63Ili4ZkAZJ3tL02K71wSJpzRf5RwKa0fsRcBW01EF7F108qvok2DL7PBAD6PTBK2045lXakeSOrcbXsYTtmIOj6LJLIX5RW/ol5CtriPHV15Hjj3vDta9AE/WLbsDa42dieflpwE4vyQgl3PXKQHTedT/vl161IraJUqtnl0o1DvqEAr1X27nR711j4pRa+cwM8kUFMnNWkVsnryMDOqVVYmACdWxJthfC/f08HrbsrF3yNUHoN6o/3l/Ifuv7OgCEqbRD/s75hhI1WulcYOz/eS3n+ZujvfzeaMXB72fP38BvGBkJA==","16":"eNpt0UEOxCAIBdCrGNc1QQTEuUozJ2l691FcdFLYsHghX4TzynXgyJ/EFRXBaj3SVJGpyEIVdp2KiBSosk5tSlJ5160r94mFrQJeuZP1wl+ysYofTYAoUJHmR5v6Hvg+0pUVfK8GX7P3yxu7bxw1sBVYHkJZ2MO1+g/tVRenHLUGF0RqEVqojk6NrYppf93k/v4A+hJmbA==","17":"eNptzkEKxSAQA9CriOsWnFEzk17l809SevdqF4Wq20dI8jsjLJV4BAcrqoplyhaaFjSVnEou5ork1pnkHDaBNn2TILpCfKkc9NrCGdlP7EOYNhcoVscUXEQtz2fVal8a1Z/9T+31vwHh+Dih","18":"eNptzkEKxSAQA9CriOsWnFEzk17l809SevdqF4Wq20dI8jsjLJV4BAcrqoplyhaaFjSVnEou5ork1pnkHDaBNn2TILpCfKkc9NrCGdlP7EOYNhcoVscUXEQtz2fVal8a1Z/9T+31vwHh+Dih","19":"eNptlVuOHTEIRLcyut/Tkine2cooKxnN3tOmE0XX8NlHbjBFYb6+X5SvXx+s6QTwAj4/XmoNMUlj4t5YctyMPEONSIluRomdA+Fu6SHkXNR2GjIKX7p2mJsC2Img/0Nsyq777PIkNstlWjT6BXDHn2AOcKgTYdPvhgnyAKPrhERV+tQOM8pS1EsV0oAzB6Eo8+qV8v3VZL1hL4pj+QCJJygTnGLyBL2rJ8SDTZA+eYdbReoyGEU9BqPYksEot7SDUQyDKGa2JqgTtAlOMX36Pbr65kve6l9RVKZSMwenOOngFDfqVr1hTDAHCJmgtV65na3++fz4fu08yql3zaK8/6Z9y+tg3c3l0OtgXUz0nkF7Al89WmwWmYilriobYThWfYH+O2mbWZ17b0s9PsdQRw4Hn9l9j5g7yyV2a/vwnXqYE1rlZ+H7YYnECivo7/cu8xD1AomkKw30JoG77+ho+5MFO7dTCkTuIaynvN6sS/76UFzqJHfbk6Dfpwb5bL30kXsMfx3QpFdT83p6rub1gMBgFJRAR8OevXS1daXdBICPR3OIyoPtIdwaCZkMAxkW4LSrbJAYz/49LmTZ/Qan+v1Yv88LfsKaxhZg0j66DxEyOAnnnv/5/QdahKcL"}.items()}
from pathlib import Path
p=Path(sys.argv[1]);assert hashlib.sha256(p.read_bytes()).hexdigest()=='1cf526d2cc55892fb38211d022f1044310b8629a41df2f94eba0f0ad60e7de88';s=p.read_text();initial=s[:s.index('if len(sys.argv)!=5:')]+"""
D,free,V,G0=json.loads(zlib.decompress(Path(sys.argv[2]).read_bytes()));G={tuple(k):dict(r)for k,r in G0}
"""
s=initial+s[s.index('from fractions import Fraction as F\nprint(\'DIMS\'',s.index('if len(sys.argv)!=5:')):]
ix=s.index(' for k,(ok,wcoef',s.index('def pmat'));s=s[:ix]+"""
 # Every set of at least two native high axes imposes physical contact overlap on the -1 shore of f.
 # Station f=d_p: all high share p, use 14 neighbors with ten negatives per field.
 def JJ(n,t):
  q,r=divmod(t,n);return n*q*(q-1)//2+r*q
 def bd(k):
  return min(min(JJ(17,13*k-a)-(k-1)*(k-a)for a in range(k+1)),k*(k-1)//2+JJ(14,10*k))
 for k0 in range(2,9):
  for H0 in itertools.combinations(range(8),k0):
   if sum(M[i][j]for i,j in itertools.combinations(H0,2))<bd(k0):Xsel&=~np.all(HS[:,list(H0)],axis=1)
 # Exact Schur complements, including all radical/zero constraints.
 import sympy as sp
 GM=sp.Matrix([[9*m-99 for m in rr]for rr in M]);piv=list(GM.rref()[1]);K=GM.extract(piv,piv);adj=np.array(K.adjugate().tolist(),dtype=object);de=int(K.det())
 assert de>0
 mask=np.flatnonzero(Xsel);ch=(9*XX[mask]-33).astype(object);PS=ch[:,piv]
 C=PS@adj
 keep=np.all(C@np.array(GM.extract(piv,range(8)).tolist(),dtype=object)==de*ch,axis=1)& ((C*PS).sum(axis=1)<=196*de)
 Xsel[mask[~keep]]=False
""" +s[ix:]
s=s.replace("for deficit,need in [(4,3),(5,6),(6,43),(7,123)]:","assert min(fee+5*sum(pr) for rr in out for _,fee,pr in rr)==12\nfor deficit in [8]:").replace("assert not surv and len(seen)==need;checked.append(ne)","print('REMAIN',deficit,len(surv),flush=True);assert json.loads(json.dumps(surv))==expected and (ne,len(seen),len(surv))==(440,555,22)")
exec(compile(s,'M48HF','exec'))
import numpy as np,sys,json,zlib,base64,itertools,collections
from pathlib import Path
from scipy.sparse import coo_matrix,csr_matrix

from itertools import product,combinations
import sympy as sp
import math
from collections import Counter
D,free,V,G0=json.loads(zlib.decompress(Path(sys.argv[2]).read_bytes()));G={tuple(k):dict(r)for k,r in G0}
F=len(free);I=range(8);P=[(1,0),(2,2),(0,1),(5,2),(6,0),(5,5),(0,6),(2,5)];FS=G[1,23,0,0];CS=G[2,22,0,0]
def tfs(ds):return [(8 if dd==13 else 0) for dd in ds]
xx=np.array([x for x in product((-1,6,13),repeat=8)if sum(x[::2])==sum(x[1::2])],int);cc=np.array([x for x in product((5,12),repeat=8)if sum(x[::2])==sum(x[1::2])],int)
from fractions import Fraction as Q
import hashlib, ast
ordinary=Path(sys.argv[3]).read_bytes()
assert hashlib.sha256(ordinary).hexdigest()=='32bbc98cf15ba38b1ad36e59d783d62edd3d0bc79e3a80ffc34204bf59ae6938'
stock={}
for ln in ordinary.decode().split('START\n')[1].splitlines():
 if not ln.startswith('('):continue
 q,s=ln.split(') ',1);ab=ast.literal_eval(q+')')
 m=sp.sympify(s); names={str(v):v for v in m.free_symbols}
 stock[ab]=max([math.ceil(8*m.subs({v:{'M':48,'Y':1,'t':0,'W':W}[str(v)] for v in m.free_symbols}))for W in (522,588)])
freecaps={slot:min([stock[tuple(c[:2])] for c,ls in G0 if slot in dict(ls).values()]) for slot in free}
def reprise(E,U,be,bu,L,xf,st,cl,k,Wcol):
 boxes=[(0,freecaps[free[i%(F+1)]]) if i%(F+1)<F else (-9724,9724) for i in range(Wcol)]+[(522,588)]+[(0,588)]*(st-xf)+[(0,99)]*(cl-st)+[(0,48)]*(L-cl)
 u,e=[{int(i):int(w)for i,w in a.items()}for a in json.loads(zlib.decompress(base64.b64decode(CERT[k])))]
 assert min(u.values())>=0
 co=Counter();cost=Q(0)
 for rs,vs,mu in [(U,bu,u),(E,be,e)]:
  for i,v in mu.items():
   cost-=v*vs[i]
   for j,h in rs[i].items():co[j]+=v*h
 for j,(l,h) in enumerate(boxes):cost+=co[j]*(l if co[j]>=0 else h)
 assert cost>0,(k,cost)
 print('EXACT',k,len(u),len(e),str(cost),flush=True)
def LP(N,M,k):
 M=np.array(M,int);hs=xx==13
 good=np.ones(len(xx),bool)
 for i,j in product(I,I):good&=(~hs[:,j]) |np.isin(M[i,j]-xx[:,i],list(G[2,32,*P[(j-i)%8]]))
 GM=sp.Matrix(9*M-99);p =list(GM.rref()[1]);K=GM.extract(p,p);ad=np.array(K.adjugate().tolist(),dtype=object);de=int(K.det());mat=np.array(GM.extract(p,I).tolist(),dtype=object)
 def isps(X,q,n):
  v=(9*X-33*q).astype(object);b=v[:,p]@ad
  return np.all(b@mat==de*v,axis=1)&((b*v[:,p]).sum(axis=1)<=(9*n-11*q*q)*de)
 good&=isps(xx,1,23);x=xx[good];c=cc[isps(cc,2,22)];sx=x.copy()
 # columns are nonnegative real counts. PZ coefficient is allowed free and orientation-dependent.
 zs=8*(F+1)+1;Wcol=8*(F+1);bs=[(0,None)]*zs;bs[Wcol]=(522,588)
 for i in I:bs[i*(F+1)+F]=(None,None)
 xf=zs;st=xf+len(x);cl=st+len(sx);L=cl+len(c)
 bs +=[(0,None)]*(L-zs)
 def atom(i,slot):
  a={};right=0
  for j,v in V[slot]:
   y=Q(v,D[slot])
   if j==F+2:right=y
   else:
    k=(i*(F+1)+j if j<F else Wcol if j==F else i*(F+1)+F)
    a[k]=a.get(k,0)+y
  return a,right
 U=[];E=[];bu=[];be=[]
 def val(i,slot,value,add=None,le=False,minus=False):
  a,r=atom(i,slot)
  if add:
   for j,v in add.items():a[j]=a.get(j,0)+v
  if minus:a={j:-v for j,v in a.items()};value,r=-value,-r
  (U if le else E).append(a);(bu if le else be).append(value-r)
 def row(a,r):E.append(a);be.append(r)
 for i in I:
  for h in range(len(D)):val(i,h,0,le=True,minus=True)
  for j in I:
   for d,slot in G[3,35,*P[(j-i)%8]].items():val(i,slot,int(M[i,j]==d))
  val(i,FS[13],N[i])
  for d,slot in FS.items():
   a={xf+j:-1 for j in np.flatnonzero(x[:,i]==d)};a.update({st+j:-1 for j in np.flatnonzero(sx[:,i]==d)});val(i,slot,0,a)
  for d,slot in CS.items():
   val(i,slot,0,{cl+j:-1 for j in np.flatnonzero(c[:,i]==d)})
  for j in I:
   for d,slot in G[2,32,*P[(j-i)%8]].items():
    a={xf+l:-1 for l in np.flatnonzero((x[:,j]==13)&(M[i,j]-x[:,i]==d))};a.update({st+l:-1 for l in np.flatnonzero((sx[:,j]==13)&(M[i,j]-sx[:,i]==d))});val(i,slot,0,a,True,True)
  for d,v in [(-1,34),(6,64),(13,1)]:row({st+j:1 for j in np.flatnonzero(sx[:,i]==d)},v)
  for j in range(i):
   zz=((sx[:,i]-6)//7)*((sx[:,j]-6)//7);row({st+l:int(zz[l])for l in np.flatnonzero(zz)},int(M[i,j]))
 reprise(E,U,be,bu,L,xf,st,cl,k,Wcol)
for k,(N,M)in enumerate(expected):
 if k in CERT:LP(N,M,k)
 else:
  assert k in (6,20,21) and N==[16]*8
  print('SURVIVOR',k,N,M,flush=True)
assert len(CERT)==19
print('VERIFIED 555 22 3, all three have fifteen genuine high fields per source.')
