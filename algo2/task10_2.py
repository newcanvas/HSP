from task10 import SimpleGraph

'''
Задание 10.
Задача 1.
Проверка, будет ли текущий неориентированный граф связным (через DFS со стеком).
Временная сложность: O(V^2), пространственная: O(V).
'''
def IsConnected(self):
    for vertex in self.vertex:
        if vertex is not None:
            vertex.Hit = False

    existing = [index for index in range(self.max_vertex) if self.vertex[index] is not None]

    if len(existing) == 0:
        return True

    start = existing[0]
    self.vertex[start].Hit = True
    stack = [start]
    visited_count = 1

    while len(stack) > 0:
        current = stack.pop()

        for neighbour in range(self.max_vertex):
            if self.m_adjacency[current][neighbour] != 1:
                continue

            if self.vertex[neighbour] is None or self.vertex[neighbour].Hit:
                continue

            self.vertex[neighbour].Hit = True
            visited_count += 1
            stack.append(neighbour)

    return visited_count == len(existing)

SimpleGraph.IsConnected = IsConnected


'''
Задание 10.
Задача 2.
Длина самого длинного простого пути (без повторяющихся вершин) в ориентированном графе.
Временная сложность в худшем случае O(V!), пространственная: O(V).
'''
class DirectedGraph(SimpleGraph):

    def IsEdge(self, v1, v2):
        return self.m_adjacency[v1][v2] == 1

    def AddEdge(self, v1, v2):
        self.m_adjacency[v1][v2] = 1

    def RemoveEdge(self, v1, v2):
        self.m_adjacency[v1][v2] = 0

    def LongestSimplePath(self):
        on_path = [False] * self.max_vertex
        longest = 0

        for start in range(self.max_vertex):
            if self.vertex[start] is None:
                continue

            on_path[start] = True
            longest = max(longest, self._longest_from(start, on_path))
            on_path[start] = False

        return longest

    def _longest_from(self, current, on_path):
        longest = 0

        for neighbour in range(self.max_vertex):
            if self.m_adjacency[current][neighbour] != 1:
                continue

            if self.vertex[neighbour] is None or on_path[neighbour]:
                continue

            on_path[neighbour] = True
            longest = max(longest, 1 + self._longest_from(neighbour, on_path))
            on_path[neighbour] = False

        return longest


'''
Рефлексия.
2. Направленный граф я сделала не так, как рекомендовано. Матрицу я не урезала до
одной треугольной части: AddEdge ставит единицу только в ячейку [v1][v2],
и направление ребра задаётся порядком аргументов, а не тем, у какой вершины индекс
меньше. Рекомендованный вариант с нулями на главной диагонали проще, если петли по условию не нужны.

Проверка на циклы совпадает с рекомендованной: три цвета, DFS запускается из каждой
непосещённой вершины, и если найдено ребро в грей-вершину, то цикл есть.
'''
