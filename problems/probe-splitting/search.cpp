// First complete response, one representative per permutation of color names.
// g++ -O3 -std=c++17 search.cpp -o search && ./search 12
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdlib>
#include <iostream>
#include <vector>

using Row = std::array<int, 13>;

struct Search {
    int n, m = 0, best = 0, odd = 0;
    Row starts{}, colors{}, ends{};
    std::vector<Row> lists;
    std::vector<std::vector<const Row*>> buckets;

    // Starts on the stack are indexed by their rank in the retained set.
    void enumerate(int t, Row stack, int size, int next) {
        if (t == n) {
            for (int i = 0; i < size; ++i) ends[stack[i]] = n;
            lists.push_back(ends);
            return;
        }
        bool push = next < m && starts[next] == t;
        int parity = (odd >> (t-1)) & 1;
        for (int left = size-parity; left >= 0; left -= 2) {
            Row child = stack;
            for (int j = left; j < size; ++j) ends[stack[j]] = t;
            if (push) child[left] = next;
            enumerate(t+1, child, left+push, next+push);
        }
    }

    int count(const std::vector<const Row*>& fiber) const {
        Row domains{}, group{}, largest{};
        for (auto p : fiber)
            for (int i = 0; i < m; ++i) domains[i] |= 1 << (*p)[i];
        for (int j = 0; j < m; ++j) {
            group[j] = j;
            largest[j] = n;
            while (!(domains[j] & (1 << largest[j]))) --largest[j];
            for (int i = 0; i < j; ++i) {
                int interval = ((1 << largest[j])-1) & ~((1 << (starts[j]+1))-1);
                if (group[i] != group[j] && (domains[i] & interval)) {
                    int old = group[j];
                    for (int k = 0; k <= j; ++k)
                        if (group[k] == old) group[k] = group[i];
                }
            }
        }
        int total = 0;
        for (int j = 0; j < m; ++j)
            if (group[j] == j && (domains[j] & (domains[j]-1))) ++total;
        return total;
    }

    void probe(int t, int used) {
        if (t <= n) {
            for (int c = 0; c <= std::min(used, 2); ++c) {
                colors[t] = c;
                probe(t+1, std::max(used, c+1));
            }
            return;
        }
        for (auto& e : lists) {
            int b = 0;
            for (int j = 0; j < m; ++j)
                b = b*2 + (colors[starts[j]] != colors[e[j]]);
            buckets[b].push_back(&e);
        }
        for (auto& fiber : buckets) {
            // Each nonsingleton component contributes a factor of at least two.
            if (fiber.size() >= (1u << (best+1))) best = std::max(best, count(fiber));
            fiber.clear();
        }
    }

    int solve() {
        for (int mask = 0; mask < (1 << (n-2)); ++mask) {
            m = 0;
            for (int i = 1; i <= n-2; ++i)
                if ((mask >> (i-1)) & 1) starts[m++] = i;
            if (m < 2*(best+1)) continue;
            // A residual odd arrival before n can only follow a missing start.
            int missing = (((1 << (n-2))-1) ^ mask) << 1;
            odd = 0;
            do {
                lists.clear();
                enumerate(1, Row{}, 0, 0);
                if (lists.size() >= (1u << (best+1))) {
                    buckets.resize(1 << m);
                    probe(1, 0);
                }
                odd = (odd-missing) & missing;
            } while (odd);
        }
        return best;
    }
};

int main(int argc, char** argv) {
    int stop = argc == 2 ? std::atoi(argv[1]) : 10;
    if (stop < 2 || stop > 12) return 2;
    for (int n = 2; n <= stop; ++n) {
        Search s{};
        s.n = n;
        int result = s.solve();
        std::cout << n << " components " << result << " increase "
                  << std::max(0, result-1) << std::endl;
        if (result != (n < 4 ? 0 : n/3)) return 1;
    }
}
