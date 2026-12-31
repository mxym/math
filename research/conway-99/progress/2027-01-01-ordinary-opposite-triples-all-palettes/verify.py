from itertools import combinations_with_replacement
good=[]
for a,b,c in combinations_with_replacement((1,2),3):
    sq=6+2*(a+b+c)
    products=(2+a+b,2+a+c,2+b+c)
    if sq<14: continue
    if sq==14 and any(i in (5,6) for i in products):continue
    if sq==16 and max(products)>4:continue
    good.append((a,b,c,sq,products))
assert good==[(2,2,2,18,(6,6,6))]
assert 23+11-(11*2+3)==9 and 23+11-12*2==10
print('PASS full palette: only 222, cost18, three contacts at six; inactive-mate loads 9/10')
