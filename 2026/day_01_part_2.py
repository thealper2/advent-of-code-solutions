from collections import Counter


def main():
    with open("input.txt") as f:
        ids = [int(line.strip()) for line in f if line.strip()]

    counts = Counter(ids)
    ordered = sorted(counts.items(), key=lambda kv: (kv[1], kv[0]))
    bottom3 = [value for value, _ in ordered[:3]]
    return bottom3[0] * bottom3[1] * bottom3[2]


print(main())