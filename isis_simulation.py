# isis_simulation.py

import heapq

# Step 1: Define network graph (router topology with link metrics)
network = {
    'R1': {'R2': 2, 'R3': 5},
    'R2': {'R1': 2, 'R3': 1, 'R4': 3},
    'R3': {'R1': 5, 'R2': 1, 'R4': 2, 'R5': 3},
    'R4': {'R2': 3, 'R3': 2, 'R5': 1},
    'R5': {'R3': 3, 'R4': 1}
}

# Step 2: (Simplified) Assume LSDBs synchronized via flooding
# -> Every router knows full topology (network dictionary)

def dijkstra(graph, start):
    """Compute shortest distances and paths using Dijkstra’s algorithm"""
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
            # find next hop by tracing back the path
            next_hop = dest
            while previous[next_hop] != start and previous[next_hop] is not None:
                next_hop = previous[next_hop]
            table[dest] = (next_hop, distances[dest])
    return table

# Step 3: Run Dijkstra for each router
for router in network:
    distances, previous = dijkstra(network, router)
    routing_table = build_routing_table(router, distances, previous)

    print(f"\n=== Routing Table for Router {router} ===")
    print("Destination\tNext Hop\tCost")
    for dest, (nexthop, cost) in routing_table.items():
        print(f"{dest}\t\t{nexthop}\t\t{cost if cost != float('inf') else '∞'}")
