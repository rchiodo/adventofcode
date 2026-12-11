from dataclasses import dataclass
from itertools import combinations
import queue

from common import read_file, read_input
from graphviz import Source

@dataclass(frozen=True)
class Point:
    x: int = 0
    y: int = 0

    def __repr__(self):
        return f"({self.x}, {self.y})"

    def __getitem__(self, key):
        if key == 0:
            return self.x
        elif key == 1:
            return self.y
        else:
            raise IndexError("Invalid index for Point")


class Node:
    def __init__(self, value):
        self.value = value
        self.connections = []

    def add_connection(self, node):
        self.connections.append(node)
        node.connections.append(self)

    def __repr__(self):
        return f"{self.value}"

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

def distance_between(node_i, node_j):
    visited = {node_i}
    queue = [(node_i, 0)]
    while queue:
        current, dist = queue.pop(0)
        if current == node_j:
            return dist
        for child in current.connections:
            if child not in visited:
                visited.add(child)
                queue.append((child, dist + 1))
    return -1  # Return -1 if no path exists    

def get_corners(nodes):
    return [node for node in nodes.values() if len(node.connections) == 2]

def get_sorted_corners(corner, nodes):
    other_corners = [node for node in get_corners(nodes) if len(node.connections) == 2 and node != corner]
    sorted_corners_by_distance = sorted(other_corners, key=lambda node: distance_between(corner, node))
    return sorted_corners_by_distance if sorted_corners_by_distance else None

def get_outer_nodes(nodes):
    return [node for node in nodes.values() if len(node.connections) <= 3]

def get_edge_nodes_until_end(start, end):
    queue = [start]
    edge_nodes = []
    found = False
    while queue:
        current = queue.pop(0)
        edge_nodes.append(current)
        for child in current.connections:
            if child == end:
                found = True
                break
            if len(child.connections) == 3 and child != start and child != end and child not in edge_nodes:
                queue.append(child)
        if found:
            break
    return edge_nodes if found else None

def get_edge_nodes_from_corner(corner_start, corner_end):
    edges = [node for node in corner_start.connections if len(node.connections) == 3]
    left = edges[0] if edges else None
    right = edges[1] if len(edges) > 1 else None

    # One of these paths will lead to the other corner.
    left_nodes = get_edge_nodes_until_end(left, corner_end) if left else None
    right_nodes = get_edge_nodes_until_end(right, corner_end) if right else None

    # Return the edge nodes that successfully lead to the other corner
    if left_nodes:
        return left_nodes
    if right_nodes:
        return right_nodes
    return None

def print_grid(grid, width, height):
    for y in range(height):
        row = ""
        for x in range(width):
            node = grid.get(Point(x, y))
            row += f"{node.value if node else '.'}"
            if x < width - 1:
                row += "-"
        print(row)
        if y < height - 1:
            print("| " * width)

def main():
    lines = read_input(6)
    nodes = {}
    for line in lines:
        nodes = parse_line(line, nodes)


    distances = {node.value: total_distance_from(node) for node in nodes.values()}

    # Sort the distances by total distance
    sorted_distances = sorted(distances.items(), key=lambda x: x[1])

    # Print the node with the smallest total distance
    if sorted_distances:
        print(f"Node with smallest total distance: {sorted_distances[0][0]} ({sorted_distances[0][1]})")

    # Find all 4 corners. They should be the only ids with 2 connections
    corners = get_corners(nodes)
    print(f"Corner nodes: {corners}")

    # Get the other corners sorted by distance from the first corner
    other_corners = get_sorted_corners(corners[0], nodes)

    # Create all the edges to look through
    queue = [
        corners[0],
        *get_edge_nodes_from_corner(corners[0], other_corners[0]), 
        other_corners[0],
        *get_edge_nodes_from_corner(other_corners[0], other_corners[2]), 
        other_corners[2],
        *get_edge_nodes_from_corner(other_corners[2], other_corners[1]),
        other_corners[1],
        *get_edge_nodes_from_corner(other_corners[1], corners[0])]
    coordinates: dict[Node, Point] = {}

    direction= (1, 0)  
    position = Point(0, 0)
    while queue:
        current = queue.pop(0)
        if current not in coordinates:
            coordinates[current] = position

        # If this is the last node in the edge, change direction and add the next edge nodes to the queue
        if current in other_corners:
            direction = (-direction[1], direction[0])  # Rotate direction 90 degrees clockwise

        # Update position for the next node
        position = Point(position[0] + direction[0], position[1] + direction[1])

    # Now we should have coordinates for all nodes on the outside edge
    print(coordinates)

    # Reorganize into a grid so we can navigate by position
    grid: dict[Point, Node] = {coord: node for node, coord in coordinates.items()}
    width_grid = max(coord[0] for coord in grid.keys()) + 1
    height_grid = max(coord[1] for coord in grid.keys()) + 1
    print_grid(grid, width_grid, height_grid)

    # Navigate one row at a time to fill in the inner nodes. 
    x = 1
    y = 1
    while y < height_grid - 1:
        if Point(x, y) not in grid:
            # Up a row is our top neighbor
            top_neighbor = grid.get(Point(x, y-1))
            # Left a column is our left neighbor
            left_neighbor = grid.get(Point(x-1, y))

            # Both of these neighbors should both have a connection to the node
            # we're looking for. 
            intersection = set(top_neighbor.connections) & set(left_neighbor.connections)

            # Eliminate any nodes that already have coordinates
            intersection -= set(coordinates.keys())

            if intersection:
                node = intersection.pop()
                coordinates[node] = Point(x, y)
                grid[Point(x, y)] = node

        x += 1
        if x == width_grid - 1:
            x = 1
            y += 1

    print("Non swapped output")
    print(coordinates[nodes["1"]])
    print(coordinates[nodes["2"]])
    print(coordinates[nodes["3"]])

    # We have known coordinates for 3 of the points in the graph. Use those to determine
    # our true coordinates. We'll do this by computing the displacement from each point
    # to point id 1.
    reference_node = nodes["1"]
    reference_point = coordinates[reference_node]
    known_point = (47, 30)

    puzzle_output = {}
    for point, node in grid.items():
        dx = point.x - reference_point.x
        dy = point.y - reference_point.y

        # Our grid is mapping the opposite of the known grid so swap the dx and dy
        mapped_point = Point(dy + known_point[0], dx + known_point[1])
        puzzle_output[mapped_point] = node
        coordinates[node] = mapped_point

    print("Coordinates mapped")
    print(coordinates[nodes["1"]])
    print(coordinates[nodes["2"]])
    print(coordinates[nodes["3"]])

    print("Puzzle output")
    print(coordinates[nodes["2026"]])





if __name__ == "__main__":
    main()