from collections import Counter

def main():
    with open("input.txt") as f:
        ids = [int(line.strip()) for line in f if line.strip()]
        
    counts = Counter(ids)
    top3 = [value for value, _ in counts.most_common(3)]
    return top3[0] * top3[1] * top3[2]
    
print(main())