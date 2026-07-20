from collections import defaultdict

def shortest_path(data_link, source, destination): # Implementasi Algoritma Bellman-Ford
    
    # Ambil semua node unik
    vertices = set()
    for u, v, w in data_link:
        vertices.add(u)
        vertices.add(v)
        
    # Inisialisasi jarak dan previous
    distance = {v: float('inf') for v in vertices}
    previous = {v: None for v in vertices}
    
    distance[source] = 0
    
    # Relax edge sebanyak |V| - 1 kali
    for _ in range(len(vertices) - 1):
        for u, v, w in data_link:
            if distance[u] != float('inf') and distance[u] + w < distance[v]:
                distance[v] = distance[u] + w
                previous[v] = u
                
    # Cek negative cycle
    for u, v, w in data_link:
        if distance[u] != float('inf') and distance[u] + w < distance[v]:
            return "Graph contains negative cycle"
            
    # Rekonstruksi path
    path = []
    current = destination
    
    while current is not None:
        path.insert(0, current)
        current = previous[current]
        
    if distance[destination] == float('inf'):
        return "no more graph"
        
    return distance[destination], tuple(path)
