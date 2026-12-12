class Vertex:

    def __init__(self, val):
        self.Value = val
        self.Hit = False

class SimpleGraph:

    def __init__(self, size):
        self.max_vertex = size
        self.m_adjacency = [[0] * size for _ in range(size)]
        self.vertex = [None] * size

    def AddVertex(self, v):
        for index in range(self.max_vertex):
            if self.vertex[index] is None:
                self.vertex[index] = Vertex(v)
                return

    def RemoveVertex(self, v):
        self.vertex[v] = None

        for index in range(self.max_vertex):
            self.m_adjacency[v][index] = 0
            self.m_adjacency[index][v] = 0

    def IsEdge(self, v1, v2):
        return self.m_adjacency[v1][v2] == 1

    def AddEdge(self, v1, v2):
        self.m_adjacency[v1][v2] = 1
        self.m_adjacency[v2][v1] = 1

    def RemoveEdge(self, v1, v2):
        self.m_adjacency[v1][v2] = 0
        self.m_adjacency[v2][v1] = 0

    def DepthFirstSearch(self, VFrom, VTo):
        self._reset_hits()

        if not self._is_valid_index(VFrom) or not self._is_valid_index(VTo):
            return []

        stack = []
        current = VFrom
        self.vertex[current].Hit = True
        stack.append(current)

        while len(stack) > 0:
            if self.m_adjacency[current][VTo] == 1:
                stack.append(VTo)
                return [self.vertex[index] for index in stack]

            next_index = self._find_unvisited_neighbour(current)

            if next_index is not None:
                current = next_index
                self.vertex[current].Hit = True
                stack.append(current)
                continue

            stack.pop()

            if len(stack) == 0:
                break

            current = stack[-1]
            self.vertex[current].Hit = True

        return []

    def BreadthFirstSearch(self, VFrom, VTo):
        self._reset_hits()

        if not self._is_valid_index(VFrom) or not self._is_valid_index(VTo):
            return []

        if VFrom == VTo:
            return [self.vertex[VFrom]]

        previous = [None] * self.max_vertex
        queue = Queue()
        current = VFrom
        self.vertex[current].Hit = True

        while True:
            next_index = self._find_unvisited_neighbour(current)

            if next_index is None:
                if queue.size() == 0:
                    return []

                current = queue.dequeue()
                continue

            previous[next_index] = current

            if next_index == VTo:
                return self._build_path(previous, VFrom, VTo)

            self.vertex[next_index].Hit = True
            queue.enqueue(next_index)

    def _build_path(self, previous, VFrom, VTo):
        path = [VTo]

        while path[-1] != VFrom:
            path.append(previous[path[-1]])

        path.reverse()

        return [self.vertex[index] for index in path]

    def _reset_hits(self):
        for vertex in self.vertex:
            if vertex is not None:
                vertex.Hit = False

    def _is_valid_index(self, index):
        return 0 <= index < self.max_vertex and self.vertex[index] is not None

    def _find_unvisited_neighbour(self, index):
        for neighbour in range(self.max_vertex):
            if self.m_adjacency[index][neighbour] != 1:
                continue

            if self.vertex[neighbour] is not None and not self.vertex[neighbour].Hit:
                return neighbour

        return None


class Queue:

    def __init__(self):
        self.items = []
        self.head = 0

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if self.size() == 0:
            return None

        item = self.items[self.head]
        self.head += 1

        return item

    def size(self):
        return len(self.items) - self.head
