import itertools
import unittest
import networkx as nx
import verify


class TestBiconnectedRootedSubgraphs(unittest.TestCase):
    def test_lemma1_k7(self) -> None:
        for G in nx.graph_atlas_g():
            if G.number_of_nodes() == 7 and nx.is_biconnected(G):
                nodes = list(G.nodes())
                for R in itertools.combinations(nodes, 4):
                    all_sep = all(
                        not nx.is_connected(G.subgraph(set(nodes) - {u, v}))
                        for u, v in itertools.combinations(R, 2)
                    )
                    self.assertFalse(all_sep)

    def test_theorem1_k6_exhaustive(self) -> None:
        for G in nx.graph_atlas_g():
            if G.number_of_nodes() == 6 and nx.is_biconnected(G):
                nodes = list(G.nodes())
                for l in range(1, 7):
                    for S in itertools.combinations(nodes, l):
                        self.assertGreaterEqual(
                            verify.count_conn_containing(G, set(S)),
                            1 + verify.mu(l, 6 - l),
                        )

    def test_delta_bound(self) -> None:
        for q in range(2, 20):
            for L in range(2, 20):
                self.assertGreaterEqual(verify.mu(L, q * L) - verify.mu(L + 1, q * L - 1), q + 1)


if __name__ == "__main__":
    unittest.main()
