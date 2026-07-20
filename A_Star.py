from collections import defaultdict

def a_star(graph, heuristic, start, goal):
    open_set = {start}
    closed_set = set()
    
    g = defaultdict(lambda: float('inf'))
    g[start] = 0
    
    parent = {}
    parent[start] = start
    
    while open_set:
        # Ambil node dengan f terkecil
        current = min(open_set, key=lambda node: g[node] + heuristic[node])
        
        # Jika sampai tujuan
        if current == goal:
            path = []
            while parent[current] != current:
                path.append(current)
                current = parent[current]
            path.append(start)
            path.reverse()
            return path
        
        open_set.remove(current)
        closed_set.add(current)
        
        # Cek tetangga
        for neighbor, cost in graph[current]:
            if neighbor in closed_set:
                continue
            
            tentative_g = g[current] + cost
            
            if neighbor not in open_set:
                open_set.add(neighbor)
            elif tentative_g >= g[neighbor]:
                continue
            
            parent[neighbor] = current
            g[neighbor] = tentative_g
    
    return None
