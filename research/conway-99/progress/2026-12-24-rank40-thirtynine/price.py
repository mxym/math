import json,sys,itertools
d=int(sys.argv[1]); H={'3:1':111,'3:3':80,'3:7':58,'4:12':237,'4:13':141,'4:31':104}
if d>=3:
 rows=json.load(sys.stdin)
else:
 rows=[([0,0,0],{})] if d<2 else [(list(t),{})for t in [(1,0,0),(0,1,0),(0,0,1)]]
assert rows
R=[]
for a,h in rows:
 v=-855*d+2*sum(x*y for x,y in zip(a,[149,150,157]))-(1 if d==7 else -1)*sum(H.get(k,0)*v for k,v in h.items())
 R.append(v); assert v<=0,(d,a,h,v)
print(d,len(rows),max(R),flush=True)
if d==7:
 vals=[20*(a*a+b*b+c*c-a*b-b*c-a*c)+149*a+300*b+628*c for a in range(40)for b in range(40-a)for c in [39-a-b] if a+2*b+4*c<=84]
 assert min(vals)==13016 and 40*(13016-14*855-49*20)==2640
 print('line threshold 13016, global contradiction 2640')
