// Height seven. Input pairs (parity, tile bits) are produced by verify.py.
// Compile with g++ -O3 -std=c++20. No numerical solver or rounding.
#ifdef NDEBUG
#error Keep assertions enabled
#endif
#include <array>
#include <bit>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <unordered_map>
#include <vector>

using Mask = std::uint64_t;
using Index = std::size_t;
constexpr int period = 14;

struct Layer {
    std::vector<Mask> tiles, states;
    std::unordered_map<Mask, Index> id;
    // Successors of state j are to[offset[j] ... offset[j+1]).
    std::vector<Index> offset{0}, to;
    std::vector<int> potential;

    Index add(Mask m) {
        auto [it, fresh] = id.emplace(m, states.size());
        if (fresh) states.push_back(m);
        return it->second;
    }

    void expand(Layer& next) {
        while (offset.size() <= states.size()) {
            Mask m = states[offset.size() - 1];
            if (m & 1) {
                to.push_back(next.add(m >> 1));
            } else {
                for (Mask t : tiles)
                    if (!(t & m)) to.push_back(next.add((m | t) >> 1));
            }
            assert(to.size() > offset.back());  // singletons always fit
            offset.push_back(to.size());
        }
    }
};

int main() {
    std::array<Layer, period> layers;
    int parity;
    Mask mask;
    std::set<std::pair<int, Mask>> seen;
    while (std::cin >> parity >> mask) {
        assert((parity == 0 || parity == 1) && mask && std::popcount(mask) <= 8);
        assert(seen.emplace(parity, mask).second);
        int row = std::countr_zero(mask);
        assert(row < 7);
        layers[7 * parity + row].tiles.push_back(mask >> row);
    }
    assert(std::cin.eof() && seen.size() == 734);

    layers[0].add(0);
    while (layers[0].offset.size() <= layers[0].states.size())
        for (int r = 0; r < period; ++r)
            layers[r].expand(layers[(r + 1) % period]);

    Index vertices = 0, edges = 0;
    for (auto& layer : layers) {
        assert(layer.offset.size() == layer.states.size() + 1);
        vertices += layer.states.size();
        edges += layer.to.size();
        layer.id.clear();
        layer.potential.assign(layer.states.size(), 0);
    }
    std::cout << vertices << " states and " << edges << " edges\n";
    assert(vertices == 3430418 && edges == 8752240);

    // Charge 7 for each new tile, subtract 13 once per full column.
    // Repeated relaxation finds a candidate. Only the final check is needed.
    auto sweep = [&](bool verify) {
        Index changes = 0;
        for (int r = 0; r < period; ++r) {
            auto& layer = layers[r];
            auto& dest = layers[(r + 1) % period].potential;
            for (Index j = 0; j < layer.states.size(); ++j) {
                const int cost = (layer.states[j] & 1 ? 0 : 7) - (r == 13 ? 13 : 0);
                const int cap = layer.potential[j] + cost;
                for (Index e = layer.offset[j]; e < layer.offset[j + 1]; ++e) {
                    auto& value = dest.at(layer.to[e]);
                    if (verify) {
                        assert(value <= cap);
                    } else if (value > cap) {
                        value = cap;
                        ++changes;
                    }
                }
            }
        }
        return changes;
    };
    for (int pass = 0; pass < 24; ++pass)
        if (!sweep(false)) break;
    sweep(true);
    std::cout << "Potential checked on every edge. Every closed walk has 7k >= 13m.\n";
}
