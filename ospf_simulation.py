import heapq


network = {
    'A': {'B': 2, 'C': 5},
    'B': {'A': 2, 'C': 1, 'D': 3},
    'C': {'A': 5, 'B': 1, 'D': 2, 'E': 3},
    'D': {'B': 3, 'C': 2, 'E': 1},
    'E': {'C': 3, 'D': 1}
}

def dijkstra(graph, start):
    """Return shortest distances and paths from start node using Dijkstra’s algorithm"""
    distances = {node: float('inf') for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0
    pq = [(0, start)]  

    while pq:
        current_distance, current_node = heapq.heappop(pq)
        if current_distance > distances[current_node]:
            continue

        for neighbor, weight in graph[current_node].items():
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_node
                heapq.heappush(pq, (distance, neighbor))
    return distances, previous

def build_routing_table(start, distances, previous):
    table = {}
    for dest in distances:
        if dest == start:
            table[dest] = ("-", 0)
        else:
            
            next_hop = dest
            while previous[next_hop] != start and previous[next_hop] is not None:
                next_hop = previous[next_hop]
            table[dest] = (next_hop, distances[dest])
    return table


for router in network:
    distances, previous = dijkstra(network, router)
    routing_table = build_routing_table(router, distances, previous)

    print(f"\n=== Router {router} Shortest Path Tree ===")
    for dest in network:
        path = []
        node = dest
        while node is not None:
            path.insert(0, node)
            node = previous[node]
        if path[0] != router:
            path.insert(0, router)
        print(f"Path to {dest}: {' → '.join(path)} (Cost: {distances[dest]})")

    print(f"\nRouting Table for Router {router}:")
    print("Destination\tNext Hop\tCost")
    for dest, (nexthop, cost) in routing_table.items():
        print(f"{dest}\t\t{nexthop}\t\t{cost if cost != float('inf') else '∞'}")
