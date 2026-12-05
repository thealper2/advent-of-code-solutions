def main():
    with open("input.txt") as f:
        program = f.read().strip()
        
    colors = "roygbv"
    position = 0
    total = 0 
    
    for instruction in program:
        target = colors.index(instruction)
        steps = (target - position) % 6
        if steps == 0:
            steps = 6
        total += steps
        position = target
        
    return total

print(main())