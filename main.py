import sys
from itertools import groupby


def main():
    # groupby does the run detection in C; caching count strings avoids
    # repeated int-to-str conversions when many runs share a length.
    data = sys.stdin.read().strip()
    cache = {1: "1", 2: "2", 3: "3", 4: "4", 5: "5", 6: "6", 7: "7", 8: "8", 9: "9"}
    parts = []
    append = parts.append
    get = cache.get
    for char, group in groupby(data):
        count = len(list(group))
        text = get(count)
        if text is None:
            text = cache[count] = str(count)
        append(char)
        append(text)
    sys.stdout.write("".join(parts) + "\n")


if __name__ == "__main__":
    main()
