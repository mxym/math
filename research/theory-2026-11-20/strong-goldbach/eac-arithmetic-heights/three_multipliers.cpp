// Finite part of ThreeMultiplierSearch.md. C++17, GMP and 64-bit unsigned long.
// The reconstructed label and the largest label need not be tested for primality.
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <limits>
#include <stdexcept>
#include <string>
#include <vector>
#include <gmpxx.h>

using Z = mpz_class;
using Word = unsigned long;
static_assert(std::numeric_limits<Word>::digits >= 64);
constexpr Word MaxH = 1000000000000UL;
Word B = MaxH;
struct Counts {
    Word bases=0, intervals=0, integral_h=0, powers=0, unresolved=0;
};
Counts totals[4];

Z power(const Z& a, Word k) {
    Z x;
    mpz_pow_ui(x.get_mpz_t(),a.get_mpz_t(),k);
    return x;
}
Z root(const Z& a, Word k) {
    Z x;
    mpz_root(x.get_mpz_t(),a.get_mpz_t(),k);
    return x;
}
bool odd(const Z& n) { return mpz_odd_p(n.get_mpz_t()); }

void test(const Z& u, const Z& v, const Z& ug, Word g) {
    if (u < 3 || v < 3 || u == v || !odd(u) || !odd(v)) return;
    Z d = ug - 1;
    if (!mpz_divisible_p(d.get_mpz_t(),v.get_mpz_t())) return;
    Z h = d / v;
    if (h <= v || h > B || odd(h)) return;
    Counts& ct = totals[std::min(g,3UL)];
    ++ct.integral_h;
    Z a = h*u + 1;
    mpz_remove(a.get_mpz_t(),a.get_mpz_t(),v.get_mpz_t());
    for (Word f = 1; f <= g; ++f) {
        Z c;
        bool exact = mpz_root(c.get_mpz_t(),a.get_mpz_t(),f);
        if (c <= u || c <= v) break;
        if (!exact) continue;
        ++ct.powers;
        Z r = h*c + 1;
        mpz_remove(r.get_mpz_t(),r.get_mpz_t(),u.get_mpz_t());
        mpz_remove(r.get_mpz_t(),r.get_mpz_t(),v.get_mpz_t());
        if (r == 1) {
            std::cout << "unresolved h " << h << " u " << u << " v " << v
                      << " c " << c << " g " << g << " f " << f << '\n';
            ++ct.unresolved;
        }
    }
}

void small_v(Word p) {
    Z v=p;
    if (p<=2000000 && v<B) {
        ++totals[1].bases;
        Z lim=power(B*v+1,3);
        for (Z t=power(v,7); t<lim; t*=v) {
            ++totals[1].intervals;
            Z u=root(t,3)+1;
            test(u,v,u,1);
        }
    }
    if (v>=B || p>3000000) return;
    ++totals[2].bases;
    Z bound=B*v+1;
    for (Word n=1; n<=7; ++n) {
        Z lim=4*power(bound,n);
        for (Z t=v*v; t*t<=lim; t*=v) {
            ++totals[2].intervals;
            Z u=root(t,n);
            // Only one of two successive integers is odd.
            if (!odd(u)) ++u;
            test(u,v,u*u,2);
        }
    }
}

void interval(const Z& u, const Z& ug, Word g, const Z& un, Word m) {
    ++totals[3].intervals;
    Z v=root(un,m);
    if (!odd(v)) ++v;
    test(u,v,ug,g);
}

void large_g(Word p, const Z& limit) {
    Z u=p, ug=power(u,3);
    if (ug>limit) return;
    ++totals[3].bases;
    if (p>1000000) {
        // Here g=3, u<v, i=0. The two possible n are 7 and 10.
        for (Word n : {7UL,10UL}) {
            Z un=power(u,n);
            for (Word m=(n==7?4:7); m<n; ++m) interval(u,ug,3,un,m);
        }
        return;
    }
    for (Word g=3; ug<=limit; ++g,ug*=u) {
        // Keep the least possible m for each positive n.
        std::vector<Word> start(g*(g+1)+2,0);
        for (Word f=1; f<=g; ++f) {
            for (Word n=g*(f+1)+1; ; n-=f) {
                if (start[n]==0) start[n]=f+1;
                if (n<=f) break;
            }
        }
        Z lo=(ug-1)/B-1;
        if (lo<2) lo=2;
        for (Word n=1; n<start.size(); ++n) {
            if (!start[n]) continue;
            Z un=power(u,n);
            Z t=power(lo,start[n]);
            for (Word m=start[n]; t<un; ++m,t*=lo) {
                if (m==n) continue;
                interval(u,ug,g,un,m);
            }
        }
    }
}

int main(int argc, char** argv) {
    if (argc>1) B=std::stoul(argv[1]);
    if (B<4 || B>MaxH) throw std::runtime_error("4 <= B <= 10^12 required");
    Z bound=Z(B)*B;
    Word last=std::max(root(bound,3).get_ui(),std::min(B,3000000UL));
    std::vector<bool> composite(last+1);
    for (Word p=3; p<=last; p+=2) {
        if (composite[p]) continue;
        for (Word m=p*p; m<=last; m+=2*p) composite[m]=true;
        small_v(p);
        large_g(p,bound);
    }
    std::cout << "h <= " << B << "\n";
    for (Word b=1; b<=3; ++b) {
        const auto& t=totals[b];
        std::cout << (b==3 ? "g >= " : "g = ") << b << " bases " << t.bases
                  << " intervals " << t.intervals << " integral_h " << t.integral_h
                  << " powers " << t.powers << " unresolved " << t.unresolved << '\n';
    }
    return totals[1].unresolved || totals[2].unresolved || totals[3].unresolved;
}
