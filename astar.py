import heapq

def a_star(graph, start, goal, h):
    # priority queue: (f_cost, g_cost, node, path)
    pq = [(h[start], 0, start, [start])]
    visited = set()

    while pq:
        f, g, node, path = heapq.heappop(pq)

        if node == goal:
            return g, path

        if node in visited:
            continue
        visited.add(node)

        for neighbor, cost in graph[node].items():
            if neighbor not in visited:
                new_g = g + cost
                new_f = new_g + h[neighbor]
                heapq.heappush(pq, (new_f, new_g, neighbor, path + [neighbor]))

    return float("inf"), None


# Graph
graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'D': 3, 'E': 5},
    'C': {'E': 8},
    'D': {'G': 1},
    'E': {'G': 2},
    'G': {}
}

# Heuristic
h = {
    'A': 10,
    'B': 6,
    'C': 7,
    'D': 3,
    'E': 2,
    'G': 0
}

cost, path = a_star(graph, 'A', 'G', h)
print("Cost:", cost)
print("Path:", path)