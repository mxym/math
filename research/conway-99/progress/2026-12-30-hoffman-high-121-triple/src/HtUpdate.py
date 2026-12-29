from HtUnion import *
from subprocess import Popen,PIPE
def hexs(y):
 a=sum(1<<int(t)for t in np.flatnonzero(y));return '%x:%x'%(a>>64,a%(1<<64))
def prop(d,ii=0):
 ix,n,L,H,fs,it=d;parts=[str(ix),str(ii),str(len(it))]
 for u,(q,k) in zip(fs,it):parts.extend([str(q),str(k),hexs(u==1),hexs(u==-1)])
 for x,y in zip(L,H):parts.extend([hexs(x),hexs(y)])
 proc.stdin.write(' '.join(parts)+'\n');proc.stdin.flush();a=proc.stdout.readline().split()
 if int(a[2]):return ('prop',int(a[2]))
 L=np.array([unpack(v)for v in a[3::2]]);H=np.array([unpack(v)for v in a[4::2]]);return ix,n,L,H,fs,it
proc=Popen(['./HtGeneric'],stdin=PIPE,stdout=PIPE,text=True)
def loaded(d,t,j):
 I,V=base(d,t);ix,n,L,H,fs,it=d;L=L.copy();H=H.copy();L[np.ix_(I,I)]=V;H[np.ix_(I,I)]=V
 return I,V,prop((ix,n,L,H,fs,it),j)
if __name__=='__main__':
 opts=sys.argv[1:]
 for q in open('HtMixOut.txt'):
  d=read(q);ix=d[0];path='Ht18board%d.json'%ix
  if not os.path.isfile(path)or any(s.isdigit()for s in opts)and str(ix)not in opts:continue
  for j,t in enumerate(json.load(open(path))):
   I,V,z=loaded(d,t,j)
   if not isinstance(z[0],str):
    if 'dual'in opts or 'lp'in opts:z=run(z,I,V,'dual'in opts,[ix,j,1])
    else:z=makerows(z,I,V)
   print(ix,j,z,flush=True)
