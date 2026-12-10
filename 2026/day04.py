from common import read_input, read_file

def find_min_pattern(line: str) -> str:
    if not line:
        return ""

    n = len(line)
    # Try candidate repeat lengths from smallest to largest so the first
    # valid one is the minimum instruction pattern.
    for period in range(1, n + 1):
        # pattern_chars[slot] stores the required character for that slot in
        # the repeating pattern, or "?" if the slot is still unconstrained.
        pattern_chars = ["?"] * period
        valid = True
        # One pass over the line checks all slots implicitly: index i belongs
        # to slot (i % period), so characters period-apart map to the same slot.
        for i, char in enumerate(line):
            if char == "?":
                continue
            slot = i % period
            # A concrete character either fills an unconstrained slot or must
            # match the character already required for that slot.
            if pattern_chars[slot] in ("?", char):
                pattern_chars[slot] = char
            else:
                valid = False
                break

        if valid:
            return "".join(pattern_chars)

    return line


def main():
    contents = read_input(4)
    # Concat the entire file into a single line.
    single_line = "".join(contents)
    total_instr = 0
    min_pattern = find_min_pattern(single_line)
    print(min_pattern)
    total_instr += len(min_pattern)
    print(total_instr)

if __name__ == "__main__":
    main()