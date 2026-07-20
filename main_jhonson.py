from get_device import RestDevice
from get_host import RestHost
from get_link import RestLink
from jhonson import johnson
from push_flow import push_flow

ONOS_IP = "127.0.0.1"
ONOS_PORT = "8181"


# =========================
# BUILD GRAPH (JOHNSON)
# =========================
def build_graph(devices, src_device, dst_device):
    index_map = {dev: i for i, dev in enumerate(devices)}
    reverse_map = {i: dev for dev, i in index_map.items()}

    V = len(devices)
    graph = [[] for _ in range(V)]

    for i in range(len(src_device)):
        u = index_map[src_device[i]]
        v = index_map[dst_device[i]]
        cost = 1

        graph[u].append((v, cost))

    return graph, index_map, reverse_map


# =========================
# PATH RECONSTRUCTION
# =========================
def get_path(next_node, u, v):
    if next_node[u][v] is None:
        return []

    path = [u]
    while u != v:
        u = next_node[u][v]
        path.append(u)

    return path


if __name__ == "__main__":
    print("=== DEVICE ===")
    d = RestDevice()
    dev_id, dev_port = d.get_devices()
    print(dev_id)

    print("\n=== HOST ===")
    h = RestHost()
    id_host, host_location = h.get_hosts()
    print(id_host)

    print("\n=== LINK ===")
    l = RestLink()
    src_device, src_port, dst_device, dst_port, link_bw, link_speed = l.get_link()
    print(src_device)

    # =========================
    # BUILD GRAPH
    # =========================
    devices = list(set(src_device + dst_device))
    graph, index_map, reverse_map = build_graph(devices, src_device, dst_device)

    # =========================
    # PILIH SOURCE & DESTINATION
    # =========================
    if len(devices) > 1:
        source_dev = devices[0]
        destination_dev = devices[-1]

        print("\n=== JOHNSON PROCESS ===")
        print(f"Source      : {source_dev}")
        print(f"Destination : {destination_dev}")

        # =========================
        # JALANKAN JOHNSON
        # =========================
        dist_matrix = johnson(graph)

        src_idx = index_map[source_dev]
        dst_idx = index_map[destination_dev]

        cost = dist_matrix[src_idx][dst_idx]

        print("\n=== RESULT ===")
        print("Cost :", cost)

        # =========================
        # PATH (manual via Dijkstra)
        # =========================
        from heapq import heappush, heappop

        def dijkstra_path(graph, start, end):
            pq = [(0, start, [])]
            visited = set()

            while pq:
                cost, node, path = heappop(pq)

                if node in visited:
                    continue

                visited.add(node)
                path = path + [node]

                if node == end:
                    return path

                for neigh, w in graph[node]:
                    heappush(pq, (cost + w, neigh, path))

            return []

        path_idx = dijkstra_path(graph, src_idx, dst_idx)
        path = [reverse_map[i] for i in path_idx]

        print("Path :", path)

        # ==================================================
        # TAMPILKAN SEMUA SHORTEST PATH ANTAR SEMUA NODE
        # ==================================================
        print("\n=== ALL SHORTEST PATHS ===")

        for src in sorted(devices):
            for dst in sorted(devices):

                if src == dst:
                    continue

                try:
                    src_i = index_map[src]
                    dst_i = index_map[dst]

                    path_idx_all = dijkstra_path(graph, src_i, dst_i)

                    if path_idx_all:
                        path_all = [reverse_map[i] for i in path_idx_all]

                        print(f"{src} -> {dst}")
                        print("Path :", " -> ".join(path_all))
                        print()
                    else:
                        print(f"{src} -> {dst}")
                        print("Path : Tidak ditemukan")
                        print()

                except Exception:
                    print(f"{src} -> {dst}")
                    print("Path : Tidak ditemukan")
                    print()

        # =========================
        # PUSH FLOW
        # =========================
        print("\n=== PUSH FLOW ===")

        if len(path) > 1:
            for i in range(len(path) - 1):
                found = False

                for j in range(len(src_device)):
                    if src_device[j] == path[i] and dst_device[j] == path[i + 1]:
                        device = path[i]
                        in_port = src_port[j]
                        out_port = dst_port[j]

                        print(f"Push flow di {device} | in:{in_port} -> out:{out_port}")
                        push_flow(device, in_port, out_port)

                        found = True
                        break

                if not found:
                    print(f"Tidak ditemukan link: {path[i]} -> {path[i+1]}")
        else:
            print("Path tidak valid")

    else:
        print("Tidak cukup node.")  
