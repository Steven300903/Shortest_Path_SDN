import heapq

def dijkstra(graph, source):
    distance = {}
    previous = {}
    Q = []

    for vertex in graph:
        distance[vertex] = float('inf')
        previous[vertex] = None

    distance[source] = 0
    heapq.heappush(Q, (0, source))

    while Q:
        current_distance, U = heapq.heappop(Q)

        if current_distance > distance[U]:
            continue

        for V, weight in graph.get(U, []):
            tempDistance = distance[U] + weight

            if tempDistance < distance.get(V, float('inf')):
                distance[V] = tempDistance
                previous[V] = U
                heapq.heappush(Q, (tempDistance, V))

    return distance, previous


def shortest_path(graph, source, destination):
    distance, previous = dijkstra(graph, source)

    path = []
    current = destination

    # kalau destination tidak terhubung
    if current not in distance or distance[current] == float('inf'):
        return float('inf'), []

    while current is not None:
        path.insert(0, current)
        current = previous[current]

    return distance[destination], path
