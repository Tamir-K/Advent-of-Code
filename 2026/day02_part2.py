START = "r"
ORDER = "roygbv"
PRIORITY = [ORDER[0], *reversed(ORDER[1:])]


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
    program = sorted(input(), key=PRIORITY.index)
    print(calc_distance(program))


if __name__ == "__main__":
    main()
