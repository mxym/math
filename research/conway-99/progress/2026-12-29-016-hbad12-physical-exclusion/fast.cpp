#include "focus.hpp"
#include "gen.hpp"
#include <memory>

// The 24-site pivot block persists through an entire signed family.
// For the eleven other entries use the exact scaled Schur matrix.
struct Screen : core422::Gen {
    Int diag[256]{}, cross[256][256]{}, scale;
    bool possible = true;
    uint64_t tag[256]{}, limit0[256], limit1[256], ztag[256]{};
    int hh[8]{}, hz[8]{}, zz[11]{};
    long long reject[8]{}, nodes = 0;
    Frame root{};
    Column uy[256]{};
    void prepare() {
        Frame f[2]{};
        for (int k = 0; k < 24; ++k) {
            Column u{};
            Int t;
            auto a = f[k % 2].border(base[k] & (bit(k) - 1), u, t);
            if (a < 0) {
                possible = false;
                return;
            }
            f[k % 2].extend(f[1 - k % 2], a, u);
        }
        root = f[0];
        scale = f[0].d;
        int touch[16]{};
        for (int j = 0; j < 16; ++j)
            touch[j] = base[j] >> 16 & 255;
        for (int s = 0; s < 256; ++s) {
            Column u{};
            Int t;
            diag[s] = f[0].border(Mask(s) << 16, u, t);
            uy[s] = u;
            for (int b = 0; b < 256; ++b)
                cross[s][b] = t + sum_on(u, Mask(b) << 16);
            limit0[s] = limit1[s] = 0;
            for (int i = 0; i < 8; ++i)
                for (int j = 8; j < 16; ++j) {
                    Mask pair = bit(i) | bit(j), mark = bit(8 * i + j - 8), p = pair | (Mask(s) << 16);
                    if (!(s & touch[i] & touch[j]))
                        limit1[s] |= mark;
                    if (!(s & (touch[i] | touch[j])))
                        limit0[s] |= mark;
                    if (size_of(touch[i] & s) < 2 && size_of(touch[j] & s) < 2)
                        ztag[s] |= mark;
                    bool ok = true;
                    for (int k = 0; k < 16; ++k)
                        if (size_of(p & (base[k] | bit(k))) > 2) {
                            ok = false;
                            break;
                        }
                    if (!ok)
                        continue;
                    for (Mask r = p; r && ok; r &= r - 1)
                        for (Mask q = r & (r - 1); q; q &= q - 1) {
                            int a = first(r), b = first(q);
                            if (size_of(base[a] & base[b]) + int(base[a] >> b & 1) >= 2) {
                                ok = false;
                                break;
                            }
                        }
                    if (ok)
                        tag[s] |= mark;
                }
        }
    }
    bool inverse(Frame &f) {
        Int b[11][11]{}, d = scale;
        for (int i = 0; i < 11; ++i) {
            b[i][i] = -diag[X[i]];
            for (int j = 0; j < i; ++j)
                b[i][j] = b[j][i] = ((A[i] >> j & 1) ? scale : 0) - cross[X[i]][X[j]];
        }
        for (int k = 0; k < 11; ++k) {
            Int a = -b[k][k];
            if (a < 0)
                return false;
            if (a == 0) {
                for (int i = k + 1; i < 11; ++i)
                    if (b[i][k])
                        return false;
                // Fall back to the original padded construction.
                Frame tmp{};
                for (int z = 0; z < 35; ++z) {
                    Column u{};
                    Int t;
                    Frame &from = z % 2 ? f : tmp;
                    auto step = from.border(actual.adj[z] & (bit(z) - 1), u, t);
                    if (step < 0)
                        return false;
                    from.extend(z % 2 ? tmp : f, step, u);
                }
                return true;
            }
            Divide divide(d);
            for (int i = 0; i < 11; ++i)
                if (i != k)
                    for (int j = 0; j <= i; ++j)
                        if (j != k) {
                            Wide t = Wide(b[i][j]) * a + Wide(b[i][k]) * b[j][k];
                            if (i == j && i > k && t > 0)
                                return false;
                            b[i][j] = b[j][i] = divide(t);
                        }
            for (int i = 0; i < 11; ++i)
                if (i != k)
                    b[i][k] = b[k][i] = -b[i][k];
            b[k][k] = d;
            d = a;
        }
        Divide rootDiv(scale);
        f.k = 35;
        f.d = d;
        for (int i = 0; i < 11; ++i) {
            for (int j = 0; j < 11; ++j)
                f.B[24 + i][24 + j] = b[i][j];
            for (int j = 0; j < 24; ++j) {
                Wide t = 0;
                for (int z = 0; z < 11; ++z)
                    t -= Wide(b[i][z]) * uy[X[z]][j];
                f.B[24 + i][j] = f.B[j][24 + i] = rootDiv(t);
            }
        }
        for (int i = 0; i < 24; ++i)
            for (int j = 0; j <= i; ++j) {
                Wide t = Wide(d) * root.B[i][j];
                for (int z = 0; z < 11; ++z)
                    t -= Wide(f.B[24 + z][i]) * uy[X[z]][j];
                f.B[i][j] = f.B[j][i] = rootDiv(t);
            }
        for (int i = 0; i < 35; ++i) {
            Int t = accumulate(f.B[i].begin(), f.B[i].begin() + 35, Int(0));
            require(t % 9 == 0);
            f.sums[i] = t / 9;
        }
        return true;
    }
    Test actual;
    Mask contact[19];
    Int diag2[35], constant, pairval[64];
    void generateZ(int remain, int take, Mask once, Mask twice, Mask set, Mask allowed) {
        if (!take) {
            allowed &= limit0[twice & 255] & limit1[once & 255];
            if (!allowed)
                return;
            auto &f = actual.frame[35];
            Int baseval = constant, sub[16]{};
            auto trace = set << 16;
            for (Mask b = trace; b; b &= b - 1) {
                int i = first(b);
                baseval += diag2[i] - 2 * sum_on(f.B[i], b & (b - 1));
                for (int j = 0; j < 16; ++j)
                    sub[j] += 2 * f.B[i][j];
            }
            for (Mask v = allowed; v; v &= v - 1) {
                int k = first(v), i = k / 8, j = 8 + (k % 8);
                Int a = baseval + pairval[k] - sub[i] - sub[j];
                require(a < cap);
                if (a >= 0)
                    actual.choices[35].push_back({trace | bit(i) | bit(j), a});
            }
            return;
        }
        for (int b = remain; b; b &= b - 1) {
            if (size_of(b) < take)
                break;
            int i = first(b);
            Mask w = contact[i + 8];
            if ((w & twice) || !(allowed & ztag[X[i]]))
                continue;
            generateZ(zz[i] & b, take - 1, once | w, twice | (once & w), set | bit(i + 8),
                      allowed & ztag[X[i]]);
        }
    }
    void generateH(int remain, int num, int freeZ, Mask once, Mask twice, int set) {
        if (!tag[set])
            return;
        if (num >= 2 || needAll)
            generateZ(freeZ, num + 1, once, twice, set, tag[set]);
        if (num >= 5)
            return;
        for (int b = remain; b; b &= b - 1) {
            int i = first(b);
            Mask w = contact[i];
            if ((w & twice) || size_of(freeZ & hz[i]) < num + 2)
                continue;
            generateH(hh[i] & b, num + 1, freeZ & hz[i], once | w, twice | (once & w), set | (1 << i));
        }
    }
    long long total = 0;
    int biggest = 0;
    bool needAll = false;
    long long hcount = 0, hpassed = 0, hnodes = 0;
    // First ask only for enough rows to pay the H,H pair demands.
    // If this fails we need not generate the much larger groups with
    // zero or one H contact. Audit positions also receive a full search.
    void work() {
        auto &f = actual.frame[35];
        if (!possible || !inverse(f)) {
            ++reject[1];
            return;
        }
        for (int i = 0; i < 8; ++i) {
            hh[i] = hz[i] = 0;
            for (int j = i + 1; j < 8; ++j)
                if (overlap[i][j] + size_of(row[i] & row[j]) < 2)
                    hh[i] |= 1 << j;
            for (int j = 0; j < 11; ++j)
                if (size_of(row[i] & A[j]) + (row[i] >> j & 1) < 2)
                    hz[i] |= 1 << j;
        }
        for (int i = 0; i < 11; ++i) {
            zz[i] = 0;
            for (int j = i + 1; j < 11; ++j)
                if (ix[i][j] + size_of(A[i] & A[j]) + (A[i] >> j & 1) < 2)
                    zz[i] |= 1 << j;
        }
        for (int i = 0; i < 19; ++i)
            contact[i] = (actual.adj[16 + i] >> 16) | bit(i);
        auto &list = actual.choices[35];
        list.clear();
        Int sum = accumulate(f.sums.begin(), f.sums.begin() + 35, Int(0));
        require((f.d - sum) % 9 == 0);
        constant = 3 * f.d + (f.d - sum) / 9;
        for (int i = 0; i < 35; ++i)
            diag2[i] = 2 * f.sums[i] - f.B[i][i];
        for (int i = 0; i < 8; ++i)
            for (int j = 8; j < 16; ++j)
                pairval[8 * i + j - 8] = diag2[i] + diag2[j] - 2 * f.B[i][j];
        needAll = false;
        generateH(255, 0, 2047, 0, 0, 0);
        hcount += list.size();
        ++reject[0];
        actual.hnode = 0;
        bool ok = actual.special(35);
        hnodes += actual.hnode;
        if (!ok && graphs % 65536 != 1)
            return;
        if (ok)
            ++hpassed;
        list.clear();
        needAll = true;
        generateH(255, 0, 2047, 0, 0, 0);
        total += list.size();
        actual.nodes = 0;
        actual.largest = 0;
        actual.visit(35);
        nodes += actual.nodes;
        biggest = max(biggest, actual.largest);
    }

    long long checked = 0, confirmations = 0;
    static constexpr int step = 65536;
    long long cut[2]{}, previousNodes = 0, previousTotal = 0;
    void audit(bool ok) {
        auto second = make_unique<Test>();
        matrix(second->adj);
        second->run();
        require(ok == (second->largest != 0));
        if (ok) {
            require(second->nodes == actual.nodes && second->largest == actual.largest);
            auto &a = actual.choices[core], &b = second->choices[core];
            auto order = [](const Option &a, const Option &b) { return a.m < b.m; };
            sort(a.begin(), a.end(), order);
            sort(b.begin(), b.end(), order);
            require(a.size() == b.size());
            for (size_t j = 0; j < a.size(); ++j)
                require(a[j].m == b[j].m && a[j].a == b[j].a);
            auto &x = actual.frame[core], &y = second->frame[core];
            require(x.d == y.d);
            for (int i = 0; i < core; ++i)
                for (int j = 0; j < core; ++j)
                    require(x.B[i][j] == y.B[i][j]);
        }
        ++confirmations;
    }
    long long prevH = 0, prevPass = 0, prevNodes = 0;
    void record() {
        cout << id << " " << graphs << " " << reject[1] - cut[1] << " " << reject[0] - cut[0] << " "
             << total - previousTotal << " " << nodes - previousNodes << " " << biggest << " "
             << confirmations << " " << hcount - prevH << " " << hnodes - prevNodes << " "
             << hpassed - prevPass << endl;
        prevH = hcount;
        prevNodes = hnodes;
        prevPass = hpassed;
        cut[0] = reject[0];
        cut[1] = reject[1];
        previousNodes = nodes;
        previousTotal = total;
        biggest = 0;
    }
    void act() override {
        matrix(actual.adj);
        auto before = reject[0];
        work();
        ++checked;
        if (graphs % 65536 == 1)
            audit(reject[0] != before);
        if (graphs % step == 0)
            record();
    }
};
int main(int argc, char **argv) {
    core422::init();
    int index = 0;
    while (true) {
        auto sp = make_unique<Screen>();
        auto &s = *sp;
        if (!s.load())
            break;
        require(s.id == index++ && s.action[0][13] == 13);
        bool keep = (argc == 1);
        for (int k = 1; k < argc; ++k)
            keep |= (s.id == stoi(argv[k]));
        if (!keep)
            continue;
        s.prepare();
        s.go();
        require(s.checked == s.graphs && s.reject[0] + s.reject[1] == s.graphs);
        if (!s.graphs || s.graphs % Screen::step)
            s.record();
        cerr << s.id << " " << s.table << " " << s.kept << " " << s.graphs << " " << s.reject[1] << " "
             << s.reject[0] << " " << s.total << " " << s.nodes << " " << s.confirmations << " "
             << s.hcount << " " << s.hnodes << " " << s.hpassed << endl;
    }
    require(cin.eof() && index > 0);
}

