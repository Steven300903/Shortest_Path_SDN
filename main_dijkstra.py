from get_device import RestDevice
from get_host import RestHost
from get_link import RestLink
from dijkstra import shortest_path
from push_flow import push_flow

AUTH = ('onos', 'rocks')
def build_graph(src_device, dst_device, link_bw):
    graph = {}

    for i in range(len(src_device)):
        src = src_device[i]
        dst = dst_device[i]

        weight = 1

        graph.setdefault(src, []).append((dst, weight))
        graph.setdefault(dst, []).append((src, weight))

    return graph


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
    # FORMAT DATA UNTUK DIJKSTRA
    # =========================
    graph = build_graph(src_device, dst_device, link_bw)

    if len(graph) > 0:

        source = src_device[0]
        destination = dst_device[-1]

        print("\n=== DIJKSTRA PROCESS ===")
        print(f"Source      : {source}")
        print(f"Destination : {destination}")

        result = shortest_path(graph, source, destination)

        # =========================
        # HANDLE RESULT
        # =========================
        if isinstance(result, str):

            print("\nError:", result)

        else:

            cost, path = result

            print("\n=== RESULT ===")
            print("Cost :", cost)
            print("Path :", path)

            # ==================================================
            # TAMPILKAN SEMUA SHORTEST PATH ANTAR SEMUA NODE
            # ==================================================
            print("\n=== ALL SHORTEST PATHS ===")

            vertices = sorted(list(graph.keys()))

            for src in vertices:
                for dst in vertices:

                    if src == dst:
                        continue

                    result_all = shortest_path(graph, src, dst)

                    if isinstance(result_all, str):

                        print(f"{src} -> {dst}")
                        print("Error :", result_all)
                        print()
                        continue

                    cost_all, path_all = result_all

                    print(f"{src} -> {dst}")
                    print("Path :", " -> ".join(path_all))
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

                            print(
                                f"Push flow di {device} | "
                                f"in:{in_port} -> out:{out_port}"
                            )

                            push_flow(device, in_port, out_port)

                            found = True
                            break

                    if not found:
                        print(
                            f"Tidak ditemukan link: "
                            f"{path[i]} -> {path[i+1]}"
                        )

            else:
                print("Path tidak valid")

    else:
        print("Tidak ada data link.")
