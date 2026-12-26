#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

using namespace std;
using Word = uint64_t;
using Perm = array<int, 11>;
int fac[12];

int rank_of(const Perm& p, int n) {
    unsigned mask = 0;
    int v = 0;
    for (int j = 0; j < n; ++j) {
        unsigned bit = 1u << p[j];
        v = v*(n-j) + p[j] - popcount(mask & (bit-1));
        mask |= bit;
    }
    return v;
}

// In the successor array, bridge the two edges at d before closing the gap.
int drop(const Perm& p, int n, int d) {
    Perm r;
    for (int j = 0; j < n; ++j) if (j != d) {
        int v = p[j] == d ? p[d] : p[j];
        r[j-(j>d)] = v-(v>d);
    }
    return rank_of(r, n-1);
}

// Rows of output follow lexicographic order of the k! successor arrays.
// Host sizes k+1 through 8 (through 10 for k = 6).
void report(int k) {
    const int last = k == 7 ? 11 : (k == 6 ? 10 : 8);
    int width = (fac[k]+63)/64;
    vector<Word> a(fac[k]*size_t(width));
    for (int i = 0; i < fac[k]; ++i) a[size_t(i)*width+i/64] = Word(1)<<(i%64);
    for (int n = k+1; n <= last; ++n) {
        vector<int> count(fac[k]);
        vector<Word> b((n < last ? fac[n] : 1)*size_t(width));
        Perm p;
        iota(p.begin(), p.end(), 0);
        int i = 0;
        do {
            Word* row = &b[n < last ? size_t(i)*width : 0];
            if (n == last) fill_n(row, width, 0);
            for (int d = 0; d < n; ++d) {
                const Word* parent = a.data()+size_t(drop(p,n,d))*width;
                for (int j = 0; j < width; ++j) row[j] |= parent[j];
            }
            for (int j = 0; j < width; ++j)
                for (Word w = row[j]; w; w &= w-1)
                    ++count[64*j+countr_zero(w)];
            ++i;
        } while (next_permutation(p.begin(), p.begin()+n));
        if (i != fac[n]) throw "wrong host count";
        for (int c : count) cout << fac[n]-c << '\n';
        cout.flush();
        a.swap(b);
    }
}

int main(int argc, char** argv) {
    fac[0] = 1;
    for (int j = 1; j <= 11; ++j) fac[j] = fac[j-1]*j;
    if (argc == 2 && string(argv[1]) == "--seven") {
        report(7);
        return 0;
    }
    if (argc != 1) return 1;
    for (int k = 1; k <= 6; ++k) report(k);
}
