from itertools import combinations,permutations,product
def main():
 pts=((0,0),(0,1),(1,0),(1,1))
 cyc={tuple(sorted((i,j))) for i,j in combinations(range(4),2) if pts[i][0]==pts[j][0] or pts[i][1]==pts[j][1]}
 cs={2:0,4:0}
 for f in permutations(range(4)):
  e={tuple(sorted((f[i],f[j]))) for i,j in cyc}&cyc
  cs[len(e)]+=1
  if len(e)==2:
   assert len(set.union(*(set(z) for z in e)))==4
   assert any(all(pts[i][d]==pts[j][d] for i,j in e) for d in range(2))
 assert cs=={2:16,4:8}
 assert 18*(14-4)==180 and 9+180//2==99 and 99**2//9**2==121
 k=0
 for deg in product(range(1,7),repeat=6):
  row,col=deg[:3],deg[3:]
  a=[6-sum(row)+2*r for r in row];b=[6-sum(col)+2*c for c in col]
  assert all(sum(a)-a[i]==12-2*r for i,r in enumerate(row))
  assert all(sum(b)-b[i]==12-2*c for i,c in enumerate(col))
  if all(a[i]+b[j]==12-row[i]-col[j] for i,j in product(range(3),repeat=2)):
   assert len(set(row))==len(set(col))==1;k+=1
 assert k==36
 print('PASS: 24 corner permutations (16 two-edge, 8 four-edge); 180 budget; G<=121; 36 parallel-regular equality inventories.')
if __name__=='__main__':main()
