from pathlib import Path


def read_input(file_path):
    with open(file_path, 'r') as f:
        return [line.strip() for line in f.readlines()]

def parse_input(lines):
    return [int(line) for line in lines]

def get_sorted_input(day: int):
    input_path = Path(__file__).with_name(f'day{day:02}.txt')
    lines = read_input(input_path)
    numbers = parse_input(lines)
    sorted_numbers = sorted(numbers)
    return sorted_numbers