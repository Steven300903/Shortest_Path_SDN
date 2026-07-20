from get_device import RestDevice
from get_host import RestHost
from get_link import RestLink
from A_Star import a_star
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
    # BUILD GRAPH (A STAR)
    # =========================
    graph = {}

    for i in range(len(src_device)):
        u = src_device[i]
        v = dst_device[i]
        cost = 1

        if u not in graph:
            graph[u] = []
        graph[u].append((v, cost))

    # =========================
    # HEURISTIC (SIMPLE / DEFAULT)
    # =========================
    heuristic = {}
    devices = list(set(src_device + dst_device))

    for d in devices:
        heuristic[d] = 1

    # =========================
    # PILIH SOURCE & DESTINATION
    # =========================
    if len(src_device) > 0:
        source_dev = src_device[0]
        destination_dev = dst_device[-1]

        print("\n=== A STAR PROCESS ===")
        print(f"Source      : {source_dev}")
        print(f"Destination : {destination_dev}")

        # =========================
        # JALANKAN A STAR
        # =========================
        path = a_star(graph, heuristic, source_dev, destination_dev)

        if not path:
            print("Tidak ada path ditemukan")
        else:
            cost = len(path) - 1

            print("\n=== RESULT ===")
            print("Cost :", cost)
            print("Path :", path)

            # ==================================================
            # TAMPILKAN SEMUA PATH ANTAR SEMUA NODE
            # ==================================================
            print("\n=== ALL SHORTEST PATHS ===")

            vertices = sorted(devices)

            for src in vertices:
                for dst in vertices:

                    if src == dst:
                        continue

                    try:
                        path_all = a_star(graph, heuristic, src, dst)

                        if path_all:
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
        print("Tidak ada data link.")
