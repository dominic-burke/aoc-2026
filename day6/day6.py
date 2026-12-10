import math
from collections import deque

lines = open("input", "r").readlines()

def parse_graph(lines):
    graph = dict()
    for l in lines:
        l = l.strip()
        tokens = l.split('-')
        first_num = int(tokens[0])
        num_set = set()

        for i in tokens[1].split(','):
            try:
                num_set.add(int(i))
            except ValueError:
                continue

        graph[first_num] = num_set

    new_nodes = []
    for g in graph:
        for k in graph[g]:
            if graph.get(k) is None:
                new_nodes.append(k)

    for i in new_nodes:
        graph[i] = set()

    for g in graph:
        for k in graph[g]:
            graph[k].add(g)

    return graph

def part1():
    graph = parse_graph(lines)
    while len(graph) > 1:
        to_del = []
        for i in graph:
            if len(graph[i]) < 4:
                to_del.append(i)
        
        for j in to_del:
            for k in graph:
                if graph.get(k) is not None and j in graph.get(k):
                    graph[k].remove(j)
            if graph.get(j) is not None:
                graph.pop(j)
    
    # returns the first thing from the graph
    # in this case, the centre
    return next(iter(graph))

def bfs(graph, start, target):
    if start == target:
        return [start]

    visited = {start}
    queue = deque([start])
    parent = {start: None}
    
    while queue:
        node = queue.popleft()
        
        if node == target:
            path = []
            while node is not None:
                path.append(node)
                node = parent[node]
            return path[::-1]

        for neighbor in graph.get(node):
            if neighbor not in visited:
                visited.add(neighbor)
                parent[neighbor] = node
                queue.append(neighbor)

    return None # path does not exist

def part2():
    # look at the corners and the center
    # and then BFS each point, 1, 2, 3, 2026
    graph = parse_graph(lines)
    corners = []
    for g in graph:
        if len(graph[g]) == 2:
            corners.append(g)

    corner_dist = dict()
    for i in corners[1:]:
        corner_dist[i] = len(bfs(graph, corners[0], i)) - 1

    min_val = min(corner_dist.values())
    min_dict = {k: v for k, v in corner_dist.items() if v == min_val}

    adj_corners = [corners[0], next(iter(min_dict.keys()))]
    side_len = next(iter(min_dict.values()))

    canonical_one =  (47, 30)
    canonical_two =  (29, 59)
    canonical_three = (56, 35)
    
    coords = {1: (), 2: (), 3: (), 2026: ()}
    for k in coords:
        length_a = len(bfs(graph, k, adj_corners[0])) - 1
        length_b = len(bfs(graph, k, adj_corners[1])) - 1
        y = ((length_a + length_b - side_len) // 2) 
        x = (length_a - y)
        coords[k] = (x, y)
    
    swaps = [
        lambda x, y: (x, y),
        lambda x, y: (y, x),
        lambda x, y: (-x, y),
        lambda x, y: (x, -y),
        lambda x, y: (-x, -y),
        lambda x, y: (y, -x),
        lambda x, y: (-y, x),
        lambda x, y: (-y, -x),
    ]

    for s in swaps:
        st1 = s(*coords[1])
        dx = canonical_one[0] - st1[0]
        dy = canonical_one[1] - st1[1]

        st2 = s(*coords[2])
        st3 = s(*coords[3])

        if (st2[0] + dx, st2[1] + dy) == canonical_two and (st3[0] + dx, st3[1] + dy) == canonical_three:
            st2026 = s(*coords[2026])
            return(f"{st2026[0] + dx},{st2026[1] + dy}")

    return None


def main():
    print(part1())
    print(part2())
    
main()

