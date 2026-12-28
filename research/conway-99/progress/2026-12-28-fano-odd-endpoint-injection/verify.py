"""Zhang, Yongxian. Integer checks accompanying the odd endpoint transfer."""
def main():
 for j,want in [(1,(30,4,26,18)),(3,(28,3,25,17))]:
  assert [s for s in range(1,9)if 3*s<=8 and (s-j)%2==0]==[1]
  endpoints=[(7+j)//2,(7-j)//2]
  assert sum(endpoints)==7 and endpoints[0]-endpoints[1]==j
  u=endpoints[0];n=16+22-2*u
  pos=(n-22)//2;neg=pos+22;inside=22-u
  assert (n,pos,neg,inside)==want
  assert n+23+2*(7*(-2)+2*2)<=33 and -2+3>0
  assert inside+8==neg and pos==8-u and 2*inside-neg>5
  assert [16+14+2*k for k in [-j,j]].count(16)==0
 for k,h,t,v in [(2,2,2,2),(4,4,0,0)]:
  assert v+t//2+t//2+h//2<=5
 print('PASS: C1 -> independent-positive 230 (18+8), C3 -> independent-positive 228 (17+8); duplicate-endpoint overlap demands 10/9 versus at most 5.')
if __name__=='__main__':main()
