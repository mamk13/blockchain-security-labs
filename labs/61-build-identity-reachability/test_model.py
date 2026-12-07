import itertools
import unittest
from model import Policy, exposure, admit_build, unsafe_direct_only

class ReachabilityTests(unittest.TestCase):
    def policy(self, edges=(), reads=(('signer', 'key'),)):
        return Policy(frozenset(('build', 'ops', 'signer')), frozenset(edges), frozenset(reads))

    def test_indirect_negative_control(self):
        p = self.policy((('build', 'ops'), ('ops', 'signer')))
        self.assertTrue(unsafe_direct_only(p, 'build', frozenset(('key',))))
        self.assertFalse(admit_build(p, 'build', frozenset(('key',))))
        self.assertEqual(exposure(p, 'build', frozenset(('key',))), (('build', 'ops', 'signer'), 'key'))

    def test_direct_and_disconnected(self):
        p = self.policy(reads=(('build', 'key'),))
        self.assertEqual(exposure(p, 'build', frozenset(('key',))), (('build',), 'key'))
        self.assertTrue(admit_build(self.policy(), 'build', frozenset(('key',))))

    def test_cycle_and_shortest_witness(self):
        p = self.policy((('build', 'ops'), ('ops', 'build'), ('ops', 'signer'), ('build', 'signer')))
        self.assertEqual(exposure(p, 'build', frozenset(('key',))), (('build', 'signer'), 'key'))

    def test_resource_scope_is_explicit(self):
        p = self.policy((('build', 'signer'),))
        self.assertTrue(admit_build(p, 'build', frozenset(('database',))))
        self.assertFalse(admit_build(p, 'build', frozenset(('key', 'database'))))

    def test_cut_one_edge_closes_this_path_only(self):
        p = self.policy((('build', 'ops'),))
        self.assertTrue(admit_build(p, 'build', frozenset(('key',))))

    def test_invalid_fixtures(self):
        with self.assertRaises(ValueError):
            self.policy((('build', 'missing'),))
        with self.assertRaises(ValueError):
            exposure(self.policy(), 'missing', frozenset(('key',)))
        with self.assertRaises(ValueError):
            self.policy(reads=(('missing', 'key'),))

    def test_policy_snapshots_mutable_input_collections(self):
        edges = {('build', 'ops')}
        p = Policy({'build', 'ops', 'signer'}, edges, {('signer', 'key')})
        edges.add(('ops', 'signer'))
        self.assertTrue(admit_build(p, 'build', frozenset(('key',))))
        self.assertEqual(p.delegates, frozenset((('build', 'ops'),)))

    def test_all_three_identity_graphs_against_matrix_closure(self):
        names = ('build', 'ops', 'signer')
        possible = list(itertools.permutations(range(3), 2))
        for bits in range(1 << len(possible)):
            matrix = [[i == j for j in range(3)] for i in range(3)]
            edges = []
            for bit, (i, j) in enumerate(possible):
                if bits & (1 << bit):
                    matrix[i][j] = True
                    edges.append((names[i], names[j]))
            for k in range(3):
                for i in range(3):
                    for j in range(3):
                        matrix[i][j] |= matrix[i][k] and matrix[k][j]
            for reader in range(3):
                p = self.policy(edges, ((names[reader], 'key'),))
                self.assertEqual(not admit_build(p, 'build', frozenset(('key',))), matrix[0][reader])
                witness = exposure(p, 'build', frozenset(('key',)))
                if witness:
                    path, resource = witness
                    self.assertEqual(path[0], 'build')
                    self.assertEqual(path[-1], names[reader])
                    self.assertEqual(resource, 'key')
                    self.assertTrue(all(edge in p.delegates for edge in zip(path, path[1:])))

if __name__ == '__main__':
    unittest.main()
