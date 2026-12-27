#pragma once
// Shared transfer for nine.py and rings.py. Use C++20 and keep assertions enabled.
#ifdef NDEBUG
#error Keep assertions enabled.
#endif
#include <algorithm>
#include <array>
#include <bit>
#include <bitset>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <set>
#include <string>
#include <vector>
using Mask = std::uint64_t;
using Id = std::uint32_t;
constexpr int period = 18;
constexpr Id start = 1u << 31;

// A transient index for only the destination layer. Compare full keys on
// collisions. The table size affects speed, never which masks are retained.
struct Index {
    std::vector<Id> slots;
    std::vector<Mask>& keys;

    Id& find(Mask m) {
        std::size_t i = (m * 11995408973635179863ULL) >>
            (64 - std::countr_zero(slots.size()));
        while (slots[i] && keys[slots[i]-1] != m)
            i = (i+1) & (slots.size()-1);
        return slots[i];
    }
    void rebuild(std::size_t n) {
        slots.assign(n, 0);
        for (Id i = 0; i < keys.size(); ++i) find(keys[i]) = i+1;
    }
    explicit Index(std::vector<Mask>& v) : keys(v) {
        rebuild(std::bit_ceil(std::max<std::size_t>(1024, 2*v.size())));
    }
    Id insert(Mask x) {
        Id& entry = find(x);
        if (entry) return entry-1;
        assert(keys.size() < start);
        Id result = keys.size();
        entry = result+1;
        keys.push_back(x);
        if (keys.size()*4 > slots.size()*3) rebuild(2*slots.size());
        return result;
    }
};

struct Layer {
    std::vector<Mask> masks, tiles;
    // The high bit of each starting offset records whether a new tile starts.
    std::vector<Id> offsets{0}, edges;
    bool complete() const { return offsets.size() == masks.size()+1; }
    void expand(Layer& dest) {
        if (complete()) return;
        Index index(dest.masks);
        offsets.reserve(masks.size()+1);
        for (Id j=offsets.size()-1; j<masks.size(); ++j) {
            Mask m = masks[j];
            if (m&1) {
                edges.push_back(index.insert(m>>1));
            } else {
                offsets.back() |= start;
                for (Mask t : tiles)
                    if (!(t&m)) edges.push_back(index.insert((m|t)>>1));
            }
            assert(edges.size() > (offsets.back() & ~start) && edges.size() < start);
            offsets.push_back(edges.size());
        }
    }
};

std::array<Layer,period> layers;
void build() {
    std::set<std::pair<int,Mask>> seen;
    int p;
    Mask m;
    while (std::cin >> p >> m) {
        assert((p==0 || p==1) && m && std::popcount(m)<=8);
        int j = std::countr_zero(m);
        assert(j<9 && seen.emplace(p,m).second);
        layers[9*p+j].tiles.push_back(m>>j);
    }
    assert(std::cin.eof() && seen.size()==1006);
    layers[0].masks.push_back(0);
    while (!layers[0].complete())
        for (int r=0; r<period; ++r)
            layers[r].expand(layers[(r+1)%period]);
    std::size_t states=0, edges=0;
    for (auto& a : layers) {
        assert(a.complete());
        states += a.masks.size();
        edges += a.edges.size();
        std::vector<Mask>().swap(a.masks);
    }
    std::cout << states << " states and " << edges << " edges" << std::endl;
    assert(states==172268488 && edges==445608447);
}


using Costs = std::array<std::vector<int>,period>;
