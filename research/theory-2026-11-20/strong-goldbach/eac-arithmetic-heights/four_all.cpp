// Four distinct prime labels, every row composite, arbitrary support sizes.
// Compile e.g. clang++ -std=c++17 -O3 four_all.cpp -o /tmp/four_all
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using Z = std::uint64_t;
using Wide = unsigned __int128;
using Small = std::uint32_t;
using Four = std::array<Z,4>;

struct AllFour {
    Z X, B;
    bool trace=false;
    std::vector<std::uint16_t> spf;
    std::vector<Small> primes, choices;
    enum Shape { SingleU, SinglePure, TwoOutside, Divisor, NoB, Close, Total };
    std::array<Z,Total> attempts{}, finalRows{}, accepted{};

    void prefix(Shape s,Z n,Z a,Z b,Z c,Z d=0) const {
        if (trace) std::cout<<"prefix "<<int(s)<<" "<<n<<" "<<a<<" "<<b
                            <<" "<<c<<" "<<d<<"\n";
    }

    explicit AllFour(Z bound) : X(bound), B(root(bound,2)) {
        if (B>100000000) throw std::runtime_error("sieve range");
        spf.resize(B/2+1);
        for (Small p=3; p<=B; p+=2) {
            if (spf[p/2]) continue;
            primes.push_back(p);
            if (Z(p)*p<=B) {
                for (Small k=p*p; k<=B; k+=2*p)
                    if (!spf[k/2]) spf[k/2]=static_cast<std::uint16_t>(p);
            }
        }
    }

    // All calls have arguments <= 3*10^16. The cap exceeds the search bound.
    static Z pw(Z x, unsigned h) {
        constexpr Z cap=40000000000000000ULL;
        Z v=1;
        for (unsigned i=0; i<h; ++i) {
            Wide y=Wide(v)*x;
            if (y>cap) return cap;
            v=static_cast<Z>(y);
        }
        return v;
    }

    static Z root(Z n, unsigned h) {
        if (h==1 || n<2) return n;
        double seed = h==2 ? std::sqrt(double(n)) : std::pow(double(n),1.0/h);
        if (!(seed>=1 && seed<=2e8)) throw std::runtime_error("root seed");
        Z x=Z(seed);
        while (pw(x,h)>n) --x;
        while (pw(x+1,h)<=n) ++x;
        return x;
    }

    bool prime(Z p) const { return p>=3 && p<=B && (p&1) && !spf[p/2]; }
    bool possible(Z p) const { return (p&1) && (p>B || prime(p)); }

    void divisors(Z n) {
        // All odd prime divisors up to B, even if n itself is larger.
        choices.clear();
        if (!n || n>X) throw std::runtime_error("divisor argument");
        while (n%2==0) n/=2;
        if (n<=B) {
            while (n>1) {
                Small p=spf[n/2] ? spf[n/2] : static_cast<Small>(n);
                choices.push_back(p);
                do { n/=p; } while (n%p==0);
            }
            return;
        }
        for (Small p:primes) {
            if (Z(p)*p>n) break;
            if (n%p==0) {
                choices.push_back(p);
                do { n/=p; } while (n%p==0);
            }
        }
        if (n>1 && n<=B) choices.push_back(static_cast<Small>(n));
    }

    static Z strip(Z n, Z p) {
        while (n && n%p==0) n/=p;
        return n;
    }

    template<typename F> void powers(Z T, Z lo, F fn) const {
        for (unsigned h=1; ; ++h) {
            Z x=root(T,h);
            if (x<=lo) return;
            if ((h==1 || pw(x,h)==T) && possible(x)) fn(x);
        }
    }

    void check(Shape shape, Z N, Four labels) {
        ++finalRows[shape];
        std::sort(labels.begin(),labels.end());
        if (N>X || N%2 || 3*labels.back()>=N) return;
        unsigned edges[4]={};
        for (int i=0;i<4;++i) {
            if (!possible(labels[i]) || N%labels[i]==0) return;
            for (int j=0;j<i;++j)
                if (std::gcd(labels[i],labels[j])!=1) return;
            Z left=N-labels[i];
            int count=0;
            for (int j=0;j<4;++j) {
                while (left%labels[j]==0) {
                    ++count;
                    left/=labels[j];
                    edges[i] |= 1u<<j;
                }
            }
            if (count<2 || left!=1) return;
        }
        for (int h=0;h<4;++h)
            for (int i=0;i<4;++i)
                if (edges[i]&(1u<<h)) edges[i] |= edges[h];
        for (unsigned mask:edges) if (mask!=15) return;
        ++accepted[shape];
        std::cout<<"candidate "<<N;
        for (Z z:labels) std::cout<<" "<<z;
        std::cout<<'\n';
    }

    void last(Shape shape,Z N,Z u,Z v,Z R) {
        // u and v are the small labels. R can be either outside label.
        Z T=strip(strip(N-R,u),v);
        powers(T,std::max(u,v),[&](Z S){ check(shape,N,{u,v,R,S}); });
    }

    void small_pure() {
        for (Z v:primes) {
            Z K=v*v;
            for (unsigned e=2; K<=X; ++e) {
                // N=u+K. First, U_v contains u and one outside label.
                divisors(K/v-1);
                for (Z u:choices) {
                    if (K+u>X || std::max(u,v)*std::max(u,v)>=K+u) continue;
                    ++attempts[SingleU];
                    prefix(SingleU,K+u,u,v,0);
                    Z T=strip(K+u-v,u);
                    powers(T,std::max(u,v),[&](Z R){last(SingleU,K+u,u,v,R);});
                }
                if (e>=3) {
                    // U_v is a pure outside power.
                    for (unsigned h=2;h<e;++h) {
                        Z base=root(K,h);
                        for (Z R:{base,base+1}) {
                            ++attempts[SinglePure];
                            if (R<=v || !prime(R)) continue;
                            Z W=pw(R,h);
                            if (W+v<=K || W+v>X) continue;
                            Z u=W+v-K;
                            if (u!=v && u<R && prime(u)) {
                                prefix(SinglePure,K+u,u,v,R);
                                last(SinglePure,K+u,u,v,R);
                            }
                        }
                    }
                    // U_v contains both outside labels. U_r=u^alpha v^beta.
                    Z H=K;
                    for (unsigned beta=0;beta<e;++beta,H/=v) {
                        for (unsigned alpha=1; ; ++alpha) {
                            Z u=root(H,alpha);
                            if (u<3) break;
                            if (alpha+beta<2 || !prime(u) || u==v || K+u>X) continue;
                            ++attempts[TwoOutside];
                            Z N=K+u;
                            Z r=N-pw(u,alpha)*(K/H);
                            prefix(TwoOutside,N,u,v,r);
                            if (r<=std::max(u,v) || !prime(r)) continue;
                            if ((N-v)%r) continue;
                            Z T=strip(strip(N-v,u),r);
                            powers(T,r,[&](Z s){check(TwoOutside,N,{u,v,r,s});});
                        }
                    }
                }
                if (K>X/v) break;
                K*=v;
            }
        }
    }

    void large_d(Shape shape,Z N,Z a,Z b,Z c) {
        if (N>X || N%2 || c<=std::max(a,b) || !possible(c) || 3*c>=N) return;
        if (c%a==0 || c%b==0) return;
        prefix(shape,N,a,b,c);
        Z T=strip(N-a,b);
        powers(T,c,[&](Z d){check(shape,N,{a,b,c,d});});
    }

    void divisor_branch() {
        // j>0, and either e>0 or h=1. b divides a^(g+h-1)-1.
        for (Z a:primes) {
            Z at=a*a;
            for (unsigned t=2;at<=X;++t) {
                divisors(at/a-1);
                for (Z b:choices) {
                    Z ag=at;
                    for (unsigned h=1;h<=t;++h) {
                        ag/=a;
                        Z c0=std::max(a,b)+1;
                        if (h>1) c0=a+2*b; // e>0 in this branch
                        Z term=pw(c0,h);
                        if (term>(X-b)/ag) continue;
                        Z low=ag*term-c0+b;
                        for (Z ai=1;ai<=X/b;) {
                            for (Z V=ai*b;;) {
                                if (V>b && V>=low) {
                                    ++attempts[Divisor];
                                    Z c=0;
                                    if (h==1) {
                                        if ((V-b)%(ag-1)==0) c=(V-b)/(ag-1);
                                    } else {
                                        c=root((V-b)/ag,h)+1;
                                    }
                                    if (c>=c0 && c<=X-V && possible(c)
                                        && (h==1 || (c-a)%b==0)
                                        && (V+c-b)%ag==0 && pw(c,h)==(V+c-b)/ag)
                                        large_d(Divisor,V+c,a,b,c);
                                }
                                if (V>X/b) break;
                                V*=b;
                            }
                            if (ai>X/a) break;
                            ai*=a;
                        }
                    }
                }
                if (at>X/a) break;
                at*=a;
            }
        }
    }

    void no_b() {
        // U_c=a^i. For h>=2 invert the gap 0<a^g c^h - a^i<c.
        for (Z a:primes) {
            Z V=a*a;
            for (unsigned i=2;V<=X;++i) {
                Z ag=1;
                for (unsigned g=0;g+2<=i;++g,ag*=a) {
                    for (unsigned h=2;h<=i-g;++h) {
                        if ((i-g)%h==0) continue;
                        ++attempts[NoB];
                        Z c=root(V/ag,h)+1;
                        if (V+c>X || !possible(c)) continue;
                        Z term=pw(c,h);
                        if (term>(V+c)/ag) continue;
                        Z b=V+c-ag*term;
                        if (b<c && b!=a && prime(b)) large_d(NoB,V+c,a,b,c);
                    }
                }
                if (V>X/a) break;
                V*=a;
            }
        }
    }

    void test_close(Z a,Z b,Z c,Z d,Z N) {
        if (N>X || b>=c || a==b || !prime(a) || !prime(b)) return;
        prefix(Close,N,a,b,c,d);
        if ((N-c)%b) return;
        if (strip(strip(N-c,a),b)==1) check(Close,N,{a,b,c,d});
    }

    // e=0, h>=2 and j>0, so f>=2, c<d<=B and |d^f-W|<c.
    // a==0 here denotes g=0, when a remains to be recovered.
    void near_power(Z a,Z c,Z W) {
        for (unsigned f=2; ; ++f) {
            if (pw(c+1,f)>=W+c) break;
            Z base=root(W,f);
            for (Z d:{base,base+1}) {
                ++attempts[Close];
                if (d<=c || !prime(d)) continue;
                Z F=pw(d,f);
                if (F==W || F+c<=W || W+c<=F) continue;
                if (a) {
                    if (F+a>W) test_close(a,F+a-W,c,d,F+a);
                } else {
                    // W=c^h, hence b divides c^(h-1)-1.
                    divisors(W/c-1);
                    for (Z b:choices) {
                        if (b>=c || W+b<=F || W+b-F>=c) continue;
                        test_close(W+b-F,b,c,d,W+b);
                    }
                }
            }
        }
    }

    void close_powers() {
        for (Z c:primes) {
            if (c>X/c/c) break;
            for (Z W=c*c*c; W<=X;) {
                near_power(0,c,W);
                if (W>X/c) break;
                W*=c;
            }
        }
        for (Z a:primes) {
            if (a>X/a/a) break;
            for (Z ag=a;ag<=X/a/a;) {
                Z cap=X/ag;
                for (Z c:primes) {
                    if (c*c>cap) break;
                    if (c<=a) continue;
                    for (Z W=ag*c*c;W<=X;) {
                        near_power(a,c,W);
                        if (W>X/c) break;
                        W*=c;
                    }
                }
                if (ag>X/a) break;
                ag*=a;
            }
        }
    }

    void run() {
        small_pure();
        divisor_branch();
        no_b();
        close_powers();
        std::cout<<"X="<<X<<" sieve="<<B<<" primes="<<primes.size()<<'\n';
        const char* names[]={"single_u","single_pure","two_outside",
                             "divisor","no_b","close"};
        for (int i=0;i<Total;++i)
            std::cout<<names[i]<<" attempts="<<attempts[i]
                     <<" checked="<<finalRows[i]<<" candidates="<<accepted[i]<<'\n';
    }
};

int main(int argc,char** argv) {
    int digits=argc>1 ? std::stoi(argv[1]) : 16;
    if (digits<4 || digits>16) return 2;
    Z bound=1;
    for(int i=0;i<digits;++i) bound*=10;
    AllFour engine(bound);
    engine.trace=argc==3 && std::string(argv[2])=="--trace" && digits<=7;
    engine.run();
}
