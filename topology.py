from devices import (
    get_isis_neighbors_all,
    get_lldp_neighbors_all
)

import networkx as nx


def compare_lldp_isis():

    isis = {
        item["router"]: set(item["neighbors"])
        for item in get_isis_neighbors_all()
    }

    lldp = {
        item["router"]: set(item["neighbors"])
        for item in get_lldp_neighbors_all()
    }

    for router in sorted(lldp):

        missing = lldp[router] - isis.get(
            router,
            set()
        )

        if missing:

            print(
                f"{router}: Missing ISIS adjacency -> {sorted(missing)}"
            )

        else:

            print(
                f"{router}: OK"
            )

def build_graph():

    graph = nx.MultiGraph()

    data = get_isis_neighbors_all()

    for router in data:

        local_router = router["router"]

        for nbr in router["neighbors"]:

            graph.add_edge(
                local_router,
                nbr["neighbor"],
                interface=nbr["local_interface"]
            )

    return graph

def find_path(source, destination):

    graph = build_graph()

    path = nx.shortest_path(
        graph,
        source,
        destination
    )

    return path

def find_all_paths(source, destination):

    graph = build_graph()

    return list(
        nx.all_simple_paths(
            graph,
            source,
            destination
        )
    )

