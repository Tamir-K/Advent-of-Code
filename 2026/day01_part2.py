import math
import sys
from collections import Counter


def main():
    ids = (int(line.rstrip("\n")) for line in sys.stdin)
    id_counts = Counter(ids)
    result = math.prod(id for id, count in id_counts.most_common()[:-4:-1])
    print(result)


if __name__ == "__main__":
    main()
