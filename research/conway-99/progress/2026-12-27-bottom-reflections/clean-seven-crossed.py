from itertools import product
# The two private-positive stations in each source give 0,1,2 opportunities
# for each sign of double. Use the common-positive upper bound at k=5.
bins = [(a,b,s,20+a+b-s//2) for a,b in product(range(3),repeat=2)
        for s in range(26,33,2) if a+b and 20+a+b-s//2>=7]
assert len(bins)==25
same=[x for x in bins if max(x[:2])>=2 and x[2]-6>=26]
assert all(s==32 and m<=8 for a,b,s,m in same)
one=sorted(set((s,m) for a,b,s,m in bins if a+b==1))
assert one==[(26,8),(28,7)] and all({26:0,28:2}[s]+2*(m-7)<=2 for s,m in one)
opp=[]
for a,b,s,m in bins:
    if a==b==1:
        j=s//2-2; n=102-29*j+2*j*j+28-8
        opp.append((s,j,m-7,n,(n-11*(j-8))//14))
assert opp==[(26,11,2,45,0),(28,12,1,62,1),(30,13,0,83,2)]
ex=99-2*(11-1); h1=14*11-4*11; h2=12*13+2*11**2-16*13
assert (ex,h1,h2,(h2-3*h1+2*ex)//2)==(79,110,190,9)
assert 9-2==7 and 14-2*3>22-5*3
prices=[((M-18*D+5)//6,(M-7*18*D+5)//6) for M,D in ((79492,141),(72500,158))]
assert prices==[(12826,10288),(11610,8766)]
print('PASS:',len(bins),'(double-sign, distance) bins;',opp,'exterior',ex,h1,h2,'physical lower bounds',prices)
