"""Exact rank-truncated one-spike witnesses for m=30,...,49."""
from fractions import Fraction as F
from recognize import appt

# m, n, k, b in millionths, top increment in billionths
CASES = (
    (30,47,342,32800,1953663225),
    (31,47,347,32950,1951807822),
    (32,46,350,32575,1952062201),
    (33,46,374,32125,1951136949),
    (34,45,377,31750,1951507528),
    (35,45,381,31900,1949761722),
    (36,44,404,30850,1951567599),
    (37,44,409,31000,1949814259),
    (38,43,411,30550,1950707330),
    (39,43,436,30175,1949929446),
    (40,43,441,30325,1948194438),
    (41,42,443,29800,1949547508),
    (42,42,448,29875,1948155172),
    (43,43,475,30100,1944724820),
    (44,44,504,30100,1942089119),
    (45,45,534,30025,1939709914),
    (46,46,540,30475,1936077678),
    (47,47,571,30325,1933893301),
    (48,48,603,30100,1932102384),
    (49,49,607,30475,1928676830),
)

def verify():
    if [m for m,*_ in CASES]!=list(range(30,50)):
        raise ArithmeticError()
    for m,n,k,h,t in CASES:
        b,a = F(h,10**6),F(t,10**9)
        N = m*n
        T = a+(k-1)*b
        S = a*a+(k-1)*b*b
        gain = (N+2*T+S)/(N+T)**2-F(N+8,(N+2)**2)
        if not (m<=n<4*m and 1<k<m*(m-1)//2 and 0<b<a and T>2 and gain>0):
            raise ArithmeticError((m,gain))
        if not appt(m,1,b,k,upper=(a-b,)):
            raise ArithmeticError(("APPT",m))
        print(m,n,k,"scaled gain lower bound in millionths",int(10**6*N*N*gain),flush=True)
    print("PASS")


if __name__ == "__main__":
    verify()
