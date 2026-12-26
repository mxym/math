# Zhang, Yongxian. Exact checks for the displayed four cases.
def main():
 rows=[]
 for d in range(4):
  ks=[k for k in range(11) if k<=2*(10-2*d)]
  u=min(100-2*d-3*k for k in ks)
  w=min(103-3*d-3*k for k in ks)
  rows.append((d,max(ks),u,w))
 assert rows==[(0,10,70,73),(1,10,68,70),(2,10,66,67),(3,8,70,70)]
 old=[(u,v) for u in range(7) for v in range(4)
      if u+2*v==6 and 41*u+64*v<=198]
 assert old==[(0,3)]
 assert all(sum(r[3] for r in a)>198 for a in __import__('itertools').product(rows,repeat=3))
 print('PASS',rows,'3*67=201 > 198')
if __name__=='__main__':main()
