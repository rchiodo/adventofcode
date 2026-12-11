from abc import ABC, abstractmethod
from collections import deque

from common import read_input

class Button(ABC):
    @abstractmethod
    def result(self, current_value: int) -> int:
        pass

class NumberButton(Button):
    def __init__(self, label: str):
        self.label = label
        self.value = int(label)

    def result(self, current_value: int) -> int:
        return self.value if current_value == 0 else int(f"{current_value}{self.value}")

    def __repr__(self):
        return f"{self.value}"

class OctButton(Button):
    def __init__(self, label: str):
        self.label = label

    def result(self, current_value: int) -> int:
        # convert current value to octal
        return int(oct(current_value)[2:])
    
    def __repr__(self):
        return f"Octal"

class BkspButton(Button):
    def __init__(self, label: str):
        self.label = label

    def result(self, current_value: int) -> int:
        # Remove the last digit from the current value
        return current_value // 10

    def __repr__(self):
        return f"Bksp"

class ReplaceButton(Button):
    def __init__(self, label: str):
        self.label = label
        parts = label.split('->')
        self.source_digit = parts[0]
        self.target_digit = parts[1]

    def result(self, current_value: int) -> int:
        # Replace all instances of the digit in the current value with the label value
        new_value = ""
        for digit in str(current_value):
            if digit == self.source_digit:
                new_value += str(self.target_digit)
            else:
                new_value += digit

        # If no digits were replaced, this button press is a no-op.
        if new_value == str(current_value):
            return current_value
        return int(new_value)

    def __repr__(self):
        return f"{self.source_digit}->{self.target_digit}"

class MultiplyButton(Button):
    def __init__(self, label: str):
        self.label = label
        self.value = label[1:]

    def result(self, current_value: int) -> int:
        return current_value * int(self.value)

    def __repr__(self):
        return f"*{self.value}"

class DivideButton(Button):
    def __init__(self, label: str):
        self.label = label
        self.value = label[1:]

    def result(self, current_value: int) -> int:
        return current_value // int(self.value)

    def __repr__(self):
        return f"/{self.value}"

def get_buttons():
    lines = read_input(5)
    # Should be a single line
    line = lines[0]
    # Split the lines by [ label ]
    parts = line.split('[')
    labels = [part.split(']')[0].strip() for part in parts if ']' in part]
    # Turn labels into Button instances
    buttons = []
    for label in labels:
        if label.isdigit():
            buttons.append(NumberButton(label))
        elif label.startswith("*"):
            buttons.append(MultiplyButton(label))
        elif label.startswith("/"):
            buttons.append(DivideButton(label))
        elif label.startswith("oct"):
            buttons.append(OctButton(label))
        elif '->' in label:
            buttons.append(ReplaceButton(label))
        elif label == "bksp":
            buttons.append(BkspButton(label))
        else:
            raise ValueError(f"Unknown button label: {label}")
    return buttons

def find_reachable_values(buttons):
    seen_values: dict[int, tuple[Button, ...]] = {0: ()}
    queue = deque([0])

    while queue:
        current_value = queue.popleft()
        current_combo = seen_values[current_value]

        for button in buttons:
            next_value = button.result(current_value)
            if next_value > 9999:
                # Part 2 rule: a button press that would exceed 4 digits does nothing.
                next_value = current_value

            if next_value not in seen_values:
                seen_values[next_value] = (*current_combo, button)
                queue.append(next_value)

    return seen_values

def main():
    buttons = get_buttons()
    for button in buttons:
        print(f"Button: {button.label} => {button}")

    # Find all reachable 4-digit display values with unbounded button presses.
    seen_values = find_reachable_values(buttons)
    total_value = sum(seen_values.keys())

    # Print in sorted order by value
    for value in sorted(seen_values):
        combo = seen_values[value]
        print(f"Value: {value} => Combination: {combo}")
    print(f"Total value: {total_value}")

if __name__ == "__main__":
    main()