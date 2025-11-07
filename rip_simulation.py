import copy

network = {
    'A': {'B': 1, 'C': 4},
    'B': {'A': 1, 'C': 2, 'D': 7},
    'C': {'A': 4, 'B': 2, 'D': 3},
    'D': {'B': 7, 'C': 3}
}

routers = {}
for node in network:
    routers[node] = {}
    for dest in network:
        if node == dest:
            routers[node][dest] = (0, node)  
        elif dest in network[node]:
            routers[node][dest] = (network[node][dest], dest)
        else:
            routers[node][dest] = (float('inf'), None)

def print_routing_tables(round_num):
    print(f"\n=== Routing Tables after round {round_num} ===")
    for r in routers:
        print(f"\nRouter {r}:")
        print("Dest\tNextHop\tDist")
        for dest, (dist, nexthop) in routers[r].items():
            print(f"{dest}\t{nexthop if nexthop else '-'}\t{dist if dist != float('inf') else '∞'}")

changed = True
round_num = 0

while changed:
    changed = False
    round_num += 1
    prev_routers = copy.deepcopy(routers)

    for router in network:
        for dest in routers[router]:
            for neighbor in network[router]:
                new_distance = network[router][neighbor] + prev_routers[neighbor][dest][0]
                if new_distance < routers[router][dest][0]:
                    routers[router][dest] = (new_distance, neighbor)
                    changed = True

    print_routing_tables(round_num)

print("\nConvergence achieved after", round_num, "rounds.")
