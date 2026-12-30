
from scipy.sparse import hstack,csr_matrix
import numpy as np,subprocess
def propagate(X,b,e,h):
 X=X.tocsr(copy=True);X.eliminate_zeros();assert np.all(X.data==X.data.astype(np.int64)) and np.all(h==h.astype(np.int64)) and np.all(b==b.astype(np.int64));X=X.astype(np.int64);h=h.astype(np.int64);b=b.astype(np.int64);m,n=X.shape
 ls=[f'{m} {n}',' '.join(map(str,h))]
 for i in range(m):
  a0,a1=X.indptr[i:i+2];c=X.indices[a0:a1];z=X.data[a0:a1];ls.append(' '.join(map(str,[b[i],int(e[i]),len(c),*np.c_[c,z].ravel()])))
 a=subprocess.run(['./bprop4'],input='\n'.join(ls),text=True,capture_output=True,check=True).stdout.strip().splitlines()
 if len(a)==1:return a[0]
 return np.fromstring(a[1],sep=' ',dtype=int),np.fromstring(a[2],sep=' ',dtype=int)
