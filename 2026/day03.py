from common import read_input, read_file
from collections import namedtuple

def read_grid() -> tuple[dict[tuple[int, int], str], int, int] :
    grid: dict[tuple[int, int], str] = {}
    contents = read_input(3)
    for y, line in enumerate(contents):
        for x, char in enumerate(line):
            if char == "#":
                grid[(x, y)] = char
    return grid, x + 1, y + 1

Point = namedtuple("Point", ["x", "y"])

def main():
    grid, width, height = read_grid()
    total_squares = 0
    grid_set = set(grid.keys())
    found_squares: set[tuple[tuple[int, int], tuple[int, int], tuple[int, int], tuple[int, int]]] = set()
    for y in range(height):
        for x in range(width):
            # See if we have a tree at this position
            if (x, y) in grid:
                A = Point(x, y)
                # Look at all other grid spots that can make a pair with this
                # point
                other_points = [Point(x2, y2) for (x2, y2) in grid_set if (x2, y2) > (x, y)]
                for B in other_points:
                    distance_vector = (B.x - x, B.y - y)
                    # compute the perpendicular vectors
                    perp1 = (-distance_vector[1], distance_vector[0])
                    perp2 = (distance_vector[1], -distance_vector[0])
                    # check if the perpendicular vectors form a square with the original points
                    C = Point(x + perp1[0], y + perp1[1])
                    D = Point(B.x + perp1[0], B.y + perp1[1])

                    # Save in found list so we eliminate duplicate counting
                    square1 = tuple(sorted([(A.x, A.y), (B.x, B.y), (C.x, C.y), (D.x, D.y)]))
                    C2 = Point(x + perp2[0], y + perp2[1])
                    D2 = Point(B.x + perp2[0], B.y + perp2[1])
                    square2 = tuple(sorted([(A.x, A.y), (B.x, B.y), (C2.x, C2.y), (D2.x, D2.y)]))
                    if square1 not in found_squares and C in grid and D in grid:
                        found_squares.add(square1)
                        total_squares += 1
                    if square2 not in found_squares and C2 in grid and D2 in grid:
                        found_squares.add(square2)
                        total_squares += 1


    print(total_squares)


if __name__ == "__main__":
    main()
