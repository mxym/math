// Exact affine enclosures for the remaining angle tests. C++20, 128-bit integers.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdio>
#include <cstdlib>
using namespace std;
using I = int64_t;
using W = __int128_t;
constexpr int N = 5, bits = 40;
constexpr I one = I(1) << bits, lim = I(1) << 59;
// Evaluate every certificate on the entire box. In units 2^-40,
// u + sum l_i x_i + [-e,e] encloses the value for |x_i| <= 1.
// rad = e + sum |l_i|. An invalid operation cannot give a proof.
static bool bad = false;
struct A {
    I u, l[N], e, rad;
    A(int x = 0) : u(x * one), l{}, e(0), rad(0) {}
    static A fixed(I x) {
        A a;
        a.u = x;
        return a;
    }
    static A coord(I u, I h, int i) {
        A a = fixed(u);
        a.rad = a.l[i] = h;
        return a;
    }
    I lo() const { return u - rad; }
    I hi() const { return u + rad; }
    I mag() const { return abs(u) + rad; }
    void finish() {
        rad = e;
        for (I x : l)
            rad += abs(x);
        if (mag() > lim) {
            bad = true;
            *this = A();
        }
    }
    double mid() const { return double(u) / one; }
};
static A operator+(const A &a, const A &b) {
    A c = A::fixed(a.u + b.u);
    c.e = a.e + b.e;
    for (int i = 0; i < N; i++)
        c.l[i] = a.l[i] + b.l[i];
    c.finish();
    return c;
}
static A operator-(const A &a, const A &b) {
    A c = A::fixed(a.u - b.u);
    c.e = a.e + b.e;
    for (int i = 0; i < N; i++)
        c.l[i] = a.l[i] - b.l[i];
    c.finish();
    return c;
}
// Round the constant and five linear terms down. Allow one ulp for each
// term in either direction, then include every quadratic remainder.
static A operator*(const A &a, const A &b) {
    if (W(a.mag()) * b.mag() > W(lim) * one) {
        bad = true;
        return A();
    }
    A c = A::fixed((W(a.u) * b.u) >> bits);
    for (int i = 0; i < N; i++)
        c.l[i] = (W(a.u) * b.l[i] + W(b.u) * a.l[i]) >> bits;
    c.e = ((W(abs(a.u)) * b.e + W(abs(b.u)) * a.e + W(a.rad) * b.rad + one - 1) >> bits) + N + 1;
    c.finish();
    return c;
}
static A operator/(const A &a, const A &b) {
    if (b.lo() <= 0 || bad) {
        bad = true;
        return A();
    }
    // Guess a linear quotient, then bound its error by |a-b*c| / inf b.
    W center = W(a.u) * one / b.u;
    if (center > lim || center < -lim) {
        bad = true;
        return A();
    }
    A c = A::fixed(I(center));
    for (int i = 0; i < N; i++) {
        W l = (W(a.l[i]) * one - W(b.l[i]) * c.u) / b.u;
        if (l > lim || l < -lim) {
            bad = true;
            return A();
        }
        c.l[i] = I(l);
    }
    c.finish();
    A rem = a - b * c;
    if (bad || W(rem.mag()) * one > W(lim) * b.lo()) {
        bad = true;
        return A();
    }
    c.e = (W(rem.mag()) * one + b.lo() - 1) / b.lo();
    c.finish();
    return c;
}
static A sq(const A &x) { return x * x; }
static I rt(I x) {
    if (x <= 0)
        return 0;
    // Only the initial guess is floating point.
    I k = llround(sqrt(double(x) * one));
    while (W(k) * k > W(x) * one)
        --k;
    while (W(k + 1) * (k + 1) <= W(x) * one)
        ++k;
    return k;
}
static A top(I x) { return A::fixed(rt(x) + 1); }
struct Box {
    I a[N], b[N];
    A operator[](int i) const { return A::coord((a[i] + b[i]) / 2, (b[i] - a[i] + 1) / 2, i); }
};
struct Pick {
    int om, ze;
}; // units of 1/64
struct Stats {
    uint64_t cnt = 0, tries = 0, pass[32] = {};
    int maxDepth = 0;
} stats;
static int mode = 0;
static constexpr int depthLimit = 120;
static void dump(const Box &bx, int depth) {
    printf("depth %d", depth);
    for (int i = 0; i < N; i++)
        printf(" [%.12g, %.12g]", double(bx.a[i]) / one, double(bx.b[i]) / one);
    printf("\n");
    fflush(stdout);
}

// See row-angle.md, sections 4-6. Modes 0,1,2 have u<=v.
// Modes 3,4,5 exchange the two rows after the symmetric exclusions.
struct Data {
    A p, v, P, r, k, mh;
    A j, b, L, h, T, Z, F, U, V, c;
    A Hbar;
    bool valid = false;
    int init(const Box &bx) {
        bad = false;
        r = bx[2];
        k = bx[3];
        mh = bx[4];
        j = 1 - k;
        if (mode % 3 == 0) {
            P = bx[0];
            v = bx[1];
            p = v * P;
        }
        if (mode % 3 == 1) {
            P = bx[0];
            p = bx[1];
            v = p / P;
        }
        if (mode % 3 == 2) {
            L = bx[0];
            p = bx[1];
            v = (1 - L) / p;
            P = p / v;
        }
        T = 1 + r;
        b = v * T;
        if (mode % 3 == 2)
            c = 1 - L;
        else {
            c = p * v;
            L = 1 - c;
        }
        if (bad)
            return 0;
        auto ex = [](const A &x) { return !bad && x.hi() < 0; };
        if (ex(1 - p) || ((2 - p - b).hi() < 0 && !bad) || ex(L - A::fixed(one / 256)) || ex(P))
            return 1;
        if (mode % 3 < 2 && ex(L - A::fixed(one / 2)))
            return 1;
        if (bad)
            return 0;
        // e4 = 4P e, where e is the scalar defect in section 1.
        A e4 = sq(P + r - 1);
        if (ex(20 * P * r - 13 * P * L - 5 * e4) || ex(4 * P * L * r * j - e4))
            return 2;
        if (bad)
            return 0;
        if (mode >= 3) {
            if (ex(r - A::fixed(one / 2)))
                return 3;
            P = P / r;
            v = v * r;
            c = c * r;
            L = 1 - c;
            r = A(1) / r;
            if (bad)
                return 0;
            T = 1 + r;
        }
        // Additional filters from section 4. k is the angle of the
        // current second row. The current third angle is l = j*h.
        A a = c * r;
        if (ex(2 * (1 - p) - p * r * k))
            return 3;
        if (mode < 3 && ex(2 * L * (1 - p * j) * (P * (1 - a * j) + r * (1 - r)) -
                           p * r * (1 - r) * (1 - a * j) * j))
            return 3;
        if (mode < 3 && !bad) {
            // alpha >= r j/(r+2); y^2+D >= alpha^2/8
            A cost = 16 * (1 - p) * L * (r + 2) * (r + 2);
            A gain = p * r * r * j * j;
            if (ex(cost * P - r * r * gain) && ex(cost - (1 - a * j) * gain))
                return 3;
        }
        A den = 1 - p * j;
        if (den.lo() <= 0)
            return 0;
        h = mh * (1 - p) / den;
        Z = (1 - mh) / (1 - p * j * (1 - mh));
        F = 1 + p * j * Z;
        U = (r + h) / T;
        V = 1 - j * U;
        if (bad)
            return 0;
        if (mode >= 3 && ex(1 - j * h - r * k))
            return 3;
        if (mode < 3 && ex(A::fixed(one / 2) - j * h))
            return 3;
        if (ex(r * L - h * (1 - a * j)))
            return 3;
        A g = (1 - p) * (1 - a * j) / (den * (1 - a * j + r));
        if (ex(L - g))
            return 4;
        if (bad)
            return 0;
        // Upper bound for z, then for s+b+U. A smaller upper bound
        // makes the last term in (4) stronger.
        A Zm(1);
        if (L.lo() > 0) {
            A tmp = 1 - g / L;
            I s0 = rt(tmp.hi()) + rt((F * h).hi()) + 2;
            if (!bad && s0 < one)
                Zm = A::fixed(I((W(s0) * s0 + one - 1) / one));
        }
        I nb = max<I>(0, (p + b).lo());
        A sup = top(4 * one - I(W(nb) * nb / one));
        Hbar = A::fixed((sup + b + v * (r + Zm)).hi());
        if (Hbar.lo() <= 0 || bad) {
            bad = true;
            return 0;
        }
        if (ex((r + Zm) * (Hbar - p) - 2 * r * (1 - L * j) * Hbar))
            return 5;
        // The optional second inequality in (1), with the explicit
        // hypothesis checked on the whole box.
        if (mode == 2 && !bad && P.lo() > 0) {
            A eta = 1 - r + r * k + e4 / (4 * P);
            I zl = rt(L.lo()), zu = rt(L.hi()) + 1;
            // lower bound B eta - c sqrt(L) >= eta + (2 eta - c) sqrt(L)
            A z = A::fixed((zl + zu) / 2);
            z.e = z.rad = (zu - zl + 1) / 2;
            A be = eta + (2 * eta - c) * z;
            if ((be - c * z).lo() >= 0 && !bad) {
                A K0 = L + 2 * eta * be / (1 + 2 * c);
                A n = top((4 - p * p - 2 * c * T).hi());
                if (K0.lo() > 0 && ex(r * (L + L * L / K0 + c * n) - L))
                    return 6;
            }
        }
        valid = !bad;
        return 0;
    }
    bool test(Pick g) const {
        ++stats.tries;
        bad = false;
        A om = A::fixed(I(g.om) * (one / 64)), ze = A::fixed(I(g.ze) * (one / 64));
        A w = 1 + p * j * om, m = 1 + p * ze;
        if (w.lo() <= 0 || m.lo() <= 0 || bad)
            return false;
        A D = (T - P) * A::fixed(one / 2) - p * j * om * P * A::fixed(one / 4);
        A B = r * v * (1 - h) + om * D - ze * h;
        A d = r * k + p * j * B;
        if ((d.lo() <= 0 && B.lo() <= 0) || bad)
            return false;
        // g1 = A1 and g2 = dm * B1 in section 5. dm is positive,
        // even for boxes touching p=k=0, since actual p>0 and j>0.
        A g1 = ((ze * h - r * v) * m + r * U * (ze + v - j * L * Z)) / (m + r * L * F);
        A g2 = B * (d + V - c * r * (1 - j * h)) + r * k * (r * v * (h - U) - V * Z * (1 - r * c));
        A dm = r * (d + (1 - r * c) * F * k);
        if (bad)
            return false;
        A pw = p * w;
        if ((Hbar - pw).lo() <= 0)
            return false;
        A common = Hbar * (g1 - om) + pw * om;
        A a = (common + pw * g1 + 2 * w * U) * dm + (Hbar - pw) * g2;
        A b = (j * (common - pw * g1) + 2 * w * V) * dm + j * (Hbar + pw) * g2;
        return !bad && a.lo() > 0 && b.lo() > 0;
    }
};

static array<int, 13> ZEs = {0, 16, -16, 40, -40, 80, -80, 160, -160, 320, -320, 1000, 5000};
static array<int, 9> OMs = {0, 6, -6, 16, -16, 32, -32, 1, -1};
// Untrusted search. This function only proposes rational parameters.
// A missed candidate may lead to extra splits, never to acceptance.
static int choose(const Data &s, Pick out[], int cap) {
    double p = s.p.mid(), v = s.v.mid(), P = s.P.mid(), r = s.r.mid(), k = s.k.mid(), h = s.h.mid(),
           Z = s.Z.mid(), F = s.F.mid(), L = s.L.mid(), c = s.c.mid(), U = s.U.mid(), V = s.V.mid(),
           j = 1 - k;
    if (c < 0 || c >= 1 || r <= 0 || j <= 0 || h < 0 || h >= 1)
        return 0;
    double best[8] = {};
    int n = 0;
    const double T = 1 + r, midH = s.Hbar.mid();
    for (int io : OMs) {
        double om = io / 64., w = 1 + p * j * om;
        double D = (T - P) * .5 - p * j * om * P * .25;
        double base = r * v * (1 - h) + om * D;
        for (int iz : ZEs) {
            double ze = iz / 64., m = 1 + p * ze, B = base - ze * h;
            double d = r * k + p * j * B;
            if (w <= 0 || m <= 0 || d <= 0 || w * p >= midH)
                continue;
            double A = ((ze * h - r * v) * m + r * U * (ze + v - j * L * Z)) / (m + r * L * F);
            double G = (B * (d + V - c * r * (1 - j * h)) +
                        r * k * (r * v * (h - U) - V * Z * (1 - r * c))) /
                       (r * (d + (1 - r * c) * F * k));
            double x = (midH + p * w) * A + (midH - p * w) * G - midH * om + w * (2 * U + p * om);
            double y =
                (midH - p * w) * A + (midH + p * w) * G - midH * om + w * (2 * V / j + p * om);
            double f = min(x, y) / (1 + abs(ze) * .25 + abs(om) * 3);
            if (f <= 0)
                continue;
            int i = n;
            while (i > 0 && best[i - 1] < f)
                i--;
            if (i >= cap)
                continue;
            for (int t = min(n, cap - 1); t > i; t--) {
                out[t] = out[t - 1];
                best[t] = best[t - 1];
            }
            out[i] = {io, iz};
            best[i] = f;
            if (n < cap)
                n++;
        }
    }
    return n;
}
static bool verify(Box &box, int depth = 0) {
    stats.cnt++;
    stats.maxDepth = max(depth, stats.maxDepth);
    Data s;
    int q = s.init(box);
    if (q > 0) {
        stats.pass[q]++;
        return true;
    }
    if (s.valid && depth > 8) {
        Pick pick[8];
        int n = choose(s, pick, depth > 50 ? 8 : 3);
        for (int i = 0; i < n; i++)
            if (s.test(pick[i])) {
                stats.pass[7 + i]++;
                return true;
            }
    }
    I score = 0;
    int j = 0;
    I weights[] = {mode % 3 == 0 ? 4 : 2, mode % 3 == 0 ? 4 : 6, 8, 6, 5};
    for (int i = 0; i < N; i++)
        if ((box.b[i] - box.a[i]) * weights[i] > score) {
            j = i;
            score = (box.b[i] - box.a[i]) * weights[i];
        }
    I a = box.a[j], b = box.b[j], m = (a + b) / 2;
    if (depth >= depthLimit || m - a <= 1) {
        dump(box, depth);
        return false;
    }
    box.b[j] = m;
    if (!verify(box, depth + 1))
        return false;
    box.a[j] = m;
    box.b[j] = b;
    if (!verify(box, depth + 1))
        return false;
    box.a[j] = a;
    return true;
}
int main() {
    uint64_t total = 0;
    for (mode = 0; mode < 6; mode++) {
        stats = {};
        Box bx;
        for (int i = 0; i < N; i++) {
            bx.a[i] = 0;
            bx.b[i] = one;
        }
        if (mode % 3 == 0)
            bx.b[1] = 2 * one;
        if (mode % 3 == 1) {
            bx.a[0] = one;
            bx.b[0] = 4 * one;
        }
        if (mode % 3 == 2) {
            bx.a[0] = one / 256;
            bx.b[0] = one / 2;
            bx.a[1] = one / 4;
        }
        if (mode >= 3) {
            bx.a[2] = one / 2;
            bx.a[3] = one / 2;
        }
        if (!verify(bx)) {
            fprintf(stderr, "Unresolved box in mode %d\n", mode);
            return 1;
        }
        uint64_t tests = 0, angles = 0;
        for (int i = 1; i <= 6; i++)
            tests += stats.pass[i];
        for (int i = 7; i <= 14; i++)
            angles += stats.pass[i];
        if (2 * (tests + angles) != stats.cnt + 1)
            return 2;
        total += tests + angles;
        printf("mode %d  filters %llu  dual %llu  max depth %d\n", mode, (unsigned long long)tests,
               (unsigned long long)angles, stats.maxDepth);
        fflush(stdout);
    }
    printf("Verified all six modes, %llu leaves.\n", (unsigned long long)total);
}
