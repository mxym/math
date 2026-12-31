from hashlib import sha256
def verify(data,C):
 from pathlib import Path
 h=Path(__file__).resolve().parent
 rows=(h/'shards.tsv').read_text().splitlines()[1:]
 assert len(rows)==130
 c=0; tot=[0]*5
 for row in rows:
  a,b,n0,n1,n2,n3,seats,hp,hc=row.split();a,b=map(int,(a,b));ns=list(map(int,(n0,n1,n2,n3,seats)))
  assert a==c and b==min(len(C),a+1000) and ns[:4]==[C[a:b].count(j) for j in range(4)]
  assert sha256(b'\n'.join(data[a:b])+b'\n').hexdigest()==hp and sha256(C[a:b]).hexdigest()==hc
  c=b;tot=[i+j for i,j in zip(tot,ns)]
 assert c==129945
 return tot,rows
