START = "r"
ORDER = "roygbv"


def calc_distance(program: str) -> int:
    current = START
    dist = 0

    for operation in program:
        current_idx = ORDER.index(current)
        operation_idx = ORDER.index(operation)
        dist += (operation_idx - current_idx - 1) % len(ORDER) + 1
        current = operation

    return dist


def main():
    print(calc_distance(input()))


if __name__ == "__main__":
    main()
