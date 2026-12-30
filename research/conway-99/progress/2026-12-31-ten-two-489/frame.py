from transfer import *
import sys
def run(t,j):
 r=parent(t,j);S,N,g=board(r);s=np.array(S);n=np.array(N)
 data={z[0]:z[3]for l in Path(f'lowtriple-{t}.jsonl').read_text().splitlines()if(z:=json.loads(l))[1]=='LIVE'}
 eb=np.zeros((len(s),len(s)),int);eb[np.tril_indices(len(s))]=list(map(int,data[j]));eb+=np.tril(eb,-1).T
 ix=np.repeat(np.arange(len(n)),n);e1=eb[np.ix_(ix,ix)]
 def f(a):return sum((u<0)*(1<<k)for k,u in enumerate(a))
 rq=' '.join(map(str,[len(n),*(q for s0,n0 in zip(s,n)for q in[n0,f(s0[:4]),f(s0[4:]),0]),*e1.ravel()]))+'\n';p=Path(f'flo-{t}-{j}.input');p.write_text(rq)
