from itertools import combinations, product

def c2(x): return x*(x-1)//2
def req(p,msg):
    if not p: raise AssertionError(msg)
js=[]
for j in range(23):
    m=44-2*j; B=55+j
    req((j-11)*(j-15)==j*(j-1)-28*j+3*B,'second moment')
    if m and m*(m-1)-8*m>=5*m and (j-11)*(j-15)>=0: js.append(j)
req(js==list(range(12))+[15],js)
outs=[(y,(7+y+6)//3,24-(7+y)-(7+y+6)//3) for y in range(6) if (7+y+6)%3==0]
req(outs==[(2,5,10),(5,6,6)],outs)
yy=[p for p in product([2,5],repeat=4) if sum(p)==14]
req(len(yy)==6 and all(p.count(5)==2 for p in yy),'far')
four=[set(s) for s in combinations(range(6),4)]
ct=0
for T in combinations(four,3):
    if any(len(a&b)>2 for a,b in combinations(T,2)):continue
    req(all(sum(i in a for a in T)==2 for i in range(6)),T);ct+=1
req(ct==15,'complements')
Q=[]
for i,(w,v) in enumerate([(-2,1),(-1,0),(0,0),(0,-1)]):
    opts=[]
    for a,b,c in product(range(15),repeat=3):
        d=14-a-b-c
        if d<0 or a!=(0,0,2,3)[i] or -2*a-b!=-8-4*w or a-d!=-2-4*v:continue
        opts.append((a,b,c,d))
    req(len(opts)==1,opts);Q.extend(opts)
req(Q==[(0,0,8,6),(0,4,8,2),(2,4,4,4),(3,2,8,1)],Q)
sizes=(11,22,44,22)
req(all(sizes[i]*Q[i][j]==sizes[j]*Q[j][i] for i,j in product(range(4),repeat=2)),'balance')
req(all(sum(Q[i][k]*Q[k][j] for k in range(4))==12*(i==j)-Q[i][j]+2*sizes[j] for i,j in product(range(4),repeat=2)),'srg quotient')
im=[p for p in product(range(2),repeat=4) if all(not x or p[(i+1)%4]+p[(i-1)%4]<=1 for i,x in enumerate(p))]
req(max(map(sum,im))==2,'corner marks')
print('PASS moment j',js,'mother (farI,Eneg,Bneg)',outs,'labelled y',len(yy),'hole families',ct,'quotient',Q,'corner masks',len(im))
