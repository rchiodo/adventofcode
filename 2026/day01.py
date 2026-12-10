from pathlib import Path


def read_input(file_path):
    with open(file_path, 'r') as f:
        return [line.strip() for line in f.readlines()]

def parse_input(lines):
    return [int(line) for line in lines]

def main():
    input_path = Path(__file__).with_name('day01.txt')
    lines = read_input(input_path)
    numbers = parse_input(lines)
    sorted_list = sorted(numbers)
    count_each = {num: sorted_list.count(num) for num in sorted_list}
    buckets = {}
    for num, count in count_each.items():
        if count not in buckets:
            buckets[count] = []
        buckets[count].append(num)
    sorted_buckets = {k: buckets[k] for k in sorted(buckets, reverse=True)}
    list_of_buckets_by_number = list(sorted_buckets.values())
    flattened_list = [num for bucket in list_of_buckets_by_number for num in bucket]
    first_three = flattened_list[:3]
    print(first_three)
    multiplied_first_three = first_three[0] * first_three[1] * first_three[2]
    print(multiplied_first_three)
    

if __name__ == "__main__":
    main()