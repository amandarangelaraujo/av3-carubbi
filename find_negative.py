def find_negative_cycle():
    # import sys
    # sys.stdin = open('teste.txt', 'r')
    n, m = map(int, input().split())
    edges = []
    
    for _ in range(m):
        a, b, c = map(int, input().split())
        edges.append((a, b, c))
    
    # Bellman-Ford with parent tracking
    dist = [0] * (n + 1)
    parent = [-1] * (n + 1)
    
    # Relax edges n times
    last_updated = -1
    for iteration in range(n):
        last_updated = -1
        for a, b, c in edges:
            if dist[a] + c < dist[b]:
                dist[b] = dist[a] + c
                parent[b] = a
                last_updated = b
    
    # If no update in nth iteration, no negative cycle
    if last_updated == -1:
        print("NO")
        return
    
    # Trace back to find a node in the cycle
    # Go back n steps to ensure we're in the cycle
    node = last_updated
    for _ in range(n):
        node = parent[node]
    
    # Reconstruct the cycle
    cycle = []
    start = node
    current = node
    
    # Collect nodes by following parent pointers
    while True:
        cycle.append(current)
        current = parent[current]
        if current == start:
            break
    
    # Add the start node again to close the cycle
    cycle.append(start)
    
    # Reverse to get correct direction
    cycle.reverse()
    
    print("YES")
    print(*cycle)

find_negative_cycle()