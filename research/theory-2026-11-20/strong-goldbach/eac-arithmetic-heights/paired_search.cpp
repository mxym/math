// Exhaust the eight h=2 support sets of EACBalancedCores.md.
// A prime is never rejected on the basis of a probabilistic primality label.
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>
#include <gmpxx.h>

using Count = std::uint64_t;
using Natural = mpz_class;
constexpr unsigned Trial = 997;
constexpr std::array<unsigned,8> Core{3,5,7,11,13,19,23,47};
constexpr std::array<unsigned,3> Extra{17,31,37};

struct Screen {
    unsigned prime;
    std::array<bool,Trial> excludes{};
};

struct Family {
    unsigned mask;
    Natural bound, start=1;
    std::vector<unsigned> p;
    std::vector<Screen> screens;
    std::array<Count,12> first_failure{};
    Count odd_W=0, even_centers=0, screened=0, unresolved=0;
    Natural R, exponent, residue;

    Family(unsigned variant, const Natural& limit): mask(variant), bound(limit) {
        // Small primes are innermost. Each admissible W has one exponent vector.
        p.assign(Core.begin(),Core.end());
        for (unsigned i=0;i<Extra.size();++i)
            if ((mask>>i)&1) p.push_back(Extra[i]);
        for (unsigned a:p) start*=a;
        for (unsigned a:p) {
            unsigned v=2*a+1;
            start*=v/std::gcd(v,static_cast<unsigned>(mpz_fdiv_ui(start.get_mpz_t(),v)));
        }
        if (start <= (2*Trial+1)*95) std::abort();
        for (unsigned q=3;q<=Trial;q+=2) {
            bool prime=true;
            for (unsigned j=3;j*j<=q;j+=2)
                if (q%j==0) { prime=false; break; }
            if (!prime || mpz_divisible_ui_p(start.get_mpz_t(),q)) continue;
            Screen s{};
            s.prime=q;
            for (unsigned a:p) {
                unsigned v=2*a+1;
                if (v%q) s.excludes[v%q]=true;
            }
            screens.push_back(s);
        }
    }

    void test(const Natural& W) {
        ++odd_W;
        if (mpz_tstbit(W.get_mpz_t(),1)) return;
        ++even_centers;
        for (const auto& s:screens) {
            unsigned r=mpz_fdiv_ui(W.get_mpz_t(),s.prime);
            if (s.excludes[r]) { ++screened; return; }
        }
        unsigned passed=0;
        for (unsigned a:p) {
            mpz_divexact_ui(R.get_mpz_t(),W.get_mpz_t(),2*a+1);
            R=(R-1)/2;
            for (unsigned base:{2U,3U}) {
                exponent=R-1;
                mpz_ui_pow_ui(residue.get_mpz_t(),base,1);
                mpz_powm(residue.get_mpz_t(),residue.get_mpz_t(),
                         exponent.get_mpz_t(),R.get_mpz_t());
                if (residue!=1) { ++first_failure[passed]; return; }
            }
            ++passed;
        }
        // Report any simultaneous passes without calling them prime.
        ++unresolved;
        std::cout<<"unresolved "<<mask<<" "<<W<<"\n";
    }

    void scan(unsigned length,const Natural& initial) {
        if (length==0) { test(initial); return; }
        Natural w=initial;
        while (w<=bound) {
            scan(length-1,w);
            w*=p[length-1];
        }
    }

    void run() {
        scan(p.size(),start);
        Count total=screened+unresolved;
        std::cout<<"family "<<mask<<" start "<<start<<" total "<<odd_W
                 <<" even "<<even_centers<<" trial "<<screened<<" Fermat";
        for (unsigned i=0;i<p.size();++i) {
            std::cout<<" "<<first_failure[i];
            total+=first_failure[i];
        }
        if (total!=even_centers) std::abort();
        std::cout<<" unresolved "<<unresolved<<std::endl;
    }
};

int main(int argc,char** argv) {
    int digits=argc==2 ? std::stoi(argv[1]) : 40;
    if (digits<10 || digits>50) return 2;
    Natural limit;
    mpz_ui_pow_ui(limit.get_mpz_t(),10,digits);
    std::cout<<"N <= "<<limit<<std::endl;
    for (unsigned i=0;i<8;++i) Family(i,2*limit+1).run();
}
