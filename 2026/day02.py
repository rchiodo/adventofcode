
from common import read_input

def move_distance(current_position: str, destination: str):
    # Determine how far we have to move if we're going along roygbv
    double = "roygbvroygbv" # never travel more than double length
    start_index = double.index(current_position)
    end_index = double.index(destination, start_index + 1)
    return end_index - start_index

def main():
    contents = read_input(2)
    # Should be a single line
    line = contents[0]
    current_position = "r"
    total_distance = 0
    for destination in line:
        total_distance += move_distance(current_position, destination)
        current_position = destination
    print(total_distance) 
    

if __name__ == "__main__":
    main()