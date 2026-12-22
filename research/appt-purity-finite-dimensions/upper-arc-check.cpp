// Closed interval cover for the unequal upper-spike arc. C++20, 128-bit integers.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstdio>
using namespace std;
using I = int64_t;
using W = __int128_t;
constexpr I one = 10000000000LL, lim = I(1) << 59;
constexpr int N = 3;
static bool bad = false;

struct A {
    I a, b;
    A(int x = 0) : a(x * one), b(x * one) {}
    static A pair(W x, W y) {
        if (x > y || x < -lim || y > lim) {
            bad = true;
            return {};
        }
        A z;
        z.a = I(x);
        z.b = I(y);
        return z;
    }
    static A fixed(I c) { return pair(c, c); }
    I hi() const { return b; }
    I lo() const { return a; }
};
// Every interval endpoint is an integer divided by one. A failed
// arithmetic guard forces subdivision, regardless of the test result.
static A operator+(A x, A y) { return A::pair(x.a + y.a, x.b + y.b); }
static A operator-(A x, A y) { return A::pair(x.a - y.b, x.b - y.a); }
static W down(W a, W b) { return a / b - (a % b < 0); }
static W up(W a, W b) { return -down(-a, b); }
static A operator*(A x, A y) {
    W a = W(x.a) * y.a, b = W(x.a) * y.b, c = W(x.b) * y.a, d = W(x.b) * y.b;
    return A::pair(down(min({a, b, c, d}), one), up(max({a, b, c, d}), one));
}
static A operator/(A x, A y) {
    if (y.a <= 0) {
        bad = true;
        return {};
    }
    return A::pair(down(W(x.a) * one, x.a >= 0 ? y.b : y.a),
                   up(W(x.b) * one, x.b >= 0 ? y.a : y.b));
}
static A sq(A x) { return x * x; }
static I rt(I x) {
    if (x <= 0)
        return 0;
    I r = llround(sqrt(double(x) * one));
    while (W(r) * r > W(x) * one)
        --r;
    while (W(r + 1) * (r + 1) <= W(x) * one)
        ++r;
    return r;
}
static A top(I x) { return A::fixed(rt(x) + 1); }
static A root(A x) {
    if (x.a < 0)
        bad = true;
    return A::pair(rt(x.a), rt(x.b) + 1);
}
struct Box {
    I a[N], b[N];
    A operator[](int i) const { return A::pair(a[i], b[i]); }
};
static A pos(A a) { return A::fixed(max<I>(0, a.hi())); }
static A low(A a) { return A::fixed(max<I>(0, a.lo())); }
static A high(A a) { return A::fixed(a.hi()); }
static A sup(A a, A b) { return A::fixed(max(a.hi(), b.hi())); }
static constexpr I endNumerator = 26;
static A half = A::fixed(one / 2);
static A quarter = A::fixed(one / 4);
static bool edge;
struct Stats {
    long long cnt, pass[16];
    int maxdepth;
} stats;
static int test(const Box &box) {
    // The variables called X, Y and lambda in the paper are x, y and l.
    A x = box[0], y = box[1], e = edge ? A(endNumerator) / 1000 : box[2], l = edge ? box[2] : A(1);
    A z = x + half * e, h = x * y, r = x * (1 - l), d = e + r;
    A a = half - h, b = quarter + h * half + z, t = quarter + h * half - z;
    if ((a - b).hi() < 0 || (half - h - A(353) / 1000).hi() < 0 || (A(24) / 100 - d).hi() < 0)
        return 1;
    A p = root(half - e), q = root(half + e), w = half - d, v = half + d;
    A M = v / (2 * q), N0 = w / (2 * p);
    A R = half * l - y * z - half * x * y * y - x * sq(1 - l) / (4 * (half + e));
    if (R.hi() < 0 || (q - v).hi() < 0)
        return 1;
    if (bad || a.lo() <= 0 || b.lo() <= 0 || w.lo() <= 0)
        return 0;
    A P = root(a * b), A1 = R / (P + M);
    // The two different first-row multipliers, divided by X.
    A B = (1 - p) * w / p + a * (half - e);
    A Delta = (q - p) - (1 - a) * (2 * e) + r * (1 / q + 1 / p - 2);
    A J = half * sup(v * sq(1 - q) / q, w * sq(1 - p) / p);
    A sc = (B - quarter + d * e - J - half * Delta - half * h) * y -
           (2 * e + 2 * x - 3 * half * e * (1 - l) - x * sq(1 - l) + 2 * q * Delta * A1);
    if (sc.lo() > 0)
        return 2;
    // The tail and the matrix remainder of the phase average.
    A gr = half * h / (1 - a);
    A u = half - top(gr.hi()) / p;
    A f = x * (half * (1 + l - y) - q * A1);
    A F = low(f) * w / p;
    if ((F - t * t).lo() > 0)
        return 3;
    A pq = root(quarter - sq(e));
    A sum = root(1 + 2 * pq);
    A diff = 2 * e / sum;
    A s = half * sum * (1 - pq) + r * diff + half * r * r * sum / pq;
    A ksum = half * (sum - r * diff / pq) + a - 1;
    A gain = sq(low(ksum)) * w * low(u) / (1 - a);
    A cap = 3 * quarter * half - half * h + 3 * half * sq(h) + 2 * sq(z) - s;
    if ((F + gain - cap).lo() > 0)
        return 4;
    // ell >= X*num/den. Cross-multiply before dividing near X=e=0.
    A Q = root(a * t);
    A num = Q * (R + x * sq(y) + x * sq(1 - l) / (4 * (half - e) * (half + e)));
    A den = 2 * a * z * (N0 + Q);
    if ((x * num - den).lo() > 0)
        return 5;
    if ((num * (2 * den - x * num) * (half - e) * (1 - a) - 2 * y * den * den).lo() > 0)
        return 5;
    if ((num * (half - e) * (1 - a) - 2 * y * den).lo() > 0)
        return 5;
    if (bad || z.lo() <= 0)
        return 0;
    A ell = low(x * num / den);
    A u1 = half * (1 - ell) - top((gr / (half - e) - quarter * ell * (2 - ell)).hi());
    if (u1.lo() > u.lo())
        u = u1;
    gain = sq(low(ksum)) * w * low(u) / (1 - a);
    if ((F + gain - cap).lo() > 0)
        return 4;
    if (bad || u.lo() <= 0)
        return 0;
    // Each of L0,g0,umin,umax,yp,yn is measured in units of x.
    A L0 = half * y / ((1 - a) * (half - e) * low(u));
    A g0 = P * A1 / (2 * a * z);
    A alpha = root(b / a);
    if (bad || alpha.hi() >= one)
        return 0;
    A umin = alpha * A1 / (2 * (1 - alpha) * M) + (1 - alpha) * y / (4 * q * M);
    A umax = A1 / M + y / (4 * q * M);
    A Bmin = half - x * (umax + g0), Bmax = half + x * umin;
    A Y2 = (b - v * Bmin) / w;
    if (Bmin.lo() <= 0 || bad)
        return 0;
    A yp = pos(L0 * (Bmax + Y2) / Bmin);
    // y3 has to point mostly along x2.
    A d3 = (s + gain - sq(a) - sq(b)) / t;
    A Y3 = (d3 - v * x * g0) / w;
    A yp3 = sq(top(((1 - a) * L0 / w).hi()) + top((g0 * Y2).hi())) / Bmin;
    A theta = Y3 - x * yp3;
    if (theta.lo() <= 0 || bad)
        return 0;
    // Subtract the first eigenvector's tail from its second-row allowance.
    A ratioVW = v / w;
    A extra = top((x * yp * yp3).hi());
    A yn = pos(sq(ratioVW) * Bmax / theta - ratioVW) * g0 +
           (2 * high(ratioVW) * top((Bmax * g0).hi()) * extra + sq(extra)) / theta;
    A rem = 1 + half * y - (half * (1 - l) + v * umin + w * (yp + yn));
    if (rem.lo() > 0)
        return 6;
    return 0;
}
static bool run(Box box, int depth) {
    bad = false;
    int r = test(box);
    if (bad)
        r = 0;
    stats.cnt++;
    stats.maxdepth = max(stats.maxdepth, depth);
    if (r) {
        stats.pass[r]++;
        return true;
    }
    int k = 0;
    I score = -1;
    for (int i = 0; i < N; i++) {
        I s = box.b[i] - box.a[i];
        if (i == 0)
            s *= 8;
        if (i == 2 && !edge)
            s *= 32;
        if (s > score) {
            score = s;
            k = i;
        }
    }
    I m = (box.a[k] + box.b[k]) / 2;
    if (depth > 118 || m == box.a[k] || m == box.b[k] || stats.cnt > 10000000) {
        printf("Failed at depth %d (%d) ", depth, int(bad));
        for (int i = 0; i < N; i++)
            printf("[%.11g,%.11g] ", double(box.a[i]) / one, double(box.b[i]) / one);
        puts("");
        return false;
    }
    Box lowbox = box;
    lowbox.b[k] = m;
    box.a[k] = m;
    return run(lowbox, depth + 1) && run(box, depth + 1);
}
int main() {
    for (int mode = 0; mode < 2; mode++) {
        stats = {};
        edge = mode;
        Box box = {{0, 0, 0}, {one / 4, 10 * one, edge ? one : (one * endNumerator + 999) / 1000}};
        bool ok = run(box, 0);
        printf("%s mode %d boxes %lld leaves %lld depth %d |", ok ? "PASS" : "FAIL", mode,
               stats.cnt, (stats.cnt + 1) / 2, stats.maxdepth);
        for (int i = 1; i < 7; i++)
            printf(" %lld", stats.pass[i]);
        puts("");
        if (!ok)
            return 1;
    }
}
