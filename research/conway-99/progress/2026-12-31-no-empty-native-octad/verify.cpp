// Empty native octads.  Zhang, Yongxian.
// Build: c++ -O3 -std=c++17 verify.cpp -o verify && ./verify
#include <algorithm>
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <vector>
using namespace std;

using Mask = uint64_t;                    // bit set of partitions, not labels
using Stats = array<long long,7>;
constexpr Mask bit(int i){ return Mask(1)<<i; }
int pop(Mask t){ return __builtin_popcountll(t); }
int first(Mask t){ return __builtin_ctzll(t); }  // called only on nonempty t
void require(bool valid){
    if(!valid){ cerr<<"failed check\n"; exit(1); }
}

int side[35], id[256], L[256];            // side without label 7; L on label pairs
Mask odd[35], universe = bit(35)-1;
vector<array<int,35>> stabilizer;
Stats totals;
int k,u;

void initialize(){
    int n=0;
    for(int x=1;x<128;++x) if(pop(x)==4){
        side[n]=x;
        id[x]=id[x^255]=n++;
    }
    require(n==35 && side[0]==15);
    for(int i=0;i<35;++i) for(int j=0;j<35;++j)
        if(pop(side[i]&side[j])%2) odd[i]|=bit(j);
    array<int,8> pi{0,1,2,3,4,5,6,7};
    do{
        if(pi[0]/4!=pi[1]/4 || pi[0]/4!=pi[2]/4 || pi[0]/4!=pi[3]/4) continue;
        array<int,35> action{};
        for(int i=0;i<35;++i){
            int y=0;
            for(int j=0;j<8;++j) if(side[i]>>j&1) y|=1<<pi[j];
            action[i]=id[y];
        }
        stabilizer.push_back(action);
    }while(next_permutation(pi.begin(),pi.end()));
    require(stabilizer.size()==1152);
}

bool has_balanced_orientation(Mask U){
    vector<int> v;
    for(Mask s=U;s;s&=s-1) v.push_back(side[first(s)]);
    // Complementing all sides preserves balance, so fix the last one.
    for(int f=0;f<(1<<(u-1));++f){
        int cover[8]={};
        for(int i=0;i<u;++i) for(int j=0;j<8;++j)
            cover[j]+=((v[i]>>j)^(f>>i))&1;
        if(all_of(cover,cover+8,[](int x){return x==u/2;})) return true;
    }
    return false;
}

int separate(Mask S,int pair){
    int r=0;
    for(;S;S&=S-1) r+=(pop(pair&side[first(S)])==1);
    return r;
}

bool regular_possible(int m,int required){
    int x=m&-m; m^=x;
    int y=m&-m; m^=y;
    int z=m&-m, w=m^z;
    return min(L[x|y],L[z|w])+min(L[x|z],L[y|w])+min(L[x|w],L[y|z])>=required;
}

// Count distinct physical two-sites with mark contained in m.
int supply(int m){
    int total=0;
    for(int s=m;s;s&=s-1)
        for(int t=s&(s-1);t;t&=t-1) total+=L[(s&-s)|(t&-t)];
    return total;
}

void check(Mask P,Mask U){
    ++totals[2];
    require(pop(P)==k && pop(U)==u && !(P&U));
    for(Mask s=P|U;s;s&=s-1){
        int i=first(s), a=pop(odd[i]&P), b=pop(odd[i]&U);
        require(b%2==0);
        if(P&bit(i)){ if(3*a+2*b>12) return; }
        else if(2*a+b>8) return;
    }
    int zeros=0,total=0;
    for(int i=0;i<8;++i) for(int j=0;j<i;++j){
        int p=(1<<i)|(1<<j), D=separate(P,p), E=separate(U,p);
        require(E%2==0);
        int l=L[p]=6-(k-D)-(u-E)/2;
        int q=4-4*l+D;
        if(l<0 || l>3 || q<0 || q>k-2) return;
        if(!l) ++zeros;
        total+=l;
    }
    require(total==36);
    if(zeros>k-7) return;
    ++totals[3];
    vector<int> omitted;
    for(Mask s=P;s;s&=s-1){
        int x=side[first(s)];
        if(!regular_possible(x,3) || !regular_possible(x^255,3)) return;
        omitted.push_back(x);
        omitted.push_back(x^255);
    }
    ++totals[4];
    for(Mask s=U;s;s&=s-1){
        int x=side[first(s)];
        if(!regular_possible(x,4) && !regular_possible(x^255,4)) return;
    }
    ++totals[5];
    int conflicts=0;
    for(int i=0;i<2*k;++i) for(int j=0;j<i;++j){
        int x=omitted[i], y=omitted[j];
        int skips=(supply(x)-6)+(supply(y)-6);
        if(supply(x&y)>2+skips) ++conflicts;
    }
    cout<<"last "<<k<<" "<<P<<" "<<U<<" conflicts "<<conflicts<<"\n";
    if(!conflicts) ++totals[6];
}

void add_pairs(Mask P,Mask U,Mask available,int remaining){
    if(!remaining){ check(P,U); return; }
    while(pop(available)>=remaining){
        int j=first(available);
        available&=available-1;
        Mask next=P|bit(j);
        if(3*pop(odd[j]&P)+2*pop(odd[j]&U)>12) continue;
        bool ok=true;
        // Only the odd neighbors of the new partition change degree.
        for(Mask s=odd[j]&(P|U);s;s&=s-1){
            int i=first(s), a=pop(odd[i]&next), b=pop(odd[i]&U);
            if((P&bit(i)) ? 3*a+2*b>12 : 2*a+b>8){ ok=false; break; }
        }
        if(ok) add_pairs(next,U,available,remaining-1);
    }
}

void add_singles(Mask U,Mask available,int remaining,int parity){
    if(!remaining){
        if(parity) return;
        ++totals[0];
        for(const auto &pi:stabilizer){
            Mask V=0;
            for(Mask t=U;t;t&=t-1) V|=bit(pi[first(t)]);
            if(V<U) return;
        }
        if(!has_balanced_orientation(U)) return;
        ++totals[1];
        Mask V=universe^U;
        for(Mask s=V;s;s&=s-1){
            int i=first(s);
            if(pop(odd[i]&U)>6) V^=bit(i);
        }
        add_pairs(0,U,V,k);
        return;
    }
    while(pop(available)>=remaining){
        int i=first(available);
        available&=available-1;
        add_singles(U|bit(i),available,remaining-1,parity^side[i]);
    }
}

int main(){
    initialize();
    const Stats expected[3]={{83808,101,10,10,10,0,0},
                             {4368,7,5,5,2,2,0},
                             {96,1,18,18,2,2,0}};
    for(k=7;k<=9;++k){
        u=22-2*k;
        totals.fill(0);
        add_singles(bit(0),universe^bit(0),u-1,15);
        cout<<"k="<<k;
        for(auto v:totals) cout<<" "<<v;
        cout<<'\n';
        require(totals==expected[k-7] && totals.back()==0);
    }
    cout<<"PASS: no empty native octad\n";
}
