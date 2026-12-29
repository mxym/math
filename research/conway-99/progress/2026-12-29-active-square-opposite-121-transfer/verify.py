def main():
 assert 26+21-2*13==21 and 26-13==13
 assert [21+23-2*(7*x+2)for x in (2,3)]==[12,-2]
 assert [21+23+2*(7*x+2)for x in (-2,-3)]==[20,6]
 assert 2*11==22 and (7+4)+4==15 and 15-2==13
 W=(1,0,1,0)
 # (p,z,q,i); normalized Y sees minus at q, its reflection sees minus at i.
 Y=(1,1,-1,0); Yr=(1,1,0,-1)
 assert tuple(v-w for v,w in zip(W,Y))==(0,-1,2,0)
 assert tuple(v-w for v,w in zip(W,Yr))==(0,-1,1,1)
 assert 12+12==24!=4*12
 print('PASS: normalized 2 / transport 13, actual opposite positive edge, 24 versus 48.')
if __name__=='__main__':main()
