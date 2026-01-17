def detect_cycle(graph, start, target, visited=None):
    if visited is None:
        visited = set()
    if start == target:
        return True
    visited.add(start)
    for node in graph.get(start, []):
        if node not in visited:
            if detect_cycle(graph, node, target, visited):
                return True
    return False