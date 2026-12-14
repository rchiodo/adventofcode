from dataclasses import dataclass

from common import read_file, read_input
from abc import ABC, abstractmethod

@dataclass
class Point:
    x: int
    y: int

class Operation(ABC):
    def __init__(self, name, value):
        self.name = name
        self.value = value

    @abstractmethod
    def execute(self, values: dict[str, Point]) -> dict[str, Point]:
        pass

    @classmethod
    @abstractmethod
    def owns(cls, line) -> bool:
        pass

class SetOperation(Operation):
    def execute(self, values: dict[str, Point]) -> dict[str, Point]:
        # Value should be of the form "VARNAME is at x,y"
        parts = self.value.split(" is at ")
        var_name = parts[0].strip()
        coords = parts[1].split(",")
        values[var_name] = Point(int(coords[0]), int(coords[1]))
        return values

    @classmethod
    def owns(cls, line) -> bool:
        return " is at " in line

class BetweenOperation(Operation):
    def execute(self, values: dict[str, Point]) -> dict[str, Point]:
        # Value should be of the form "VARNAME is between VARNAME2 and VARNAME3"
        parts = self.value.split(" is between ")
        var_name = parts[0].strip()
        coords = parts[1].split(" and ")

        # This should throw an exception if the variable names are not found in the values dictionary
        p1 = values[coords[0].strip()]
        p2 = values[coords[1].strip()]
        values[var_name] = Point((p1.x + p2.x) // 2, (p1.y + p2.y) // 2)
        return values

    @classmethod
    def owns(cls, line) -> bool:
        return " is between " in line


def main():
    pass

if __name__ == "__main__":
    main()