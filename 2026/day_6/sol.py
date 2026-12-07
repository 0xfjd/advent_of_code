import re

# dictionary that will host our graph
links = {}

def add_link(i, j):
    if links.get(i) is None:
        links[i] = []
    links[i].append(j)

    if links.get(j) is None:
        links[j] = []
    links[j].append(i)

# graph construction
for line in open('input', 'r').readlines():
    numbers = list(map(int, re.findall(r'\d+', line)))
    for j in numbers[1:]:
        add_link(numbers[0], j)

# numpy array representing the grid, into which the graph will be sorted
import math, numpy as np
grid_size = int(math.sqrt(len(links)))
grid = np.zeros((grid_size, grid_size), dtype=int)

placed = set()

# select a first corner
for i in links:
    if len(links[i]) == 2:
        grid[0,0] = i
        placed.add(i)
        break

# fill the top row using the edge lights
for x in range(1,grid_size):
    old = grid[0,x-1]
    for new in links[old]:
        if len(links[new]) <= 3 and new not in placed:
            grid[0,x] = new
            placed.add(new)
            break

# fill every following row using the previous one
for y in range(1,grid_size):
    # find top left
    for i in links[grid[y-1,0]]:
        if i not in placed:
            grid[y,0] = i
            placed.add(i)
            break

    # now fill the rest
    for x in range(1,grid_size):
        for i in links[grid[y,x-1]]:
            if i in links[grid[y-1,x]] and not i in placed:
                grid[y,x] = i
                placed.add(i)
                break

def get_coords(grid):
    coords = [(grid_size, grid_size)] * 4
    to_write = 4
    for y in range(grid_size):
        for x in range(grid_size):
            i = grid[y,x]
            if i < 4:
                coords[i-1] = (x,y)
                to_write -= 1
            elif i == 2026:
                coords[3] = (x,y)
                to_write -= 1
            if to_write == 0:
                return coords

def transpose(grid):
    return grid.T

def rotate(grid):
    new_grid = np.empty(grid.shape, dtype=int)
    for y in range(grid_size):
        for x in range(grid_size):
            new_grid[x,grid_size-y-1] = grid[y,x]
    return new_grid

def flip(grid):
    return grid[:,::-1]

o1, o2, o3, o2026 = tuple(map(np.array, get_coords(grid)))
print("original triangle:", o1 - o2, o1 - o3, o2 - o3)

n1 = np.array([47, 30])
n2 = np.array([29, 59])
n3 = np.array([56, 35])
print("transformed triangle:", n1 - n2, n1 - n3, n2 - n3)

a1, a2, a3, a2026 = tuple(map(np.array, get_coords(rotate(flip(grid)))))
print("flipped (x-axis) then rotated (clockwise) triangle:", a1 - a2, a1 - a3, a2 - a3)
print("transformed and translated 2026 point:", a2026 + (np.array([47, 30]) - a1))
