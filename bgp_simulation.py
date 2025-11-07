# bgp_simulation.py

import copy

# Step 1: Define AS-level topology (peer relationships)
topology = {
    'AS1': ['AS2', 'AS3'],
    'AS2': ['AS1', 'AS4'],
    'AS3': ['AS1', 'AS4'],
    'AS4': ['AS2', 'AS3']
}

# Step 2: Initialize routing tables
# Each AS initially knows only itself
routing_tables = {asn: {asn: [asn]} for asn in topology}

def print_routing_tables(round_num):
    print(f"\n=== Routing Tables after round {round_num} ===")
    for asn, table in routing_tables.items():
        print(f"\n{asn}:")
        print("Destination\tAS Path")
        for dest, path in table.items():
            print(f"{dest}\t\t{' → '.join(path)}")

# Step 3: Simulate BGP update exchanges
changed = True
round_num = 0

while changed:
    round_num += 1
    changed = False
    prev_tables = copy.deepcopy(routing_tables)

    for asn in topology:
        for neighbor in topology[asn]:
            for dest, path in prev_tables[asn].items():
                # Loop prevention: skip if neighbor already in path
                if neighbor in path:
                    continue
                new_path = [neighbor] + path  # prepend neighbor to path (reverse order)
                
                # If neighbor doesn't know the route, or this path is shorter
                if (dest not in routing_tables[neighbor]) or (len(new_path) < len(routing_tables[neighbor][dest])):
                    routing_tables[neighbor][dest] = new_path
                    changed = True

    print_routing_tables(round_num)

print("\nConvergence achieved after", round_num, "rounds.")
