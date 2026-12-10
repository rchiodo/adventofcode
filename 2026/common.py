from pathlib import Path


def read_input(day:int):
    input_path = Path(__file__).with_name(f'day{day:02}.txt')
    with open(input_path, 'r') as f:
        return [line.strip() for line in f.readlines()]

def parse_input(lines):
    return [int(line) for line in lines]

def get_sorted_input(day: int):
    lines = read_input(day)
    numbers = parse_input(lines)
    sorted_numbers = sorted(numbers)
    return sorted_numbers