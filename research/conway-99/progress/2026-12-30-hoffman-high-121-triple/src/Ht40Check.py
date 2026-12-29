from HtMixMom import *
from collections import Counter
import hashlib
def load_all():
 out={}
 for line in open('HtTwo.out'):
  s,inf=line.split(' Info ');seq=int(s.split()[0]);rt,mi,j=map(int,inf.split());key=seq*10**5+mi*1000+j;assert key not in out;out[key]=s
 return out
def graph(line):
 w=line.split();tag,n=map(int,w[:2]);I=np.array(list(map(int,w[2:2+n])));V=np.array([[(int(s,16)>>j)&1 for j in range(n)]for s in w[2+n:]],dtype=np.int16);return tag,I,V
