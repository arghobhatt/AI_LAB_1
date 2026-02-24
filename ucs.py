import heapq

def ucs(graph, start, goal):
    pq = [(0, start, [start])]
    visited = set()
    
    while pq:
        cost, node, path = heapq.heappop(pq)
        
        if node == goal:
            return cost, path
        
        if node in visited:
            continue
        
        visited.add(node)
        
        
        for n, w in graph[node].items():
            if n not in visited:
                heapq.heappush(pq, (cost + w, n, path + [n]))
    return None, float("inf")



graph = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'D': 2, 'E': 5},
    'C': {'A': 4, 'F': 3},
    'D': {'B': 2},
    'E': {'B': 5, 'F': 1},
    'F': {'C': 3, 'E': 1}
}

cost, path = ucs(graph, 'A', 'F')
print("Cost:", cost)
print("Path:", path)


