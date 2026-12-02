from collections import Counter
import math

with open("input.txt") as f:
    ids = [int(line.strip()) for line in f if line.strip()]

counts = Counter(ids)
rankedIds = [item for item, count in counts.most_common()]
topThree = math.prod(rankedIds[:3])
bottomThree = math.prod(rankedIds[-3:])

print("1st Answer: ", topThree)
print("2st Answer: ", bottomThree)
