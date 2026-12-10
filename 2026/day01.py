from common import get_sorted_input

def main():
    numbers = get_sorted_input(1)
    count_each = {num: numbers.count(num) for num in numbers}
    buckets = {}
    for num, count in count_each.items():
        if count not in buckets:
            buckets[count] = []
        buckets[count].append(num)
    sorted_buckets = {k: buckets[k] for k in sorted(buckets, reverse=True)}
    list_of_buckets_by_number = list(sorted_buckets.values())
    flattened_list = [num for bucket in list_of_buckets_by_number for num in bucket]
    print(flattened_list)
    first_three = flattened_list[:3]
    print(first_three)
    multiplied_first_three = first_three[0] * first_three[1] * first_three[2]
    print(multiplied_first_three)

    # part two
    last_three = flattened_list[-3:]
    print(last_three)
    multiplied_last_three = last_three[0] * last_three[1] * last_three[2]
    print(multiplied_last_three)

if __name__ == "__main__":
    main()