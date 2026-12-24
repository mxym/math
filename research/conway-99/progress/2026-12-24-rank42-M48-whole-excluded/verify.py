"""Small rational companion to the whole 48-host contradiction. Python standard library only."""
from fractions import Fraction as Q

def trial(W,Y,t):
 M=48;F=W-99
 n=[F,(W+Y+t-1)/2,(3*W+Y+5*t-6*M+275)/4,313-6*M-Y,M-(95+Y+t)/2,Y,t]
 z=[x/w for x,w in zip(n,[2,8,4,2,12,6,12])]
 b=[-4,2,2,1,0,0,3]
 q=sum(zz*(int(i==0)+Q(3,14)*x)**2 for i,(zz,x) in enumerate(zip(z,b)))
 assert 196*q==11*W-117+Q(81,4)*t
 return q

# q is an affine expression, so its constant and three linear coefficients
# are completely checked at an affine basis (including formal signed stocks).
for W,Y,t in ((0,0,0),(1,0,0),(0,1,0),(0,0,1)):
 trial(Q(W),Q(Y),Q(t))
for T in range(568,848):
 # T-461>0, hence with 99<=W<=617, x/W is minimized at W=617.
 L=2744*(10*617+3*T-1383)**2
 U=99*617**2*(14*T-7952)
 assert L>U
print('At T=816:',2744*7235**2,99*617**2*3472,'gap',2744*7235**2-99*617**2*3472)
T=847
print('At T=847:',2744*(10*617+3*T-1383)**2-99*617**2*(14*T-7952))
assert 48*34//2==816<848
print('All 48-host Y,t inventories excluded within the selected no-Fano rank-42 palette.')
