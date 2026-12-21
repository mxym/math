// Exact Goldbach witnesses for the finite support family specified in PairedFinite.md.
// The bound in Sorenson and Webster, Theorem 1.1, is essential to certification.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include <gmpxx.h>

using Count = std::uint64_t;
using Natural = mpz_class;
constexpr unsigned Basis[] = {2,3,5,7,11,13,17,19,23,29,31,37,41};
constexpr unsigned Support[] = {3,5,7,11,13,19,23,47,17,31,37};
constexpr unsigned Limit = 65535;
const Natural Psi13("3317044064679887385961981");

struct Goldbach {
    std::vector<unsigned> primes;
    std::ofstream certificates;
    Natural n, N, q, d, b, a, last;
    Count centers=0, beyond=0;
    unsigned largest=0;

    Goldbach(unsigned digits,const std::string& out) {
        mpz_ui_pow_ui(n.get_mpz_t(),10,digits);
        if (n>=Psi13) throw std::runtime_error("primality range");
        if (!out.empty()) {
            certificates.open(out, std::ios::binary|std::ios::trunc);
            if (!certificates) throw std::runtime_error("certificate path");
        }
        std::vector<bool> composite(Limit+1,false);
        for (unsigned p=3;p<=Limit;p+=2) {
            if (composite[p]) continue;
            primes.push_back(p);
            if (p<=Limit/p)
                for (unsigned x=p*p;x<=Limit;x+=2*p) composite[x]=true;
        }
    }

    bool prime() {
        if (q<=41 || q>=Psi13 || mpz_even_p(q.get_mpz_t()))
            throw std::runtime_error("prime test input");
        // Product of the odd primes through 47, below 2^64.
        static_assert(sizeof(unsigned long)>=8);
        if (mpz_gcd_ui(nullptr,q.get_mpz_t(),307444891294245705UL)!=1) return false;
        last=q-1;
        unsigned s=mpz_scan1(last.get_mpz_t(),0);
        d=last>>s;
        for (unsigned base:Basis) {
            b=base;
            mpz_powm(a.get_mpz_t(),b.get_mpz_t(),d.get_mpz_t(),q.get_mpz_t());
            if (a==1 || a==last) continue;
            bool pass=false;
            for (unsigned j=1;j<s;++j) {
                a=(a*a)%q;
                if (a==last) { pass=true; break; }
                if (a==1) return false;
            }
            if (!pass) return false;
        }
        return true;
    }

    void test(const Natural& W) {
        if (mpz_tstbit(W.get_mpz_t(),1)) return;
        N=(W-1)/2;
        ++centers;
        if (N>Natural("4000000000000000000")) ++beyond;
        for (unsigned p:primes) {
            q=N-p;
            if (!prime()) continue;
            if (certificates.is_open()) {
                certificates.put(static_cast<char>(p&255));
                certificates.put(static_cast<char>(p>>8));
            }
            if (p>largest) {
                largest=p;
                std::cout<<"record "<<N<<" "<<p<<" "<<q<<'\n';
            }
            return;
        }
        std::cout<<"miss "<<N<<std::endl;
        throw std::runtime_error("no small witness found");
    }

    void scan(unsigned length,const Natural& first,const Natural& top) {
        if (!length) { test(first); return; }
        for (Natural W=first;W<=top;W*=Support[length-1])
            scan(length-1,W,top);
    }

    void run() {
        Natural initial=1;
        for (unsigned i=0;i<8;++i) initial*=Support[i];
        std::cout<<"N <= "<<n<<std::endl;
        scan(11,initial,2*n+1);
        if (certificates.is_open()) {
            certificates.close();
            if (!certificates) throw std::runtime_error("write failed");
        }
        std::cout<<"centers "<<centers<<" beyond4e18 "<<beyond
                 <<" largest_small_prime "<<largest<<std::endl;
    }
};

int main(int argc,char** argv) {
    int digits=argc>=2 ? std::stoi(argv[1]) : 24;
    if (digits<10 || digits>24 || argc>3) return 2;
    Goldbach task(digits,argc==3 ? argv[2] : "");
    task.run();
}
