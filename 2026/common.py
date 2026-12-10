from pathlib import Path

def read_file(name: str):
    input_path = Path(__file__).with_name(name)
    with open(input_path, 'r') as f:
        return [line.strip() for line in f.readlines()]

def read_input(day:int):
    return read_file(f'day{day:02}.txt')

def parse_input(lines):
    return [int(line) for line in lines]

def get_sorted_input(day: int):
    lines = read_input(day)
    numbers = parse_input(lines)
    sorted_numbers = sorted(numbers)
    return sorted_numbers