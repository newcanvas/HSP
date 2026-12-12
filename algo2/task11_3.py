import unittest

from task11 import Queue
from task11_2 import SimpleGraph


def make_graph(size, edges, values=None):
    graph = SimpleGraph(size)
    for value in values if values is not None else range(size):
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


def cycle_vertices(cycle):
    return frozenset(v1 for v1, _ in cycle)


class TestQueue(unittest.TestCase):

    def test_fifo_order(self):
        queue = Queue()
        for item in [1, 2, 3]:
            queue.enqueue(item)

        self.assertEqual([queue.dequeue() for _ in range(3)], [1, 2, 3])

    def test_size(self):
        queue = Queue()
        queue.enqueue(1)
        queue.enqueue(2)
        queue.dequeue()

        self.assertEqual(queue.size(), 1)

    def test_dequeue_from_empty(self):
        self.assertIsNone(Queue().dequeue())


class TestBreadthFirstSearch(unittest.TestCase):

    def setUp(self):
        self.graph = make_graph(
            6,
            [(0, 1), (0, 2), (0, 3), (1, 3), (1, 4), (2, 3), (3, 4)],
            ['A', 'B', 'C', 'D', 'E', 'F'],
        )

    def test_path_to_neighbour(self):
        self.assertEqual(values(self.graph.BreadthFirstSearch(0, 1)), ['A', 'B'])

    def test_shortest_path(self):
        path = self.graph.BreadthFirstSearch(0, 4)

        self.assertEqual(values(path), ['A', 'B', 'E'])
        self.assertTrue(is_valid_path(self.graph, path, 0, 4))

    def test_bfs_shorter_than_dfs(self):
        # DFS уходит в глубину по цепочке 0-1-2-3-4, BFS находит прямое ребро 0-4
        graph = make_graph(5, [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)])

        self.assertEqual(len(graph.DepthFirstSearch(0, 3)), 4)
        self.assertEqual(values(graph.BreadthFirstSearch(0, 3)), [0, 4, 3])

    def test_path_in_reverse_direction(self):
        path = self.graph.BreadthFirstSearch(4, 2)

        self.assertEqual(len(path), 3)
        self.assertTrue(is_valid_path(self.graph, path, 4, 2))

    def test_returns_vertex_objects(self):
        path = self.graph.BreadthFirstSearch(0, 4)

        self.assertIs(path[0], self.graph.vertex[0])
        self.assertIs(path[-1], self.graph.vertex[4])

    def test_same_start_and_end(self):
        self.assertEqual(values(self.graph.BreadthFirstSearch(2, 2)), ['C'])

    def test_no_path_to_isolated_vertex(self):
        self.assertEqual(self.graph.BreadthFirstSearch(0, 5), [])

    def test_no_path_from_isolated_vertex(self):
        self.assertEqual(self.graph.BreadthFirstSearch(5, 0), [])

    def test_long_chain(self):
        graph = make_graph(5, [(0, 1), (1, 2), (2, 3), (3, 4)])

        self.assertEqual(values(graph.BreadthFirstSearch(0, 4)), [0, 1, 2, 3, 4])

    def test_cycle_does_not_loop_forever(self):
        graph = make_graph(5, [(0, 1), (1, 2), (2, 0), (3, 4)])

        self.assertEqual(graph.BreadthFirstSearch(0, 4), [])

    def test_shortest_path_in_grid(self):
        # Решётка 3x3, путь из угла в угол занимает 4 ребра
        edges = []
        for row in range(3):
            for col in range(3):
                index = row * 3 + col
                if col < 2:
                    edges.append((index, index + 1))
                if row < 2:
                    edges.append((index, index + 3))
        graph = make_graph(9, edges)

        path = graph.BreadthFirstSearch(0, 8)

        self.assertEqual(len(path), 5)
        self.assertTrue(is_valid_path(graph, path, 0, 8))

    def test_repeated_search_resets_hit(self):
        self.assertEqual(values(self.graph.BreadthFirstSearch(0, 4)), ['A', 'B', 'E'])
        self.assertEqual(values(self.graph.BreadthFirstSearch(0, 4)), ['A', 'B', 'E'])

    def test_path_disappears_after_removing_edges(self):
        self.graph.RemoveEdge(1, 4)
        self.graph.RemoveEdge(3, 4)

        self.assertEqual(self.graph.BreadthFirstSearch(0, 4), [])

    def test_path_avoids_removed_vertex(self):
        self.graph.RemoveVertex(1)

        self.assertEqual(values(self.graph.BreadthFirstSearch(0, 4)), ['A', 'D', 'E'])

    def test_search_to_removed_vertex(self):
        self.graph.RemoveVertex(4)

        self.assertEqual(self.graph.BreadthFirstSearch(0, 4), [])

    def test_search_from_removed_vertex(self):
        self.graph.RemoveVertex(0)

        self.assertEqual(self.graph.BreadthFirstSearch(0, 4), [])

    def test_search_in_empty_graph(self):
        self.assertEqual(SimpleGraph(3).BreadthFirstSearch(0, 1), [])

    def test_index_out_of_range(self):
        self.assertEqual(self.graph.BreadthFirstSearch(0, 10), [])


class TestMaxDistanceInTree(unittest.TestCase):

    def test_empty_graph(self):
        self.assertEqual(SimpleGraph(3).MaxDistanceInTree(), 0)

    def test_single_vertex(self):
        self.assertEqual(make_graph(1, []).MaxDistanceInTree(), 0)

    def test_single_edge(self):
        self.assertEqual(make_graph(2, [(0, 1)]).MaxDistanceInTree(), 1)

    def test_chain(self):
        graph = make_graph(5, [(0, 1), (1, 2), (2, 3), (3, 4)])

        self.assertEqual(graph.MaxDistanceInTree(), 4)

    def test_star(self):
        graph = make_graph(5, [(0, 1), (0, 2), (0, 3), (0, 4)])

        self.assertEqual(graph.MaxDistanceInTree(), 2)

    def test_start_vertex_is_not_on_longest_path(self):
        # Самый длинный путь 3-2-1-4-5-6 не проходит через вершину 0
        graph = make_graph(7, [(0, 1), (1, 2), (2, 3), (1, 4), (4, 5), (5, 6)])

        self.assertEqual(graph.MaxDistanceInTree(), 5)

    def test_longest_path_between_deep_branches(self):
        graph = make_graph(
            9,
            [(0, 1), (0, 2), (1, 3), (3, 4), (4, 5), (2, 6), (6, 7), (0, 8)],
        )

        self.assertEqual(graph.MaxDistanceInTree(), 7)

    def test_free_slots_are_ignored(self):
        graph = SimpleGraph(5)
        for value in range(3):
            graph.AddVertex(value)
        graph.AddEdge(0, 1)
        graph.AddEdge(1, 2)

        self.assertEqual(graph.MaxDistanceInTree(), 2)

    def test_removed_root_vertex(self):
        graph = make_graph(4, [(0, 1), (1, 2), (2, 3)])

        graph.RemoveVertex(0)

        self.assertEqual(graph.MaxDistanceInTree(), 2)


class TestFindAllCycles(unittest.TestCase):

    def test_empty_graph(self):
        self.assertEqual(SimpleGraph(3).FindAllCycles(), [])

    def test_tree_has_no_cycles(self):
        graph = make_graph(5, [(0, 1), (0, 2), (1, 3), (1, 4)])

        self.assertEqual(graph.FindAllCycles(), [])

    def test_single_edge_is_not_a_cycle(self):
        self.assertEqual(make_graph(2, [(0, 1)]).FindAllCycles(), [])

    def test_triangle(self):
        graph = make_graph(3, [(0, 1), (1, 2), (2, 0)])

        self.assertEqual(graph.FindAllCycles(), [[(0, 1), (1, 2), (2, 0)]])

    def test_cycle_is_closed_chain_of_edges(self):
        graph = make_graph(4, [(0, 1), (1, 2), (2, 3), (3, 0)])

        cycle = graph.FindAllCycles()[0]

        self.assertEqual(cycle[0][0], cycle[-1][1])
        for (_, end), (begin, _) in zip(cycle, cycle[1:]):
            self.assertEqual(end, begin)
        for v1, v2 in cycle:
            self.assertTrue(graph.IsEdge(v1, v2))

    def test_two_triangles_sharing_edge(self):
        # Два треугольника 0-1-2 и 1-2-3 с общим ребром 1-2 дают ещё и квадрат 0-1-3-2
        graph = make_graph(4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)])

        cycles = graph.FindAllCycles()

        self.assertEqual(
            {cycle_vertices(cycle) for cycle in cycles},
            {frozenset({0, 1, 2}), frozenset({1, 2, 3}), frozenset({0, 1, 2, 3})},
        )
        self.assertEqual(len(cycles), 3)

    def test_cycles_sorted_by_length_for_each_start(self):
        graph = make_graph(4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)])

        lengths = [len(cycle) for cycle in graph.FindAllCycles()]

        self.assertEqual(lengths, [3, 4, 3])

    def test_complete_graph_k4(self):
        edges = [(a, b) for a in range(4) for b in range(a + 1, 4)]

        cycles = make_graph(4, edges).FindAllCycles()

        # 4 треугольника и 3 различных цикла длины 4
        self.assertEqual(len(cycles), 7)
        self.assertEqual(sorted(len(cycle) for cycle in cycles), [3, 3, 3, 3, 4, 4, 4])

    def test_two_separate_cycles(self):
        graph = make_graph(6, [(0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3)])

        cycles = graph.FindAllCycles()

        self.assertEqual(
            [cycle_vertices(cycle) for cycle in cycles],
            [frozenset({0, 1, 2}), frozenset({3, 4, 5})],
        )

    def test_cycle_with_tail(self):
        graph = make_graph(5, [(0, 1), (1, 2), (2, 3), (3, 1), (3, 4)])

        cycles = graph.FindAllCycles()

        self.assertEqual([cycle_vertices(cycle) for cycle in cycles], [frozenset({1, 2, 3})])

    def test_removed_vertex_breaks_cycle(self):
        graph = make_graph(4, [(0, 1), (1, 2), (2, 3), (3, 0)])

        graph.RemoveVertex(2)

        self.assertEqual(graph.FindAllCycles(), [])


if __name__ == '__main__':
    unittest.main()
