from common import read_input
from graphviz import Source

class Node:
    def __init__(self, value):
        self.value = value
        self.connections = []

    def add_connection(self, node):
        self.connections.append(node)
        node.connections.append(self)

def parse_line(line, nodes):
    parts = line.strip().split("-")
    parent_node = parts[0]
    children = parts[1].split(",")
    if parent_node not in nodes:
        nodes[parent_node] = Node(parent_node)
    for child in children:
        if child not in nodes:
            nodes[child] = Node(child)
        nodes[parent_node].add_connection(nodes[child])
    return nodes


def main():
    lines = read_input(6)
    nodes = {}
    for line in lines:
        nodes = parse_line(line, nodes)

    # Find the total distance for each node to every other node
    def total_distance_from(node):
        visited = {node}
        queue = [(node, 0)]
        total_distance = 0
        while queue:
            current, dist = queue.pop(0)
            total_distance += dist
            for child in current.connections:
                if child not in visited:
                    visited.add(child)
                    queue.append((child, dist + 1))
        return total_distance

    distances = {node.value: total_distance_from(node) for node in nodes.values()}

    # Sort the distances by total distance
    sorted_distances = sorted(distances.items(), key=lambda x: x[1])

    # Print the node with the smallest total distance
    if sorted_distances:
        print(f"Node with smallest total distance: {sorted_distances[0][0]} ({sorted_distances[0][1]})")

if __name__ == "__main__":
    main()