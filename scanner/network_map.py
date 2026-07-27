import math
import networkx as nx
import matplotlib.pyplot as plt


def draw_network(hosts):

    graph = nx.Graph()

    internet = "☁ Internet"
    firewall = "🛡 Firewall"
    router = "🛜 Router"
    switch = "🖧 Core Switch"
    server = "🗄 Server"

    access_points = [
        "📶 AP-1",
        "📶 AP-2",
        "📶 AP-3",
        "📶 AP-4"
    ]

    graph.add_edge(internet, firewall)
    graph.add_edge(firewall, router)
    graph.add_edge(router, switch)
    graph.add_edge(switch, server)

    for ap in access_points:
        graph.add_edge(switch, ap)

    groups = [[] for _ in range(len(access_points))]

    for i, host in enumerate(hosts):

        if i % 10 == 0:
            device = f"🖨 Printer\n{host}"

        elif i % 4 == 0:
            device = f"💻 Laptop\n{host}"

        else:
            device = f"🖥 PC\n{host}"

        groups[i % len(access_points)].append(device)

    for ap, devices in zip(access_points, groups):

        for device in devices:
            graph.add_edge(ap, device)

    pos = {}

    pos[internet] = (0, 14)
    pos[firewall] = (0, 11)
    pos[router] = (0, 8)
    pos[switch] = (0, 4)
    pos[server] = (9, 4)

    ap_positions = [
        (-12, 0),
        (-4, 0),
        (4, 0),
        (12, 0)
    ]

    for ap, location in zip(access_points, ap_positions):
        pos[ap] = location

    radius = 3.2

    for index, ap in enumerate(access_points):

        devices = groups[index]

        cx, cy = pos[ap]

        for i, device in enumerate(devices):

            angle = (2 * math.pi * i) / max(len(devices), 1)

            x = cx + radius * math.cos(angle)
            y = cy - 4 + radius * math.sin(angle)

            pos[device] = (x, y)
            colors = []
    sizes = []

    for node in graph.nodes():

        if node == internet:
            colors.append("skyblue")
            sizes.append(4200)

        elif node == firewall:
            colors.append("red")
            sizes.append(3600)

        elif node == router:
            colors.append("orange")
            sizes.append(3400)

        elif node == switch:
            colors.append("purple")
            sizes.append(3400)

        elif node == server:
            colors.append("black")
            sizes.append(3200)

        elif node in access_points:
            colors.append("green")
            sizes.append(2800)

        elif "Printer" in node:
            colors.append("gold")
            sizes.append(1400)

        elif "Laptop" in node:
            colors.append("cyan")
            sizes.append(1200)

        else:
            colors.append("deepskyblue")
            sizes.append(1100)

    plt.figure(figsize=(20, 14))

    nx.draw_networkx_edges(
        graph,
        pos,
        width=2,
        edge_color="gray"
    )

    nx.draw_networkx_nodes(
        graph,
        pos,
        node_color=colors,
        node_size=sizes
    )

    nx.draw_networkx_labels(
        graph,
        pos,
        font_size=8,
        font_weight="bold"
    )

    plt.title(
        "NetGuard Enterprise Network Topology",
        fontsize=22,
        fontweight="bold"
    )

    legend = [
        ("☁ Internet", "skyblue"),
        ("🛡 Firewall", "red"),
        ("🛜 Router", "orange"),
        ("🖧 Core Switch", "purple"),
        ("📶 Access Point", "green"),
        ("🗄 Server", "black"),
        ("🖥 PC", "deepskyblue"),
        ("💻 Laptop", "cyan"),
        ("🖨 Printer", "gold")
    ]

    for label, colour in legend:
        plt.scatter([], [], c=colour, s=200, label=label)

    plt.legend(
        loc="upper right",
        fontsize=10,
        frameon=True
    )

    plt.axis("off")

    plt.tight_layout()

    plt.savefig(
        "netguard_enterprise_topology.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()