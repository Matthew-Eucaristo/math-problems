// C++20. A second check of the E6 support bound, without parity-orbit reduction.
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <set>
#include <stdexcept>
#include <vector>

using Bits = std::uint64_t;
using Root = std::array<int,6>;
constexpr Bits bit(int i) { return Bits(1) << i; }
constexpr Bits all = bit(36)-1;
int first(Bits v) { return std::countr_zero(v); }
int count(Bits v) { return std::popcount(v); }
void check(bool ok) { if (!ok) throw std::logic_error("E6 check failed"); }

// Different simple-root order from verify.py. The central node is 2.
constexpr int edges[][2] = {{0,1},{1,2},{2,3},{3,4},{2,5}};

int inner(Root x, Root y) {
    int v = 0;
    for (int i=0; i<6; ++i) v += 2*x[i]*y[i];
    for (auto [i,j]:edges) v -= x[i]*y[j]+x[j]*y[i];
    return v;
}

Root basis(int i) {
    Root e{};
    e[i] = 1;
    return e;
}

Root positive(Root x) {
    if (x < Root{}) for (int& v:x) v = -v;
    return x;
}

int gram[36][36], third[36][36];
Bits column[36],target;
void prepare() {
    // The orbit of the first line is all 36 lines, justifying the symmetry
    // choice when a line carries both signs.
    std::vector<Root> lines = {basis(0)};
    for (std::size_t p=0; p<lines.size(); ++p) {
        for (int j=0; j<6; ++j) {
            Root y = lines[p];
            y[j] -= inner(y,basis(j));
            y = positive(y);
            check(inner(y,y) == 2);
            if (std::find(lines.begin(),lines.end(),y) == lines.end()) lines.push_back(y);
        }
    }
    check(lines.size() == 36);
    for (int i=0; i<36; ++i) {
        int partners = 0;
        for (int j=0; j<36; ++j) {
            const int v = gram[i][j] = inner(lines[i],lines[j]);
            third[i][j] = -1;
            if (std::abs(v) != 1) continue;
            Root z = lines[i];
            for (int h=0; h<6; ++h) z[h] -= v*lines[j][h];
            int k = std::find(lines.begin(),lines.end(),positive(z))-lines.begin();
            check(k < 36 && k != i && k != j);
            third[i][j] = k;
            ++partners;
        }
        check(partners==20);
        for (int a=0; a<6; ++a) for (int b=0; b<6; ++b) {
            int u = inner(lines[i],basis(a)), v = inner(lines[i],basis(b));
            if ((u*v)%2) column[i] |= bit(6*a+b);
            if (inner(basis(a),basis(b))%2) target |= bit(6*a+b);
        }
    }
}

// Check if the required matrix is in the span of the selected columns over F2.
bool possible(Bits lines) {
    Bits pivot[36]{};
    for (Bits m=lines; m; m &= m-1) {
        Bits a = column[first(m)];
        while (a) {
            int j = first(a);
            if (!pivot[j]) { pivot[j] = a; break; }
            a ^= pivot[j];
        }
    }
    for (Bits a=target; a; ) {
        if (!pivot[first(a)]) return false;
        a ^= pivot[first(a)];
    }
    return true;
}

// Signed forest for the constraints sign_i * sign_j = -gram[i][j].
struct Signs {
    signed char parent[36];
    Signs() { for (int i=0; i<36; ++i) parent[i] = i+1; }
    int root(int i) const {
        int s = 1;
        while (parent[i] != i+1) {
            int v = parent[i];
            if (v<0) s = -s;
            i = std::abs(v)-1;
        }
        return s*(i+1);
    }
    bool join(int i,int j) {
        int a = root(i), b = root(j);
        int relation = -gram[i][j];
        if (std::abs(a)==std::abs(b)) return a == relation*b;
        parent[std::abs(a)-1] = (a<0 ? -1 : 1)*relation*b;
        return true;
    }
};

void inspect(Bits unused) {
    check(count(unused)==9);
    while (unused) {
        int i=first(unused);
        Bits part=0;
        for (Bits a=unused; a; a &= a-1)
            if (gram[i][first(a)]) part |= bit(first(a));
        check(count(part)==3);
        int j=first(part ^ bit(i));
        check(third[i][j]>=0 && bit(third[i][j])==(part ^ bit(i) ^ bit(j)));
        unused ^= part;
        for (Bits a=part; a; a &= a-1) for (Bits b=unused; b; b &= b-1)
            check(gram[first(a)][first(b)]==0);
    }
}

struct Search {
    bool has_double;
    long long visited = 0, tested = 0, passed = 0;
    // forced contains the line completing each selected pair. It can only
    // grow, so the bound for current and available lines cannot be too small.
    void visit(Bits lines,Bits forced,Bits available,const Signs& signs) {
        ++visited;
        auto bound = [&](Bits m) {
            return count(m)+(has_double ? count(m & ~forced) : 0);
        };
        int capacity = bound(lines);
        if (capacity>=27) {
            ++tested;
            if (possible(lines)) {
                ++passed;
                check(!has_double && capacity==27);
                inspect(all ^ lines);
            }
        }
        while (available && capacity+bound(available)>=27) {
            int k = first(available);
            available ^= bit(k);
            Signs next = signs;
            Bits more=forced, choices=available;
            bool ok=true;
            for (Bits a=lines; a; a &= a-1) {
                int i = first(a), j = third[k][i];
                if (j<0) continue;
                more |= bit(j);
                // In the second search, line zero has both signs.
                if (has_double && i==0) {
                    if (lines & bit(j)) { ok=false; break; }
                    choices &= ~bit(j);
                }
                if ((lines & bit(j)) && i<j) {
                    if (!next.join(k,i) || !next.join(k,j) || !next.join(i,j)) {
                        ok=false;
                        break;
                    }
                }
            }
            if (ok) visit(lines|bit(k),more,choices,next);
        }
    }
};

int main() {
    prepare();
    for (bool both:{false,true}) {
        Search s{both};
        Bits start=both ? bit(0) : 0;
        s.visit(start,0,all^start,Signs());
        std::cout << (both ? "Double line" : "Single lines")
                  << "  nodes " << s.visited << "  tested " << s.tested
                  << "  survivors " << s.passed << '\n';
        check(s.passed == (both ? 0 : 40));
    }
}
