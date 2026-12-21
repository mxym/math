// clang++ -O3 -std=c++17 check_centered_marks.cpp -o /tmp/check_marks && /tmp/check_marks
// Integer certificate for CenteredMarks.md. Only accepted boxes are needed.
#include <algorithm>
#include <cassert>
#include <cstdio>
#include <cstdint>

using wide = unsigned __int128;
using u64 = std::uint64_t;
constexpr wide scale = wide(1000000000000ULL)*1000000000000ULL;
constexpr wide unit = scale/1000000000000ULL;

struct Boxes {
    const int r, d, p;
    int x[6]{}, reach[601]{};
    wide mass_upper = 0, gain_lower = 0;
    int active = 0;

    // Try all partitions into three labelled groups. The range covered
    // by a partition is open at both ends in v, on the scale 46*d.
    void partition(int i, int a, int b, int total) {
        if (3*a >= d || 3*b > 2*d-2*total-d/5) return;
        if (i <= r) {
            partition(i+1, a, b, total);
            partition(i+1, a+x[i], b, total);
            partition(i+1, a, b+x[i], total);
            return;
        }
        int c = total-a-b;
        int right = std::min({23*(d-b-2*c),
            46*(2*d-a-5*b-2*c)-10*d-(8*d+99)/100,
            32*(2*d-a-5*b-2*c)-14*(c-b)});
        reach[a] = std::max(reach[a], right);
    }

    bool covers(int q, int sum) {
        std::fill(reach, reach+d/3+1, 0);
        x[r] = q;
        partition(0, 0, 0, sum+q);
        int top = reach[0];
        for (int a=1; 3*a <= d; ++a) {
            if (top <= 46*a) return false;
            top = std::max(top, reach[a]);
        }
        return 3*top > 46*d;
    }

    void insert(int sum, u64 lower_den, u64 upper_den) {
        // A positive Jensen bound requires q > (d+r-2*sum)/2.
        int floor = (d+r-2*sum)/2;
        if (floor >= p) return;
        int q = p;
        if (!covers(q, sum)) {
            int lo = floor, hi = p;
            while (hi > lo+1) {
                int mid = (lo+hi)/2;
                if (covers(mid, sum)) lo=mid;
                else hi=mid;
            }
            if (lo == floor) return;
            q = lo; // every retained q was tested
        }
        ++active;
        mass_upper += (scale+upper_den-1)/upper_den;
        gain_lower += scale*(2*(sum+q)-d-r)/(wide(2*d)*lower_den);
    }

    void enumerate(int i, int first, int sum, int repeats, u64 ld, u64 ud) {
        if (i == r) return insert(sum, ld, ud);
        int last = std::min((d/2-sum)/(r-i), 34*d/100);
        if (last < first) return;
        if (i+1 == r) first = std::max(first, d/2-p-sum);
        for (int h=first; h<=last; ++h) {
            int count = i && h == x[i-1] ? repeats+1 : 1;
            x[i] = h;
            enumerate(i+1, h, sum+h, count, ld*h*count, ud*(h-1)*count);
        }
    }

    void run() {
        assert(p*100 == 6*d && d%2 == 0 && d<=1800 && 3<=r && r<=5);
        enumerate(0, p+1, 0, 0, 1, 1);
        std::printf("r=%d d=%d boxes=%d 10^12 m >= %llu 10^12 nu <= %llu\n",
          r, d, active, (unsigned long long)(gain_lower/unit),
          (unsigned long long)((mass_upper+unit-1)/unit));
        std::fflush(stdout);
    }
};

int main() {
    Boxes three{3,1800,108}, four{4,1000,60}, five{5,500,30};
    three.run();
    four.run();
    five.run();
    wide odd = three.gain_lower + five.gain_lower;
    wide even = four.gain_lower;
    assert(odd >= 1000*scale/1000000 && even >= 842*scale/1000000);
    assert(three.mass_upper + five.mass_upper <= 60*scale/1000);
    assert(four.mass_upper <= 34*scale/1000);
    // m' >= (1000/1034 + 842/1060)/1000,  (1+2m')/(1-2m') > 1.007.
    static_assert(4014LL*(1000*1060+842*1034) > 7000LL*1034*1060);
}
