from collections import deque

class Graph:
    """A basic graph implementation using an Adjacency List."""
    def __init__(self):
        self.adj_list = {}

    def add_node(self, node):
        """Add a new node to the graph if it doesn't already exist."""
        if node not in self.adj_list:
            self.adj_list[node] = []

    def add_edge(self, node1, node2, directed=False):
        """Add an edge between two nodes."""
        self.add_node(node1)
        self.add_node(node2)
        
        self.adj_list[node1].append(node2)
        if not directed:
            self.adj_list[node2].append(node1)

    def bfs(self, start_node):
        """Perform Breadth-First Search starting from a given node."""
        visited = set()
        queue = deque([start_node])
        result = []

        visited.add(start_node)

        while queue:
            current = queue.popleft()
            result.append(current)

            for neighbor in self.adj_list[current]:
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        return result

    def dfs(self, start_node):
        """Perform Depth-First Search starting from a given node."""
        visited = set()
        result = []
        self._dfs_recursive(start_node, visited, result)
        return result

    def _dfs_recursive(self, current, visited, result):
        """Helper for recursive DFS."""
        visited.add(current)
        result.append(current)

        for neighbor in self.adj_list[current]:
            if neighbor not in visited:
                self._dfs_recursive(neighbor, visited, result)

if __name__ == "__main__":
    g = Graph()
    # Create a small graph:
    # 1 -- 2 -- 4
    # |    |
    # 0 -- 3
    g.add_edge(0, 1)
    g.add_edge(0, 3)
    g.add_edge(1, 2)
    g.add_edge(2, 4)
    g.add_edge(3, 2)

    print(f"BFS starting from 0: {g.bfs(0)}")
    print(f"DFS starting from 0: {g.dfs(0)}")
