with open("input.txt") as f:
    grid = [line.strip() for line in f if line.strip()]

rows = len(grid)
cols = len(grid[0])
total = 0

for r in range(rows):
    for c in range(cols):
        if grid[r][c] != "#":
            continue

        size = 1
        while r + size < rows and c + size < cols:
            top_right = grid[r][c + size]
            bottom_left = grid[r + size][c]
            bottom_right = grid[r + size][c + size]

            if top_right == "#" and bottom_left == "#" and bottom_right == "#":
                total += 1

            size += 1

print("Da 1st answer:",total)

trees = set()
for r, row in enumerate(grid):
    for c, ch in enumerate(row):
        if ch == "#":
            trees.add((r, c))

tree_list = list(trees)
matches = 0

for r1, c1 in tree_list:
    for r2, c2 in tree_list:
        if (r1, c1) == (r2, c2):
            continue

        dr = r2 - r1
        dc = c2 - c1

        p3 = (r1 - dc, c1 + dr)
        p4 = (r2 - dc, c2 + dr)

        if p3 in trees and p4 in trees:
            matches += 1

print("Da 2st Answer:",matches // 4)h
