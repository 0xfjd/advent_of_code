import numpy as np

char_grid = list(map(lambda s:s.split('\n')[0], open("input", 'r').readlines()))
grid = np.array([list(map(lambda c : 1 if c == '#' else 0, line)) for line in char_grid])

# normal, sane squares
squares = 0
for x in range(grid.shape[1]):
    for y in range(grid.shape[0]):
        if grid[y,x]:
            for size in range(1, min(grid.shape[0] - y, grid.shape[1] - x)):
                if grid[y,x+size] and grid[y+size,x] and grid[y+size,x+size]:
                    squares += 1
                    print(x, y, size)
print(squares)

# filthy rotated swindlers
squares = 0
for x in range(grid.shape[1]):
    for y in range(grid.shape[0]):
        for s in range(1, min(grid.shape[0] - y, grid.shape[1] - x)):
            for r in range(s):
                if grid[y+r,x] and grid[y,x+s-r] and grid[y+s,x+r] and grid[y+s-r,x+s]:
                    squares += 1
                    print(x, y, s, r)
print(squares)
