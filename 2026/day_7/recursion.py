import numpy as np

position = {}
places = set()
placed = set()

word_to_pos = lambda w : np.array(tuple(map(int, w.split(","))))

# first pass to fill places that are directly linked

def is_at(place, pos):
    places.add(place)
    placed.add(place)
    def f():
        print(f"{place} = {pos}")
        return pos
    position[place] = f

def is_from(place, source, path):
    places.add(place)
    places.add(source)
    placed.add(place)
    def f():
        print(f"{place} = {source} + {path}")
        return position[source]() + path
    position[place] = f

def is_between(place, a, b):
    places.add(place)
    places.add(a)
    places.add(b)
    placed.add(place)
    def f():
        print(f"{place} = {a} + {b} / 2")
        return ((position[a]() + position[b]())/2).astype(int)
    position[place] = f

for line in open("input", 'r').readlines():
    words = line[:-1].split(" ")
    if words[2] == 'at':
        is_at(words[0], word_to_pos(words[3]))
    elif words[2] == "between":
        is_between(words[0], words[3], words[5])
    else:
        is_from(words[0], words[4], word_to_pos(words[2]))

print(f"SHOVEL = {position['SHOVEL']()}")
import sys
sys.exit(0)

# second pass to fill places that require an instruction symmetry

def from_is(place, dest, path):
    placed.add(place)
    def f():
        print(place)
        return position[dest]() - path
    position[place] = f

def between_is(place, middle, edge):
    placed.add(place)
    def f():
        print(place)
        m = position[middle]()
        e = position[edge]()
        return 2 * m - e
    position[place] = f

for line in open("input", 'r').readlines():
    words = line[:-1].split(" ")
    if words[2] == 'at':
        continue
    elif words[2] == "between":
        if words[3] not in placed or words[5] not in placed:
            if words[3] not in placed:
                new = 3
                old = 5
            else:
                new = 5
                old = 3
            between_is(words[new], words[0], words[old])

# third pass to erase places that have two symmetric from

to_remove = {p : [] for p in places}

for line in open("input", 'r').readlines():
    words = line[:-1].split(" ")
    if words[2] not in ("at", "between"):
        to_remove[words[4]].append((words[0], word_to_pos(words[2])))

for begone,thot in to_remove.items():
    if len(thot) == 2:
        #placed.add(begone)
        position[thot[0][0]] = lambda : position[thot[1][0]]() + thot[0][1] - thot[1][1]
        position[thot[1][0]] = lambda : position[thot[0][0]]() + thot[1][1] - thot[0][1]

# please babe just one more pass only one more istg it'll work this time
# jokes aside: this one removes from + between dangling nodes

to_remove = {p : [] for p in places}

for line in open("input", 'r').readlines():
    words = line[:-1].split(" ")
    if words[2] not in ("at", "between"):
        to_remove[words[4]].append((words[0], word_to_pos(words[2])))

for begone,thot in to_remove.items():
    if len(thot) == 2:
        #placed.add(begone)
        position[thot[0][0]] = lambda : position[thot[1][0]]() + thot[0][1] - thot[1][1]
        position[thot[1][0]] = lambda : position[thot[0][0]]() + thot[1][1] - thot[0][1]

# print(position['SHOVEL'](), position['X']())
