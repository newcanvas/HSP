from task11 import SimpleGraph, Queue

'''
Задание 11.
Задача 2.
Расстояние между двумя наиболее удалёнными друг от друга узлами дерева,
которое хранится как неориентированный граф.
Временная сложность: O(V^2), пространственная: O(V).
'''
def MaxDistanceInTree(self):
    existing = [index for index in range(self.max_vertex) if self.vertex[index] is not None]

    if len(existing) == 0:
        return 0

    distances = self._bfs_distances(existing[0])
    farthest = distances.index(max(distances))

    return max(self._bfs_distances(farthest))

def _bfs_distances(self, start):
    distances = [-1] * self.max_vertex
    distances[start] = 0
    queue = Queue()
    queue.enqueue(start)

    while queue.size() > 0:
        current = queue.dequeue()

        for neighbour in range(self.max_vertex):
            if self.m_adjacency[current][neighbour] != 1:
                continue

            if self.vertex[neighbour] is None or distances[neighbour] != -1:
                continue

            distances[neighbour] = distances[current] + 1
            queue.enqueue(neighbour)

    return distances

SimpleGraph.MaxDistanceInTree = MaxDistanceInTree
SimpleGraph._bfs_distances = _bfs_distances


'''
Задание 11.
Задача 3.
Все простые циклы неориентированного графа, найденные с помощью BFS.
Временная сложность в худшем случае экспоненциальная, пространственная тоже.
'''
def FindAllCycles(self):
    cycles = []

    for start in range(self.max_vertex):
        if self.vertex[start] is None:
            continue

        queue = Queue()
        queue.enqueue([start])

        while queue.size() > 0:
            path = queue.dequeue()
            last = path[-1]

            for neighbour in range(start, self.max_vertex):
                if self.m_adjacency[last][neighbour] != 1:
                    continue

                if self.vertex[neighbour] is None:
                    continue

                if neighbour == start:
                    if len(path) >= 3 and path[1] < path[-1]:
                        cycles.append(_path_to_edges(path + [start]))
                    continue

                if neighbour in path:
                    continue

                queue.enqueue(path + [neighbour])

    return cycles

def _path_to_edges(path):
    return [(path[index], path[index + 1]) for index in range(len(path) - 1)]

SimpleGraph.FindAllCycles = FindAllCycles


'''
Рефлексия.
1. Лес из чётных деревьев сделан так же, как рекомендовано: рекурсия возвращает
размер поддерева, и если он чётный, ребро к родителю удаляется. Отличие в том, что
я не увеличиваю счётчик, а сразу складываю в результат пару (родитель, узел)

2. Балансировка совпадает с рекомендованной по идее: in-order обход, а потом
рекурсивное построение из середины отсортированного списка. Но при чётном размере
я выбирала правый средний элемент, а рекомендуется левый, чтобы дерево не смещалось вправо.

3. Подсчёт чётных поддеревьев совпадает с рекомендованным.
'''
