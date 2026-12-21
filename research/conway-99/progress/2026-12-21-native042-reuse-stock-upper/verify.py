import json, sys
from fractions import Fraction as Q

with open(sys.argv[1]) as _f:
    data = json.load(_f)

assert len(data["basis"]) == 21 and data["basis"][0] == "_o"
v = {k: tuple(Q(x) for x in a) + (Q(0),) for k, a in data["v"].items()}
assert all(len(a) == 22 for a in v.values())
ordinary_rows = set(data["i"])
one = (Q(1),) + (Q(0),)*21
E = (Q(0),)*21 + (Q(1),)

def lin(*terms):
    return tuple(sum(Q(c)*u[i] for c, u in terms) for i in range(22))

T = lin((1,v["C123"]),(-99,one))
I = lin((1,v["C028"]),(-12,T),(2,E))
F = lin((1,v["C042"]),(-152,T),(-Q(314,3),I),(-10214,one))

extra = {
    "N14_cap": lin((4,one),(-1,v["G014"])),
    "I_floor": lin((1,I),(-790,one)),
    "I_cap": lin((1522,one),(-1,I)),
    "E_lower": E,
    "G123cap": lin((805,one),(-1,v["G123"])),
}
absent = ("U018","U024","U026","U121","U228","U230")

cap_F = {
    "compat(-4, 46, 2)": "2227382800/30331",
    "compat(-1, 23, -1)": "91941224/1857",
    "nonneg('W', (-3, 33, 0))": "635314336/333641",
    "nonneg('W', (-3, 35, 1))": "191341985832/34547009",
    "nonneg('W', (-2, 32, 0))": "1015885320/2032177",
    "nonneg('W', (0, 22, -1))": "8822340960/333641",
    "nonneg('C', (-4, 46, -1))": "2074423488/212317",
    "nonneg('C', (-4, 46, 1))": "33719904/212317",
    "nonneg('C', (-2, 22, 0))": "149156610/47663",
    "C14neg": "22440356/5571",
    "N14_cap": "205547984/3002769",
    "I_floor": "21754/6809",
    "E_lower": "4145528/20427",
}
eq_F = ("-3185369480/333641", "-134739296/1000923",
        "-797244080/1000923", "-3660393232/1000923",
        "4682757448/1000923", "-559811152/333641")

cap_T = {
    "compat(-4, 46, 2)": "8514/53",
    "compat(-2, 22, 0)": "227040/18179",
    "('u', (0, 16))": "67252/7791",
    "nonneg('W', (-3, 33, 0))": "3440/2597",
    "nonneg('W', (-3, 35, 1))": "28380/6307",
    "nonneg('W', (-2, 32, -1))": "31218/2597",
    "nonneg('W', (0, 14, -1))": "502326/18179",
    "nonneg('C', (-4, 46, -1))": "1188/53",
    "nonneg('C', (-2, 22, 0))": "68280/18179",
    "C14neg": "284/53",
    "G123cap": "6/2597",
    "I_cap": "1/318",
    "E_lower": "1/159",
}
eq_T = ("-61748/7791", "-2580/2597", "-3182/7791", "-6364/7791",
        "-8170/7791", "-5848/7791")

def check(coeffs, signed, bound, objective):
    assert len(coeffs) == 13 and all(Q(c) > 0 for c in coeffs.values())
    assert set(coeffs) <= ordinary_rows | set(extra)
    terms = [(c, extra[k] if k in extra else v[k])
             for k,c in coeffs.items()]
    terms += [(c,v[k]) for k,c in zip(absent,signed)]
    assert lin(*terms) == lin((bound,one),(-1,objective))
    return Q(bound)

f = check(cap_F,eq_F,"116914372502/3002769",F)
t = check(cap_T,eq_T,"639046/7791",T)
assert int(f)//2 == 19467 and 57*(int(f)//2) == 1109619
assert int(t) == 82
print("exact eligible-stock and 123 certificates:", f, t)
