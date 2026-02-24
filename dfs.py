def dfs(graph, start):
    visited = set()
    stack = [start]

    while stack:
        node = stack.pop()
        if node not in visited:
            print(node, end=' ')
            visited.add(node)

            for neighbour in reversed(graph[node]):
                if neighbour not in visited:
                    stack.append(neighbour)

graph = {
    '0': ['1', '2', '3'],
    '1': ['0'],
    '2': ['0', '3', '4'],
    '3': ['0', '2'],
    '4': ['2']
}

print("DFS Traversal:")
dfs(graph, '0')