import networkx as nx

with open('day6.txt') as f:
    input = f.read().strip()

    graph = nx.Graph()
    for line in input.splitlines():
        node, edges = line.split('-')
        graph.add_node(node)
        for edge in edges.split(','):
            graph.add_node(edge)
            graph.add_edge(node, edge)

    print(nx.center(graph)[0])
