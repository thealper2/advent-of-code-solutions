from collections import Counter


def main():
    with open("input.txt") as f:
        program = f.read().strip()

    colors = "roygbv"
    counts = Counter(program)

    position = 0
    total = 0

    remaining = sum(counts.values())
    while remaining > 0:
        best = None
        best_steps = -1
        for idx, ch in enumerate(colors):
            if counts[ch] > 0:
                steps = (idx - position) % 6
                if steps == 0:
                    steps = 6
                if steps > best_steps:
                    best_steps = steps
                    best = ch
        total += best_steps
        position = colors.index(best)
        counts[best] -= 1
        remaining -= 1

    return total


print(main())