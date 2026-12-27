// Transfer across full rows. Costs count the number of footprints begun.
#include "transfer.hpp"
#include <cstdlib>

int main(int argc, char** argv) {
    assert(argc == 2);
    const int m = std::atoi(argv[1]), n = 2*m;
    assert(2 <= m && m <= 8);
    std::vector<Layer> row(n);
    Mask x;
    while (std::cin >> x) {
        int b = std::countr_zero(x);
        assert(b < n && std::popcount(x) <= 8);
        row[b].tiles.push_back(x >> b);
    }
    assert(std::cin.eof());
    row[0].masks.push_back(0);
    while (!row[0].complete())
        for (int j = 0; j < n; ++j) row[j].expand(row[(j+1)%n]);
    for (auto& l : row) {
        assert(l.complete());
        std::vector<Mask>().swap(l.masks);
    }

    // Index zero in layer zero is the empty mask. Save each row vector
    // relative to that entry, with the absolute minimum for an empty cut.
    constexpr int infinity = 100000;
    std::vector<int> v(row[0].offsets.size()-1, infinity);
    v[0] = 0;
    std::vector<std::vector<int>> history{v};
    std::vector<int> seq{0};
    for (int h = 1; h <= 50; ++h) {
        for (int r = 0; r < n; ++r) {
            const auto& l = row[r];
            std::vector<int> w(row[(r+1)%n].offsets.size()-1, infinity);
            for (Id j = 0; j < v.size(); ++j) {
                if (v[j] == infinity) continue;
                int val = v[j] + int(l.offsets[j] >> 31);
                for (Id k = l.offsets[j] & ~start; k < (l.offsets[j+1] & ~start); ++k) {
                    Id t = l.edges[k];
                    w[t] = std::min(w[t], val);
                }
            }
            v.swap(w);
        }
        int d = v[0];
        seq.push_back(seq.back()+d);
        for (int& u : v) {
            assert(u < infinity);
            u -= d;
        }
        for (int j = 0; j < h; ++j) {
            if (history[j] != v) continue;
            std::cout << v.size() << ' ' << j << ' ' << h-j << ' ' << seq[h]-seq[j];
            for (int i = 1; i < h; ++i) std::cout << ' ' << seq[i];
            std::cout << std::endl;
            return 0;
        }
        history.push_back(v);
    }
    std::cerr << "No shift certified within the search window.\n";
    return 1;
}
