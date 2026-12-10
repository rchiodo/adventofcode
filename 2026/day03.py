from common import read_input, read_file


def read_grid() -> tuple[dict[tuple[int, int], str], int, int] :
    grid: dict[tuple[int, int], str] = {}
    contents = read_input(3)
    for y, line in enumerate(contents):
        for x, char in enumerate(line):
            if char == "#":
                grid[(x, y)] = char
    return grid, x + 1, y + 1

def main():
    grid, width, height = read_grid()
    total_squares = 0
    for y in range(height):
        for x in range(width):
            # See if we have a tree at this position
            if (x, y) in grid:
                # Loop over the rest of the line, keeping track of distance from current tree
                for x2 in range(x + 1, width):
                    if (x2, y) in grid:
                        distance = x2 - x
                        # If at this same distance down and on the diagonal there is also a tree
                        if (x, y + distance) in grid and (x2, y + distance) in grid:
                            total_squares += 1
    print(total_squares)


if __name__ == "__main__":
    main()
