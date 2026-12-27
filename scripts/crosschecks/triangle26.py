"""Exploratory Q18 replay. Local compatibility on T26 does not imply a partition.

Reuse the published catalogue and tip generator. Replace the full-board search
with a memoized search on a compact view of one side, up to 124 bits.
"""

import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "problems" if (ROOT / "problems").is_dir() else ROOT

SIDE = r"""
#include <bit>
#include <cstdint>
using Small = __uint128_t;

struct Hash {
    size_t operator()(Small x) const {
        return hash<uint64_t>()(uint64_t(x)) ^ (hash<uint64_t>()(uint64_t(x >> 64)) << 1);
    }
};

struct Fill {
    vector<int> positions;
    vector<vector<Small>> choices;
    unordered_map<Small,bool,Hash> memo;
    Small required;

    Small project(const Mask &m) const {
        Small out = 0;
        for (size_t j=0; j<positions.size(); ++j)
            if (m[positions[j]]) out |= Small(1)<<j;
        return out;
    }
    Fill(const Board &b, Mask core, Mask target, Mask view) {
        // Put the target first so its first free bit gives a branching cell.
        assert(view.count()<=128 && target.count()<128 && (target&~view).none());
        for (int z=0; z<b.n; ++z)
            for (int i=0; i<b.N; ++i)
                if (target[i] && b.pos[i][2]==z) positions.push_back(i);
        choices.resize(positions.size());
        required = (Small(1)<<positions.size())-1;
        for (int i=0; i<b.N; ++i)
            if (view[i] && !target[i]) positions.push_back(i);
        for (const auto &[m,d]:b.tiles) if (!d && (m&core).none() && (m&target).any()) {
            assert((m&~view).none());
            Small tile = project(m);
            for (size_t j=0; j<choices.size(); ++j)
                if ((tile>>j)&1) choices[j].push_back(tile);
        }
    }
    bool possible(Small used) {
        Small gap = required & ~used;
        if (!gap) return true;
        auto it=memo.find(used);
        if (it!=memo.end()) return it->second;
        int i=uint64_t(gap) ? countr_zero(uint64_t(gap)) : 64+countr_zero(uint64_t(gap>>64));
        bool found=false;
        for (Small tile:choices[i])
            if (!(tile&used) && possible(used|tile)) {found=true; break;}
        if (memo.size()>=4000000) memo.clear(); // Evict cached answers only.
        memo.emplace(used,found);
        return found;
    }
};

int main() {
    Board b(26);
    auto a=b.tip(0,12), y=b.tip(1,12), c=b.tip(2,12);
    Mask core=a|y|c, old;
    auto ab=b.band(2,7), bc=b.band(0,7), ca=b.band(1,7);
    for (const auto &[m,d]:b.tiles) {
        assert((m&a).none() || (m&y).none());
        assert((m&c).none() || (m&ab).none());
        if (d && (m&core).none())
            assert((m&ab).none() || (m&bc).none() || (m&ca).none());
    }
    auto profiles=b.profiles(12,4);
    for (int i=0; i<4; ++i) assert(profiles[i].empty());
    assert(profiles[4].size()==310075);
    vector<Mask> turned;
    for (const auto &p:profiles[4]) turned.push_back(b.turn(p));

    vector<pair<Mask,Mask>> live={{Mask(),Mask()}};
    int width=2;
    for (size_t expected:{17637,39264,90034,60494,135850}) {
        Mask target=b.band(2,++width)&~core, view=target;
        for (const auto &[m,d]:b.tiles)
            if (!d && (m&core).none() && (m&target).any()) view|=m;
        assert((old&~view).none());
        Fill fill(b,core,target,view);
        // A wider compatible pair must restrict to a previous survivor.
        unordered_map<Mask,unordered_set<Mask>> left,right;
        for (auto &p:profiles[4]) left[p&old].insert(p&view);
        for (auto &p:turned) right[p&old].insert(p&view);
        vector<pair<Mask,Mask>> next;
        for (const auto &[x,y]:live)
            for (const auto &p:left.at(x)) for (const auto &q:right.at(y))
                if ((p&q).none() && fill.possible(fill.project(p|q))) next.emplace_back(p,q);
        live.swap(next);
        cout<<"Width "<<width<<", compatible ordered trace pairs "<<live.size()<<endl;
        assert(live.size()==expected);
        old=view;
    }
    cout<<"Inconclusive. Neither a cover nor an exclusion for 91 stacks."<<endl;
}
"""


def main():
    source = (BASE / "triangular-stacks" / "exclude.cpp").read_text()
    prefix, marker, _ = source.partition("struct Search {")
    if not marker or "struct Board {" not in prefix:
        raise ValueError("Check the triangular-stacks catalogue interface")
    with TemporaryDirectory() as tmp:
        exe = Path(tmp) / "experiment"
        subprocess.run(
            [
                "g++",
                "-O3",
                "-std=c++20",
                "-Wall",
                "-Wextra",
                "-Werror",
                "-x",
                "c++",
                "-",
                "-o",
                str(exe),
            ],
            input=prefix + SIDE,
            text=True,
            check=True,
        )
        subprocess.run([exe], check=True)


if __name__ == "__main__":
    main()
