from collections import deque


class GraphSearch:
    """Graph search emulation in python, from source
    http://www.python.org/doc/essays/graphs/

    dfs stands for Depth First Search
    bfs stands for Breadth First Search"""

    def __init__(self, graph: dict[str, list[str]]) -> None:
        self.graph = graph

    def find_path_dfs(
        self, start: str, end: str, path: list[str] | None = None
    ) -> list[str] | None:
        path = [start] if path is None else [*path, start]
        if start == end:
            return path
        for node in self.graph.get(start, []):
            if node not in path:
                newpath = self.find_path_dfs(node, end, path)
                if newpath:
                    return newpath
        return None

    def find_all_paths_dfs(
        self, start: str, end: str, path: list[str] | None = None
    ) -> list[list[str]]:
        path = [start] if path is None else [*path, start]
        if start == end:
            return [path]
        paths: list[list[str]] = []
        for node in self.graph.get(start, []):
            if node not in path:
                newpaths = self.find_all_paths_dfs(node, end, path)
                paths.extend(newpaths)
        return paths

    def find_shortest_path_dfs(
        self, start: str, end: str, path: list[str] | None = None
    ) -> list[str] | None:
        path = [start] if path is None else [*path, start]

        if start == end:
            return path
        shortest = None
        for node in self.graph.get(start, []):
            if node not in path:
                newpath = self.find_shortest_path_dfs(node, end, path)
                if newpath:
                    if not shortest or len(newpath) < len(shortest):
                        shortest = newpath
        return shortest

    def find_shortest_path_bfs(self, start: str, end: str) -> list[str] | None:
        """
        Return a shortest path from start to end, or None if end is unreachable.

        >>> GraphSearch({}).find_shortest_path_bfs("A", "A")
        ['A']
        >>> graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"]}
        >>> GraphSearch(graph).find_shortest_path_bfs("A", "D")
        ['A', 'B', 'D']
        """
        if start == end:
            return [start]

        queue = deque([start])
        # The first predecessor recorded for each node gives a shortest path.
        edge_to = {start: start}
        while queue:
            value = queue.popleft()
            for node in self.graph.get(value, []):
                if node in edge_to:
                    continue
                edge_to[node] = value
                if node == end:
                    path = [end]
                    while path[-1] != start:
                        path.append(edge_to[path[-1]])
                    path.reverse()
                    return path
                queue.append(node)
        return None


def main():
    """
    # example of graph usage
    >>> graph = {
    ...     'A': ['B', 'C'],
    ...     'B': ['C', 'D'],
    ...     'C': ['D', 'G'],
    ...     'D': ['C'],
    ...     'E': ['F'],
    ...     'F': ['C'],
    ...     'G': ['E'],
    ...     'H': ['C']
    ... }

    # initialization of new graph search object
    >>> graph_search = GraphSearch(graph)

    >>> print(graph_search.find_path_dfs('A', 'D'))
    ['A', 'B', 'C', 'D']

    # start the search somewhere in the middle
    >>> print(graph_search.find_path_dfs('G', 'F'))
    ['G', 'E', 'F']

    # unreachable node
    >>> print(graph_search.find_path_dfs('C', 'H'))
    None

    # non existing node
    >>> print(graph_search.find_path_dfs('C', 'X'))
    None

    >>> print(graph_search.find_all_paths_dfs('A', 'D'))
    [['A', 'B', 'C', 'D'], ['A', 'B', 'D'], ['A', 'C', 'D']]
    >>> print(graph_search.find_shortest_path_dfs('A', 'D'))
    ['A', 'B', 'D']
    >>> print(graph_search.find_shortest_path_dfs('A', 'F'))
    ['A', 'C', 'G', 'E', 'F']

    # reuse the same path prefix across searches
    >>> prefix = ['A']
    >>> graph_search.find_path_dfs('B', 'D', prefix)
    ['A', 'B', 'C', 'D']
    >>> graph_search.find_all_paths_dfs('B', 'D', prefix)
    [['A', 'B', 'C', 'D'], ['A', 'B', 'D']]
    >>> graph_search.find_shortest_path_dfs('B', 'D', prefix)
    ['A', 'B', 'D']
    >>> prefix
    ['A']

    >>> print(graph_search.find_shortest_path_bfs('A', 'D'))
    ['A', 'B', 'D']
    >>> print(graph_search.find_shortest_path_bfs('A', 'F'))
    ['A', 'C', 'G', 'E', 'F']

    # start the search somewhere in the middle
    >>> print(graph_search.find_shortest_path_bfs('G', 'F'))
    ['G', 'E', 'F']

    # unreachable node
    >>> print(graph_search.find_shortest_path_bfs('A', 'H'))
    None

    # non existing node
    >>> print(graph_search.find_shortest_path_bfs('A', 'X'))
    None
    """


if __name__ == "__main__":
    import doctest

    doctest.testmod()
