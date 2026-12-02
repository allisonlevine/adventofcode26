from collections import Counter
cycle = "roygbv"

with open("input.txt") as f:
    program = f.read().strip()
#part 1
pos = 0 
totalDistance1 = 0
lengthOfCycle = len(cycle)


for target in program:
    steps = 0
    while True:
        steps += 1
        pos = (pos + 1) % lengthOfCycle
        if cycle[pos] == target:
            break
    totalDistance1 += steps

print("Total 1st distance:", totalDistance1)
#part 2
rearrangedDistance = 0
counts = Counter(program)
rPos = cycle.index("r")


for _ in range(len(program)):
    for dist in range(6,0,-1):
        candidate = cycle[(rPos + dist) % lengthOfCycle]
        if counts[candidate] > 0:
            counts[candidate] -= 1
            rearrangedDistance += dist
            rPos =  (rPos + dist) % lengthOfCycle
            break

print("Total rearranged distance:", rearrangedDistance)
