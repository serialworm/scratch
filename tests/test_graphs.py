from dsa_python.data_structures.graphs.graph import Graph

def test_graph_traversal():
    g = Graph()
    # 0 -> 1 -> 2
    # |    |
    # V    V
    # 3 -> 4
    g.add_edge(0, 1)
    g.add_edge(0, 3)
    g.add_edge(1, 2)
    g.add_edge(1, 4)
    g.add_edge(3, 4)

    # BFS: Layer by layer
    # Starting from 0, it should visit neighbors (1, 3) first, then their neighbors
    bfs_res = g.bfs(0)
    assert bfs_res[0] == 0
    assert set(bfs_res[1:3]) == {1, 3}
    assert set(bfs_res[3:5]) == {2, 4}

    # DFS: Deepest path first
    dfs_res = g.dfs(0)
    assert dfs_res[0] == 0
    assert len(dfs_res) == 5

if __name__ == "__main__":
    test_graph_traversal()
    print("Graph tests passed!")
