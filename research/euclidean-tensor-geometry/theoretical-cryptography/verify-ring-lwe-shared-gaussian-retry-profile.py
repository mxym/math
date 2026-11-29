#!/usr/bin/env python3
"""Numerical cross-checks of abstract Gaussian profiles only (SciPy required)."""
from itertools import product
from math import exp, expm1, gamma, log, pi, sqrt
from scipy.integrate import quad
from scipy.special import gammaln, logsumexp
import numpy as np
from scipy.stats import chi2, ncx2, norm


def tail_ratio(beta, B, success):
    rho = 0.5
    s = sqrt(1-rho*rho)
    d = s/(rho*B)
    x = (-beta if success else beta)/d
    k = exp(-norm.logsf(B))
    logtail = norm.logcdf(x) if success else norm.logsf(x)

    def f(z):
        lp = k*norm.logcdf(B + z/B)
        factor = -expm1(lp) if success else exp(lp)
        return factor * exp(norm.logpdf(x+d*z) - logtail) * d

    out = quad(f, -100, 150, epsabs=2e-10, limit=200)[0]
    target = gamma(1-beta if success else 1+beta)
    return out/target


def reciprocal_ratio(rho, A):
    s = sqrt(1-rho*rho)
    D = 1-2*rho*rho
    center = rho*A/D
    width = s/sqrt(D)
    logtarget = log(sqrt(2*pi)*A*s*s/D**1.5) + A*A/(2*D)

    def f(z):
        x = center + width*z
        v = (A+rho*x)/s
        return exp(norm.logpdf(x) - norm.logsf(v) - logtarget) * width
    return quad(f, -12, 12, epsabs=2e-11)[0]


def q_chi(n, z):
    return chi2.isf(norm.sf(z), n) if z > 0 else chi2.ppf(norm.cdf(z), n)


def copula_logratio(n, rho, x, y):
    u = q_chi(n, x)
    v = q_chi(n, y)
    s2 = 1-rho*rho
    # Positive Poisson mixture avoids numerical underflow in ncx2.logpdf.
    t = v/s2
    lm = rho*rho*u/(2*s2)
    j = np.arange(int(lm+20*sqrt(lm+1)+201), dtype=float)
    shapes = n/2 + j
    logs = (-lm + j*log(lm) - gammaln(j+1) + (shapes-1)*log(t)
            - t/2 - shapes*log(2) - gammaln(shapes))
    log_kernel = logsumexp(logs) - log(s2)
    tau = rho*rho
    log_gp = -(y-tau*x)**2/(2*(1-tau*tau))-log(2*pi*(1-tau*tau))/2
    log_gp += -x*x/2-log(2*pi)/2
    return log_kernel-chi2.logpdf(v,n)+norm.logpdf(x)+norm.logpdf(y)-log_gp


def retry_probability(k, p, success):
    p = max(0, min(1, p))
    if p == 1:
        return float(success)
    if p == 0:
        return float(not success)
    from math import log1p
    z = k*log1p(-p)
    return -expm1(z) if success else exp(z)


def comparison(n, rho, k, specified, wrong=False):
    # Each (lo,hi,w) gives score w on a band of the Gaussian-quantile coordinate.
    # Pulling it back through the chi-square CDF preserves its mean exactly.
    s2 = 1-rho*rho
    tau = rho if wrong else rho*rho
    ss = sqrt(1-tau*tau)
    thresholds = [(q_chi(n,lo),q_chi(n,hi),w) for lo,hi,w in specified]

    def radial(x):
        u = q_chi(n,x)
        lam = rho*rho*u/s2
        return sum(w*(ncx2.cdf(hi/s2,n,lam)-ncx2.cdf(lo/s2,n,lam))
                   for lo,hi,w in thresholds)

    def scalar(x):
        return sum(w*(norm.cdf((hi-tau*x)/ss)-norm.cdf((lo-tau*x)/ss))
                   for lo,hi,w in specified)

    ans = []
    for v in (radial,scalar):
        row = []
        for yes in (False,True):
            f = lambda x: norm.pdf(x)*retry_probability(k,v(x),yes)
            row.append(quad(f,-10,10,epsabs=8e-11,limit=200)[0])
        assert abs(sum(row)-1)<2e-9, row
        ans.append(row)
    return [x/y for x,y in zip(ans[0],ans[1])]


def main():
    rows=0
    for beta,success in product((.25,.5,.7),(False,True)):
        fine = tail_ratio(beta,32,success)
        coarse = tail_ratio(beta,8,success)
        assert abs(fine-1)<.035 and abs(fine-1)<abs(coarse-1), (beta,success,coarse,fine)
        rows+=2
    print("gamma-prefactor quadratures:",rows)

    rows=0
    for r in (0.,.3,.55,.67):
        coarse=reciprocal_ratio(r,4)
        fine=reciprocal_ratio(r,20)
        assert abs(fine-1)<.004 and abs(fine-1)<abs(coarse-1), (r,coarse,fine)
        rows+=2
    print("reciprocal saddle quadratures:",rows)

    grid=(-2.5,-1.,0.,1.,2.5)
    rows=0
    for r in (.2,.55,.75):
        errs=[max(abs(copula_logratio(n,r,x,y)) for x,y in product(grid,repeat=2))
              for n in (128,1024,8192)]
        assert errs[0]>errs[1]>errs[2] and errs[2]<.049, (r,errs)
        rows+=75
    print("density-ratio evaluations (positive Poisson mixture):",rows)

    rows=0
    for r in (.4,.72):
        for n in (128,512,4096):
            nu=n**(-.35)
            kk=round(n**.63)
            # Start below -10: omitted Gaussian tail is under 8e-24.
            low=[(-11.,norm.ppf(nu),1.)]
            bands=[(-2.4,-1.7,1.),(-.4,-.2,1./3.),(.6,1.1,1.)]
            a=comparison(n,r,kk,low)
            b=comparison(n,r,max(3, round(n**.31)),bands)
            cap=.1 if n<4096 else .035
            assert max(abs(x-1) for x in a+b)<cap, (r,n,a,b)
            rows+=4
    low=[(-11.,norm.ppf(.06),1.)]
    right=comparison(4096,.72,80,low)
    wrong=comparison(4096,.72,80,low,True)
    assert abs(right[0]-1)<.04 and abs(wrong[0]-1)>.1, (right,wrong)
    print("shared-score radial/comparison quadratures:",rows+4)
    print("PASS")

if __name__ == "__main__":
    main()
