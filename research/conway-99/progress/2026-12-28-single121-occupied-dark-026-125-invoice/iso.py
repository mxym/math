from pathlib import Path
import itertools,json,functools,runpy,hashlib
g=runpy.run_path(str(Path(__file__).with_name('joint.py')));chart=g['chart'];K=g['K'];SW=g['SW'];maps=g['g']['pe']
@functools.cache
def iso(k,s,l,t,sgn):
 a,b,f,seq=chart(k,s);aa,bb,h,tar=chart(l,t);out=[];rr=(1,0,3,2)if sgn else (0,1,2,3)
 for perm in maps:
  m=tuple(tar.index(perm[v])for v in seq)
  if m[:4]!=rr:continue
  if any(bb[m[i]]!=(SW[b[i]]if sgn else b[i]) or h[m[i]]!=f[i]*(1-2*sgn)for i in range(16)):continue
  out.append(m)
 return out
def panel(A,pi):
 r=[0]*28
 for i,rr in enumerate(A):
  r[pi[i]]=sum(1<<pi[v]for v in g['ids'](rr))
 return tuple(r)
def canon(k,l,s,A):
 out=[]
 for a,b,u,ex,sg in itertools.product((k,l),(k,l),(0,1),(0,1),(0,1)):
  for af in iso(k,0,(b if ex else a),(u if ex else 0),sg):
   for ah in iso(l,s,(a if ex else b),(0 if ex else u),sg):
    pi=list(af[:4])+[(12 if ex else 0)+v for v in af[4:]]+[(0 if ex else 12)+v for v in ah[4:]]
    out.append((a,b,u,panel(A,pi)))
 assert out;return min(out)
