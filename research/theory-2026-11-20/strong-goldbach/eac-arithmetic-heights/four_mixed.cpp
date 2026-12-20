// Necessary-condition search for four-label all-mixed components.
// Build with clang++ -std=c++17 -O3 four_mixed.cpp -o /tmp/four_mixed
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using U = unsigned __int128;
using Small = std::uint32_t;
using Count = std::uint64_t;

std::string dec(U n) {
    if (!n) return "0";
    std::string out;
    for (; n; n /= 10) out.push_back(char('0'+n%10));
    std::reverse(out.begin(), out.end());
    return out;
}

struct Stats {
    Count base = 0, ab = 0, shape = 0, powers = 0, roots = 0;
    Count abc = 0, outside = 0, survivors = 0;
};

struct Search {
    U X;
    Small limit;
    std::vector<std::uint16_t> spf;
    std::vector<Small> primes;
    std::vector<U> options;
    Stats stats;

    explicit Search(U x) : X(x), limit(1) {
        // Largest z with 3 z^3 <= X. The trial limit is also at most z.
        while (3*U(limit+1)*(limit+1)*(limit+1) <= X) ++limit;
        if (limit >= 700000000) throw std::runtime_error("sieve range");
        primes.reserve(limit/16);
        spf.resize(limit/2+1);
        for (Small p=3; p<=limit; p+=2) {
            if (spf[p/2]) continue;
            primes.push_back(p);
            if (Count(p)*p <= limit) {
                for (Small j=p*p; j<=limit; j+=2*p)
                    if (!spf[j/2]) spf[j/2]=static_cast<std::uint16_t>(p);
            }
        }
    }

    // For each factor of a^(t-1)-1 take all odd prime divisors <= cap.
    void collect(U n, U cap) {
        while ((n&1)==0) n/=2;
        if (n<=limit) {
            Small v=static_cast<Small>(n);
            while (v>1) {
                Small p=spf[v/2] ? spf[v/2] : v;
                if (p<=cap) options.push_back(p);
                do { v/=p; } while (v%p==0);
            }
            return;
        }
        for (Small p : primes) {
            if (p>cap || Count(p)*p>n) break;
            if (n%p==0) {
                options.push_back(p);
                do { n/=p; } while (n%p==0);
            }
        }
        if (n>1 && n<=cap) options.push_back(n);
    }

    // Use the exact integer cutoff before each multiplication.
    U power(U base, unsigned exponent) const {
        U value=1;
        if (!base) return 0;
        const U cutoff=X/base;
        for (unsigned i=0; i<exponent; ++i) {
            if (value>cutoff) return X+1;
            value*=base;
        }
        return value;
    }

    U root(U n, unsigned h) const {
        if (h==1 || n<2) return n;
        double guess = h==2 ? std::sqrt(double(n)) : std::pow(double(n),1.0/h);
        if (!(guess>=1 && guess<=4e13)) throw std::runtime_error("root range");
        U u=U(guess);
        while (power(u,h)>n) --u;
        while (power(u+1,h)<=n) ++u;
        return u;
    }

    void fourth(U N, U a, U b, U c) {
        ++stats.abc;
        U T=N-a;
        if (T%b) return;
        do { T/=b; } while (T%b==0);
        for (unsigned f=1; ; ++f) {
            U d=root(T,f);
            if (d<=c) break;
            if (f>1 && power(d,f)!=T) continue;
            ++stats.outside;
            U row=N-d;
            unsigned support=0;
            for (U p : {a,b,c}) {
                if (row%p) continue;
                ++support;
                do { row/=p; } while (row%p==0);
            }
            if (row==1 && support>=2) {
                ++stats.survivors;
                std::cout<<"candidate N="<<dec(N)<<" a="<<dec(a)<<" b="<<dec(b)
                         <<" c="<<dec(c)<<" d="<<dec(d)<<'\n';
            }
        }
    }

    void examine(U a, U b, unsigned t, U at) {
        ++stats.ab;
        U cmin=a+b+a*b;
        U ag=at;
        U lower=at;
        for (unsigned h=1; h<t; ++h) {
            ag/=a;
            // lower = a^(t-h)*cmin^h. Stop once it exceeds X.
            U part=lower/a;
            if (cmin>X/part) break;
            lower=part*cmin;
            ++stats.shape;
            U lowV=lower-cmin+b;
            for (U ai=a; ai<=X/b; ) {
                for (U V=ai*b; ; ) {
                    if (V>=lowV) {
                        ++stats.powers;
                        U c;
                        if (h==1) {
                            if ((V-b)%(ag-1)) goto advance;
                            c=(V-b)/(ag-1);
                        } else {
                            c=root((V-b)/ag,h)+1;
                        }
                        if (c<cmin || c>X-V || c%2==0 || (c-a-b)%(a*b)) goto advance;
                        ++stats.roots;
                        if (h>1 && ((V+c-b)%ag || power(c,h)!=(V+c-b)/ag)) goto advance;
                        fourth(V+c,a,b,c);
                    }
                    advance:
                    if (V>X/b) break;
                    V*=b;
                }
                if (ai>X/a) break;
                ai*=a;
            }
        }
    }

    void run() {
        for (Small p : primes) {
            U a=p, at=a*a*a;
            for (unsigned t=3; at<=X/3; ++t) {
                ++stats.base;
                U cap=X/at;
                options.clear();
                collect(a-1,cap);
                collect((at/a-1)/(a-1),cap);
                std::sort(options.begin(),options.end());
                options.erase(std::unique(options.begin(),options.end()),options.end());
                for (U b : options) {
                    if (b==a || (at/a-1)%b) throw std::runtime_error("divisor");
                    examine(a,b,t,at);
                }
                if (at>X/a) break;
                at*=a;
            }
        }
        std::cout<<"X="<<dec(X)<<" limit="<<limit<<" primes="<<primes.size()
                 <<" base="<<stats.base<<" ab="<<stats.ab<<" shape="<<stats.shape
                 <<" powers="<<stats.powers<<" roots="<<stats.roots
                 <<" abc="<<stats.abc<<" outside="<<stats.outside
                 <<" survivors="<<stats.survivors<<std::endl;
    }
};

int main(int argc, char** argv) {
    int digits = argc==2 ? std::stoi(argv[1]) : 27;
    if (digits<4 || digits>27) return 2;
    U X=1;
    for (int i=0; i<digits; ++i) X*=10;
    Search(X).run();
}
