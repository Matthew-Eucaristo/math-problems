// Exhaustive longest prefixes with at most b sums admitting >= 3 pairs.
// Build: c++ -std=c++17 -O3 basis.cpp -o basis && ./basis
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <stdexcept>

namespace {
constexpr int limit = 512;
int chosen[limit+1], witness[limit+1], pairs[2*limit+1];
int best, size_at_best;
std::uint64_t nodes, ties;

// At entry, choices below n cover [0,n). pairs counts even the future sums,
// but budget pays only for sums < n. Each reached node is a feasible prefix.
void extend(int n, int size, int budget) {
    if (n >= limit) throw std::runtime_error("raise limit and rerun");
    ++nodes;
    if (n > best) {
        best = n;
        ties = 0;
        size_at_best = size;
        std::copy_n(chosen, size, witness);
    }
    if (best == n) ++ties;
    int r = pairs[n];
    if (r > 0 && budget >= (r >= 3)) {
        extend(n+1, size, budget - (r >= 3));
    }
    if (budget >= (r >= 2)) {
        // Only (0,n) adds to the representation count at n.
        chosen[size] = n;
        for (int j = 0; j <= size; ++j) ++pairs[n+chosen[j]];
        extend(n+1, size+1, budget - (r >= 2));
        for (int j = 0; j <= size; ++j) --pairs[n+chosen[j]];
    }
}
}

int main() {
    pairs[0] = 1;
    for (int b = 0; b <= 6; ++b) {
        best = 0;
        nodes = 0;
        extend(1, 1, b);
        std::cout << b << " " << best << " " << nodes << " " << ties;
        for (int j = 0; j < size_at_best; ++j) std::cout << " " << witness[j];
        std::cout << std::endl;
    }
}
