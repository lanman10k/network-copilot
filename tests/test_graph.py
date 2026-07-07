from topology import build_graph

g = build_graph()

print("\nNodes")
for node in g.nodes():
    print(node)

print("\nEdges")

for edge in g.edges(data=True):
    print(edge)