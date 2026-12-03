import unittest

from task10 import SimpleGraph
from task10_2 import DirectedGraph


def make_graph(size, edges, values=None):
    graph = SimpleGraph(size)
    for value in values if values is not None else range(size):
        graph.AddVertex(value)
    for v1, v2 in edges:
        graph.AddEdge(v1, v2)
    return graph


def make_directed(size, edges):
    graph = DirectedGraph(size)
    for value in range(size):
        graph.AddVertex(value)
    for v1, v2 in edges:
        graph.AddEdge(v1, v2)
    return graph


def values(path):
    return [vertex.Value for vertex in path]


def is_valid_path(graph, path, v_from, v_to):
    if len(path) == 0:
        return False
    if path[0] is not graph.vertex[v_from] or path[-1] is not graph.vertex[v_to]:
        return False
    indexes = [graph.vertex.index(vertex) for vertex in path]
    return all(graph.IsEdge(a, b) for a, b in zip(indexes, indexes[1:]))


class TestVertex(unittest.TestCase):

    def test_new_vertex_is_not_hit(self):
        graph = make_graph(1, [])

        self.assertFalse(graph.vertex[0].Hit)


class TestDepthFirstSearch(unittest.TestCase):

    def setUp(self):
        self.graph = make_graph(
            6,
            [(0, 1), (0, 2), (0, 3), (1, 3), (1, 4), (2, 3), (3, 4)],
            ['A', 'B', 'C', 'D', 'E', 'F'],
        )

    def test_path_to_neighbour(self):
        path = self.graph.DepthFirstSearch(0, 1)

        self.assertEqual(values(path), ['A', 'B'])

    def test_path_found_through_depth(self):
        path = self.graph.DepthFirstSearch(0, 4)

        self.assertEqual(values(path), ['A', 'B', 'E'])
        self.assertTrue(is_valid_path(self.graph, path, 0, 4))

    def test_path_in_reverse_direction(self):
        path = self.graph.DepthFirstSearch(4, 2)

        self.assertTrue(is_valid_path(self.graph, path, 4, 2))

    def test_returns_vertex_objects(self):
        path = self.graph.DepthFirstSearch(0, 4)

        self.assertIs(path[0], self.graph.vertex[0])
        self.assertIs(path[-1], self.graph.vertex[4])

    def test_no_path_to_isolated_vertex(self):
        self.assertEqual(self.graph.DepthFirstSearch(0, 5), [])

    def test_no_path_from_isolated_vertex(self):
        self.assertEqual(self.graph.DepthFirstSearch(5, 0), [])

    def test_backtracking_from_dead_end(self):
        graph = make_graph(5, [(0, 1), (1, 2), (0, 3), (3, 4)])

        path = graph.DepthFirstSearch(0, 4)

        self.assertEqual(values(path), [0, 3, 4])

    def test_long_chain(self):
        graph = make_graph(5, [(0, 1), (1, 2), (2, 3), (3, 4)])

        self.assertEqual(values(graph.DepthFirstSearch(0, 4)), [0, 1, 2, 3, 4])

    def test_cycle_does_not_loop_forever(self):
        graph = make_graph(5, [(0, 1), (1, 2), (2, 0), (3, 4)])

        self.assertEqual(graph.DepthFirstSearch(0, 4), [])

    def test_repeated_search_resets_hit(self):
        self.assertEqual(values(self.graph.DepthFirstSearch(0, 4)), ['A', 'B', 'E'])
        self.assertEqual(values(self.graph.DepthFirstSearch(0, 4)), ['A', 'B', 'E'])

    def test_path_disappears_after_removing_edges(self):
        self.graph.RemoveEdge(1, 4)
        self.graph.RemoveEdge(3, 4)

        self.assertEqual(self.graph.DepthFirstSearch(0, 4), [])

    def test_path_avoids_removed_vertex(self):
        self.graph.RemoveVertex(1)

        path = self.graph.DepthFirstSearch(0, 4)

        self.assertEqual(values(path), ['A', 'C', 'D', 'E'])

    def test_search_to_removed_vertex(self):
        self.graph.RemoveVertex(4)

        self.assertEqual(self.graph.DepthFirstSearch(0, 4), [])

    def test_search_from_removed_vertex(self):
        self.graph.RemoveVertex(0)

        self.assertEqual(self.graph.DepthFirstSearch(0, 4), [])

    def test_search_in_empty_graph(self):
        graph = SimpleGraph(3)

        self.assertEqual(graph.DepthFirstSearch(0, 1), [])


class TestIsConnected(unittest.TestCase):

    def test_empty_graph_is_connected(self):
        self.assertTrue(SimpleGraph(3).IsConnected())

    def test_single_vertex_is_connected(self):
        self.assertTrue(make_graph(1, []).IsConnected())

    def test_two_isolated_vertices(self):
        self.assertFalse(make_graph(2, []).IsConnected())

    def test_chain_is_connected(self):
        self.assertTrue(make_graph(4, [(0, 1), (1, 2), (2, 3)]).IsConnected())

    def test_star_is_connected(self):
        self.assertTrue(make_graph(5, [(0, 1), (0, 2), (0, 3), (0, 4)]).IsConnected())

    def test_cycle_is_connected(self):
        self.assertTrue(make_graph(3, [(0, 1), (1, 2), (2, 0)]).IsConnected())

    def test_two_components(self):
        self.assertFalse(make_graph(4, [(0, 1), (2, 3)]).IsConnected())

    def test_isolated_vertex_in_the_middle(self):
        self.assertFalse(make_graph(3, [(0, 2)]).IsConnected())

    def test_disconnected_after_removing_bridge(self):
        graph = make_graph(4, [(0, 1), (1, 2), (2, 3)])

        graph.RemoveEdge(1, 2)

        self.assertFalse(graph.IsConnected())

    def test_connected_after_removing_isolated_vertex(self):
        graph = make_graph(3, [(0, 1)])

        graph.RemoveVertex(2)

        self.assertTrue(graph.IsConnected())

    def test_free_slots_are_ignored(self):
        graph = SimpleGraph(5)
        graph.AddVertex(0)
        graph.AddVertex(1)
        graph.AddEdge(0, 1)

        self.assertTrue(graph.IsConnected())


class TestLongestSimplePath(unittest.TestCase):

    def test_empty_graph(self):
        self.assertEqual(DirectedGraph(3).LongestSimplePath(), 0)

    def test_no_edges(self):
        self.assertEqual(make_directed(3, []).LongestSimplePath(), 0)

    def test_single_edge(self):
        self.assertEqual(make_directed(2, [(0, 1)]).LongestSimplePath(), 1)

    def test_chain(self):
        graph = make_directed(4, [(0, 1), (1, 2), (2, 3)])

        self.assertEqual(graph.LongestSimplePath(), 3)

    def test_direction_matters(self):
        # 0 -> 1 <- 2: путь длины 2 по направлению рёбер не существует
        graph = make_directed(3, [(0, 1), (2, 1)])

        self.assertEqual(graph.LongestSimplePath(), 1)

    def test_self_loop_is_ignored(self):
        self.assertEqual(make_directed(1, [(0, 0)]).LongestSimplePath(), 0)

    def test_two_vertex_cycle(self):
        self.assertEqual(make_directed(2, [(0, 1), (1, 0)]).LongestSimplePath(), 1)

    def test_cycle_is_walked_once(self):
        graph = make_directed(3, [(0, 1), (1, 2), (2, 0)])

        self.assertEqual(graph.LongestSimplePath(), 2)

    def test_greedy_choice_is_not_enough(self):
        graph = make_directed(5, [(0, 1), (0, 2), (2, 3), (3, 4)])

        self.assertEqual(graph.LongestSimplePath(), 3)

    def test_path_starts_not_from_first_vertex(self):
        graph = make_directed(4, [(3, 2), (2, 1), (1, 0)])

        self.assertEqual(graph.LongestSimplePath(), 3)

    def test_cycle_with_exit(self):
        graph = make_directed(5, [(0, 1), (1, 2), (2, 0), (2, 3), (3, 4)])

        self.assertEqual(graph.LongestSimplePath(), 4)

    def test_complete_graph_visits_all_vertices(self):
        edges = [(a, b) for a in range(4) for b in range(4) if a != b]

        self.assertEqual(make_directed(4, edges).LongestSimplePath(), 3)

    def test_removed_vertex_breaks_path(self):
        graph = make_directed(4, [(0, 1), (1, 2), (2, 3)])

        graph.RemoveVertex(1)

        self.assertEqual(graph.LongestSimplePath(), 1)


if __name__ == '__main__':
    unittest.main()
