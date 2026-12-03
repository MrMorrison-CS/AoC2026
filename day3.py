
def getMap():
    map = open('input3.txt', 'r').readlines()
    return map


def count_squares(grid):
    """Count axis-aligned squares whose four corners are all trees ('#')."""
    rows = len(grid)
    # For each row, store the column indices of trees.
    trees = [[c for c, ch in enumerate(line) if ch == '#'] for line in grid]

    count = 0
    for r in range(rows):
        cols = trees[r]
        for i in range(len(cols)):
            for j in range(i + 1, len(cols)):
                c1, c2 = cols[i], cols[j]
                d = c2 - c1                  # side length
                r2 = r + d
                if r2 >= rows:
                    break                    # larger d only goes further down
                row2 = grid[r2]
                if c2 < len(row2) and row2[c1] == '#' and row2[c2] == '#':
                    count += 1
    return count

def partTwo(grid):
    """Count squares at any rotation whose four corners are all trees."""
    trees = [(r, c) for r, line in enumerate(grid) for c, ch in enumerate(line) if ch == '#']
    tset = set(trees)
    total = 0
    for (r1, c1) in trees:
        for (r2, c2) in trees:
            if (r1, c1) == (r2, c2):
                continue
            dr, dc = r2 - r1, c2 - c1
            # rotate (dr, dc) by 90 degrees -> (-dc, dr)
            if (r1 - dc, c1 + dr) in tset and (r2 - dc, c2 + dr) in tset:
                total += 1
    return total // 4



lines = getMap()
print(count_squares(lines))
print(partTwo(lines))
