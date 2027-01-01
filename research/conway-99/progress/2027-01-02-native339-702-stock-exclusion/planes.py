from fractions import Fraction as F
from math import lcm
planes=[tuple(map(F,s.split()))for s in ['1691969/35231 -7005/10066 321/719 -12331/35231 96/719 0',
'2249/49 -241/98 -5 -185/49 1 0',
'-135350/2793 1871/5586 -89/57 -327/931 5/114 0',
'-2572/5831 1871/5831 -178/119 -1962/5831 5/119 114/119']]
# homogenous numerator and denominator for exact ceiling of the four right-hand sides
def scaled(p):
 den=lcm(*(x.denominator for x in p));return den,[int(den*x)for x in p]
rows=[scaled(p)for p in planes]
def price(j,Fano,U,N,Delta,I=48):
 den,p=rows[j];z=p[0]+p[1]*(2*Fano-2)+p[2]*(U-323)+p[3]*(N-702)+p[4]*(Delta-42)+p[5]*(I-48)
 return -((-z)//den)
