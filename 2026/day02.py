
from common import read_input

def next_max_index(current_instr: str, allowed_instr: str) -> int:
    double = "roygbvroygbv"
    start_index = double.index(current_instr)
    max_index = -1
    end_index = start_index + 1
    for instr_char in "roygbv":
        allowed_index = allowed_instr.find(instr_char)
        if allowed_index != -1:
            possible_end_index = double.index(instr_char, start_index + 1)
            if possible_end_index > end_index:
                end_index = possible_end_index
                max_index = allowed_index
    return max_index
        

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
    # Rearrange the line into max instruction order
    result = []
    allowed_instr = line
    while allowed_instr:
        max_index = next_max_index(current_position, allowed_instr)
        if max_index == -1:
            break
        result.append(allowed_instr[max_index])
        current_position = allowed_instr[max_index]
        allowed_instr = allowed_instr[:max_index] + allowed_instr[max_index+1:]
    max_instruction_order = "".join(result)
    print(max_instruction_order)
    total_distance = 0
    current_position = "r"
    for destination in max_instruction_order:
        total_distance += move_distance(current_position, destination)
        current_position = destination
    print(total_distance) 

    

if __name__ == "__main__":
    main()