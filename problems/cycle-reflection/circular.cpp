// Optional independent experiment. Work directly with one cyclic word,
// rotated to put the least label first. Count hosts containing just one
// of the two patterns. Compile with g++ -std=c++20 -O3.
#include <algorithm>
#include <array>
#include <bit>
#include <iostream>
#include <numeric>
#include <string>
#include <vector>

using Cycle = std::array<int, 13>;

// After dropping d, rank the tail in lexicographic order.
int parent(const Cycle& p, int n, int d) {
    int start = d == 0 ? std::find(p.begin(), p.begin()+n, 1)-p.begin() : 0;
    int rank = 0, left = n-2;
    unsigned mask = 0;
    for (int j = 1; j < n; ++j) {
        int a = p[start+j >= n ? start+j-n : start+j];
        if (a == d) continue;
        a -= (a > d);
        --a; // Omit the least surviving label.
        unsigned bit = 1u << a;
        rank = rank*left-- + a - std::popcount(mask & (bit-1));
        mask |= bit;
    }
    return rank;
}

int main(int argc, char** argv) {
    int last = 12;
    if (argc == 2 && std::string(argv[1]) == "--thirteen") last = 13;
    else if (argc != 1) return 1;
    // Each pattern is padded by an extra maximum to reuse the rank routine.
    Cycle a{0,2,4,6,1,3,5,7}, b{0,3,6,2,5,1,4,7};
    int size = 720;
    std::vector<unsigned char> prev(size);
    prev[parent(a,8,7)] = 1;
    prev[parent(b,8,7)] = 2;
    for (int n = 8; n <= last; ++n) {
        size *= n-1;
        std::vector<unsigned char> now(size);
        Cycle p;
        std::iota(p.begin(), p.end(), 0);
        int i = 0;
        do {
            unsigned char bits = 0;
            for (int d = 0; d < n && bits != 3; ++d) bits |= prev[parent(p,n,d)];
            now[i++] = bits;
        } while (std::next_permutation(p.begin()+1, p.begin()+n));
        if (i != size) return 2;
        std::cout << n << ' ' << i << ' ' << std::count(now.begin(),now.end(),1)
                  << ' ' << std::count(now.begin(),now.end(),2) << std::endl;
        prev.swap(now);
    }
}
