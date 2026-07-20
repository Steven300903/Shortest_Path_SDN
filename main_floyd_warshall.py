from get_device import RestDevice
from get_host import RestHost
from get_link import RestLink
from floyd_warshall import floyd_warshall_with_path, get_path
from push_flow import push_flow

ONOS_IP = "127.0.0.1"
ONOS_PORT = "8181"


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
    # BUILD GRAPH (FLOYD-WARSHALL)
    # =========================
    devices = list(set(dev_id))
    index_map = {dev: i for i, dev in enumerate(devices)}
    reverse_map = {i: dev for dev, i in index_map.items()}

    INF = float('inf')
    V = len(devices)

    graph = [[INF] * V for _ in range(V)]

    for i in range(V):
        graph[i][i] = 0

    # isi graph dari link
    for i in range(len(src_device)):
        u = index_map[src_device[i]]
        v = index_map[dst_device[i]]
        graph[u][v] = 1  # cost bisa pakai bw kalau mau

    # =========================
    # PILIH SOURCE & DESTINATION
    # =========================
    if len(src_device) > 0:
        source_dev = src_device[0]
        destination_dev = dst_device[-1]

        print("\n=== FLOYD-WARSHALL PROCESS ===")
        print(f"Source      : {source_dev}")
        print(f"Destination : {destination_dev}")

        # =========================
        # JALANKAN FLOYD-WARSHALL
        # =========================
        dist, next_node = floyd_warshall_with_path(graph)

        u = index_map[source_dev]
        v = index_map[destination_dev]

        path_index = get_path(next_node, u, v)

        if not path_index:
            print("Tidak ada path ditemukan")
        else:
            path = [reverse_map[i] for i in path_index]
            cost = dist[u][v]

            print("\n=== RESULT ===")
            print("Cost :", cost)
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
                        src_idx = index_map[src]
                        dst_idx = index_map[dst]

                        path_idx = get_path(next_node, src_idx, dst_idx)

                        if path_idx:
                            full_path = [reverse_map[i] for i in path_idx]

                            print(f"{src} -> {dst}")
                            print("Path :", " -> ".join(full_path))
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
        print("Tidak ada data link.")
