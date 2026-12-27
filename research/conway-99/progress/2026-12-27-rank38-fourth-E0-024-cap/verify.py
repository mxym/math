import json,base64,gzip
from fractions import Fraction as F
from math import floor

def check(R,K,so,eq,N,D,o,ar,E,J,L,C,U,g,I,Q):
    rec=json.loads(gzip.decompress(base64.b64decode('H4sIAGWWMGsC/51W22ocRxD9FbEvsmHF1LWryq9GgUAIBAImlvSg2BtbIGuDbPyQkH/P6d6LZ2JJNkErdqen63Rdzqnqv1c3qxcXF6tnp2+2H/48XZ/Q+uTZma9PPNYngs/z56v1SkUtmqtIZqRNomESxCy+ulrPrLlbwzJi/N5Zs2e2yDJ35Sr1MJ00KjLFgsudiAYOC1/f3sJERCdOGYs/XN9tX27fYDWVj6s/9l0Zk7Tx+NvtFgtND8/Xn7YfmIixWBKpSW6wVq1Mn+/w7qBQYn1SWbxqeBXGGTW1+QuhfhQ3ksaR4VXkFGUxMQU3J/ce3CGoYcQW/SBSFTjJbX4SR38nngI/l05IdCeYCZkRbWRNW7aUCV9IP9JqGrP9lcM1JUqacGYcXwlp4R1KgPrh53FdhmemVNzKuRCwmU3eEJzA4Rk89nZ8jmrNSxpibyZO+Yg7oo+cqd7TLmSqbRGw+DhBNdJ5suT5m46F9WwysX550aRXWUoq3ZgVrFJjo5hAL7XmqdTmxZAQ62wycLikF23mWlJPB4BymvuVw8SjSTG4YiBta410giysWcuuh/kZKbsQsSuTIBtSeAKKoMzmIFFV8uIE7QY4FyeARoKckYF5rSAzy7bYW52CpR146b9S2kiggTsGkEIFUZbHGKNKQwBIK5fAOQvwwKYA2aBytVxsTh7gFD4vQddy5x3qGVE9QKRCFxhfMqPQ004KXTWioFtzhiaYjNS7yTwvYHuHrkICzBGLNVjARUidwR/ExF6+KHDmjhHEjkTOhPDH9d108+LicvX+5nK1vuC16NX6cnWOBxp/ctVr4NBZHtn3fnu7+ThUOKFPjKWftVNR3I/t6Kcchjz6z9V6tRldFVU8udu8O/lw/enN+5u7d511geKipCUmQjVB/KCrs6Mt1iGIX+h28/bd5h77z1DDQ65fb+/fSgseyyTQZ6Kd5KCJgv4E+lfJPtkXaMq323t05YtTBN6/0dxFrtYnp6/wdMbjqUd85sLc4Lt1ZT5ubEdjxYTgYQtSexKORSNMR2MnFAiLGnRsgQ+g9cN17kq2AdcTQWRG3meGW+/woCS6ZhkmyJOAGkdAjC6nXWyYWcmJxgtWQn/ch5kJxeNpgrG2BVQOKHAwJCIMovxaIQ8AIUtaHejlAUgHEEqOzmfQsYHK6AmGRoquAte+A+yQsb1XZ//HLde5W2W73JuCPSieh9QoJRIP5WWzeCLzR7jhWH+yBzNvgY4PL+uJ1BtI1o6u8Qh5YLG1IC/Mpz5uCnwHlhy64hzpbnPzVe55FycovCMtpAO1YQ6gRWKG19I5+ibm+RdMfO2JhptM9GEQzn0yCIpLIK3W9yC+2t299l4eECn7JUmhK6grFpCPIR4zeL6I+4z3SseIh5YEExLNdhH3fxGX7YJ26Tv4xt7AMVzjon1t+FDu+egD5lYQxjXuSmgdT7uw4MPRhT0Q7lqCXuMYAeX2TaBGh7TsEz3+dZ9qXHc0Bbce6yp4YAD+/pF7kz+Lqqn4sPZrX8J9ab9yd/3p5vPmNVSko9kXK64rh1Fyt+XdtaApZL83Of9rc78dchHcIarnFDN7TJHPqxe90ytmw9j+z7+4Yx26rwsAAA==')))
    r=R.copy();k=K.copy()
    r.update(N3=3*o-N,L8=8*o-L);k['Ezero']=E
    good=so-{'fourFields','physicalW'}
    signed=eq-{'Dfield','Nfield','LF','Edata','saturated'}
    required={'N3':F(7255,182),'L8':F(451,26),'Ezero':-F(2227098,37037),'121all':F(223,182)}
    total=0*o
    for tag,table,allowed in [('i',r,good|{'N3','L8'}),('e',k,signed|{'Ezero'})]:
        assert len(dict(rec[tag]))==len(rec[tag])
        for label,c in rec[tag]:
            a=F(c);assert label in allowed and (tag=='e'or a>0)
            if label in required:assert required.pop(label)==a
            total+=a*table[label]
    assert not required and len(total)==221 and (len(rec['i']),len(rec['e']))==(39,26)
    assert -ar['G024']/2-total==F(rec['v'])*o==-F(2033576,91)*o
    vals=[floor(F(2033576,91)-F(7255,182)*(3-n)-F(451,26)*(2*n))for n in range(4)]
    assert vals==[22227,22232,22237,22242]
    print('PASS 39 positive/26 signed original rows; G024/2 upper values',vals)
