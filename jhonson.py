import heapq

# ========================
# BELLMAN-FORD
# ========================
def bellman_ford(graph, V, source):
    dist = [float('inf')] * V
    dist[source] = 0

    for _ in range(V - 1):
        for u in range(V):
            for v, w in graph[u]:
                if dist[u] != float('inf') and dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w

    # Deteksi negative cycle
    for u in range(V):
        for v, w in graph[u]:
            if dist[u] != float('inf') and dist[u] + w < dist[v]:
                raise ValueError("Graph contains negative weight cycle")

    return dist


# ========================
# DIJKSTRA
# ========================
def dijkstra(graph, V, src):
    dist = [float('inf')] * V
    dist[src] = 0
    pq = [(0, src)]

    while pq:
        current_dist, u = heapq.heappop(pq)

        if current_dist > dist[u]:
            continue

        for v, w in graph[u]:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                heapq.heappush(pq, (dist[v], v))

    return dist


# ========================
# JOHNSON ALGORITHM
# ========================
def johnson(graph):
    """
    graph: adjacency list
           graph[u] = [(v, weight), ...]
    return: matrix all-pairs shortest path
    """
    V = len(graph)

    # Tambah node baru q
    new_graph = graph.copy()
    new_graph.append([])  # node q

    for i in range(V):
        new_graph[V].append((i, 0))

    # Step 1: Bellman-Ford
    h = bellman_ford(new_graph, V + 1, V)

    # Step 2: Reweight edges
    reweight_graph = [[] for _ in range(V)]
    for u in range(V):
        for v, w in graph[u]:
            new_w = w + h[u] - h[v]
            reweight_graph[u].append((v, new_w))

    # Step 3: Dijkstra tiap node
    all_pairs = []
    for u in range(V):
        dist = dijkstra(reweight_graph, V, u)

        # Balikin ke bobot asli
        for v in range(V):
            if dist[v] != float('inf'):
                dist[v] = dist[v] - h[u] + h[v]

        all_pairs.append(dist)

    return all_pairs
