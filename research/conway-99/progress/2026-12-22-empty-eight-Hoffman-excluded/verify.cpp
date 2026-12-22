#include <algorithm>
#include <array>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

using Option = array<int,3>;
using Count = array<long long,4>;
constexpr int full=255;
int weights(int a) {
    int n=0;
    for(;a;a&=a-1) ++n;
    return n;
}

struct Checker {
    vector<int> pairs, lines, singles;
    array<int,256> pair_id{};
    array<array<array<int,2>,3>,256> link{};
    array<array<int,12>,35> line_pairs{};
    array<bool,256> is_single{}, excluded{};
    array<int,28> frequency{};
    array<vector<Option>,256> opts;
    vector<int> picked;
    Count count{};
    int target;

    explicit Checker(int p):target(p) {
        for(int s=1;s<256;++s) {
            if(weights(s)==2) {
                pair_id[s]=pairs.size();
                pairs.push_back(s);
            }
            if(weights(s)==4 && s<full-s) lines.push_back(s);
        }
        assert(pairs.size()==28 && lines.size()==35);
        for(int s=1;s<256;++s) if(weights(s)==4) {
            int t=full-s, j=0;
            for(int q:pairs) if((q&t)==q && q<t-q)
                link[s][j++]={pair_id[q],pair_id[t-q]};
            assert(j==3);
        }
        for(int i=0;i<35;++i) {
            int j=0;
            for(int k=0;k<28;++k)
                if((pairs[k]&lines[i])==pairs[k] || !(pairs[k]&lines[i]))
                    line_pairs[i][j++]=k;
            assert(j==12);
        }
    }

    void screen() {
        ++count[0];
        for(int z:frequency) if(z<2) return;
        ++count[1];
        vector<int> labels=singles;
        for(int n:picked) {
            labels.push_back(lines[n]);
            labels.push_back(full-lines[n]);
        }
        assert(labels.size()==22);
        for(int s:labels) {
            auto& os=opts[s];
            os.clear();
            int cap[3];
            for(int i=0;i<3;++i)
                cap[i]=6-max(frequency[link[s][i][0]],frequency[link[s][i][1]]);
            int goal=is_single[s]?4:3;
            for(int a=0;a<=cap[0] && a<=goal;++a)
                for(int b=0;b<=cap[1] && a+b<=goal;++b)
                    if(goal-a-b<=cap[2]) os.push_back({a,b,goal-a-b});
            if(os.empty()) return;
        }
        ++count[2];

        bool changed=true;
        while(changed) {
            changed=false;
            for(int s:labels) for(int t:labels) if(weights(s&t)==3) {
                int W=full-(s|t); // common eligibility labels
                int ids[3], row_s[3], row_t[3], k=0;
                for(int j=0;j<28;++j) if((pairs[j]&W)==pairs[j]) {
                    ids[k]=j;
                    row_s[k]=row_t[k]=-1;
                    for(int i=0;i<3;++i) for(int z=0;z<2;++z) {
                        if(link[s][i][z]==j) row_s[k]=i;
                        if(link[t][i][z]==j) row_t[k]=i;
                    }
                    assert(row_s[k]>=0 && row_t[k]>=0);
                    ++k;
                }
                assert(k==3);
                auto& os=opts[s];
                size_t old=os.size();
                os.erase(remove_if(os.begin(),os.end(),[&](Option a) {
                    for(Option b:opts[t]) {
                        int need=0;
                        for(int i=0;i<3;++i)
                            need+=max(0,a[row_s[i]]+b[row_t[i]]+frequency[ids[i]]-6);
                        if(need<=2) return false;
                    }
                    return true;
                }),os.end());
                if(os.empty()) return;
                changed|=os.size()!=old;
            }
        }
        ++count[3];
    }

    void add(int k,int delta) {
        for(int q:line_pairs[k]) frequency[q]+=delta;
    }

    void search(int start) {
        if((int)picked.size()==target) {
            screen();
            return;
        }
        for(int k=start;k<35;++k) {
            if(excluded[lines[k]]) continue;
            bool ok=true;
            for(int j:line_pairs[k]) if(frequency[j]==6) {ok=false;break;}
            if(!ok) continue;
            add(k,1); picked.push_back(k);
            search(k+1);
            picked.pop_back(); add(k,-1);
        }
    }

    Count run() {
        if(target==11) {
            // Every set of eleven directions has a nonorthogonal pair.
            // Pin a pair with odd overlap, using complements and S8.
            int b=1;
            while(weights(lines[0]&lines[b])%2==0) ++b;
            for(int a:{0,b}) {
                picked.push_back(a); add(a,1); excluded[lines[a]]=true;
            }
        } else {
            assert(target==9);
            // Unique arrangement of four unmatched four-label blocks.
            singles={83,163,156,108};
            for(int s:singles) {
                is_single[s]=excluded[s]=excluded[full-s]=true;
                for(int j=0;j<28;++j) if((pairs[j]&s)==pairs[j]) ++frequency[j];
            }
        }
        search(0);
        return count;
    }
};

int main() {
    Count a=Checker(9).run(), b=Checker(11).run();
    for(auto [p,counts]: {pair{9,a},pair{11,b}}) {
        cout<<"p="<<p;
        for(long long n:counts) cout<<" "<<n;
        cout<<"\n";
    }
    assert((a==Count{887265,794666,2,0}));
    assert((b==Count{681669,565938,174,0}));
    cout<<"PASS: all empty eight-relation matching cases excluded\n";
}
