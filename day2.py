#AoC Day 2
from collections import Counter
PATTERN = 'roygbv'

def getProgram():
    program = open('input2.txt','r').read()
    print(program)
    return program

def getDist(prog):
    pos = 0
    total = 0
    for each in prog.strip():
        target = PATTERN.index(each)
        dist = (target - pos)%6
        if dist == 0:
            dist = 6
        total += dist
        pos = target
    return total

def part2(prog):
    counts = Counter(ch for ch in prog.lower())
    remaining = [counts[c] for c in PATTERN]
    pos = 0
    total = 0

    while any(remaining):
        if remaining[pos]:
            total += 6 * remaining[pos]   # all instructions of this color
            remaining[pos] = 0
        else:
            best = max((i for i in range(6) if remaining[i]),
                       key=lambda i: (i - pos) % 6)
            total += (best - pos) % 6     # move to the furthest available color
            remaining[best] -= 1
            pos = best
    return total
    
    
#main
program = getProgram()
dist = getDist(program)
print("pt1:", dist)
maxDist = part2(program)
print("pt2:", maxDist)