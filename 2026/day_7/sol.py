import numpy as np
from enum import Enum

class Node:
    def __init__(self):
        self.links = []
        self.pos = None

    def connect(self, link):
        if not link in self.links:
            self.links.append(link)

    def get_pos(self):
        if self.pos is None:
            for link in self.links:
                link.query(self)
        return self.pos

    def set_pos(self, pos):
        if self.pos is None:
            self.pos = pos
            for link in self.links:
                link.forward(self)

# Then link:
# - on query tries to figure out where one node is
# - on forward computes the position of every other node

class Link:
    def __init__(self):
        self.forwarded = False

    def query(self, sender):
        print("nop")

    def forward(self, sender):
        print("nop")

class At(Link):
    def __init__(self, node, pos):
        super().__init__()
        self.node = node
        self.pos = pos
        node.connect(self)

    def query(self, sender):
        self.node.set_pos(self.pos)

    def forward(self, sender):
        if not self.forwarded:
            self.forwarded = True
            self.node.set_pos(self.pos)

class From(Link):
    def __init__(self, src: Node, dst: Node, path):
        super().__init__()
        self.src = src
        self.dst = dst
        self.path = path
        src.connect(self)
        dst.connect(self)

    def query(self, sender: Node):
        target = self.dst if sender is self.src else self.src
        sign = 1 if sender is self.dst else -1
        pos = target.get_pos()
        if pos:
            return pos + sign * self.path
        else:
            return None

    # bypasses get_pos protocol since it knows already
    def forward(self, sender: Node):
        if not self.forwarded:
            self.forwarded = True
            if sender is self.src:
                self.dst.set_pos(self.src.pos + self.path)
            else:
                self.src.set_pos(self.dst.pos - self.path)

class Between(Link):
    def __init__(self, a, m, b):
        super().__init__()
        self.a = a
        self.m = m
        self.b = b
        a.connect(self)
        m.connect(self)
        b.connect(self)
        self.af = False
        self.mf = False
        self.bf = False

    def query(self, sender):
        for target in (self.a, self.b, self.m):
            if not sender is target:
                target.get_pos()

    def forward(self, sender):
        if self.forwarded:
            return

        if sender is self.a:
            self.af = True
        elif sender is self.m:
            self.mf = True
        elif sender is self.b:
            self.bf = True

        forwarders = int(self.af) + int(self.mf) + int(self.bf)
        if forwarders < 2:
            return

        self.forwarded = True
        a = self.a.pos if self.af else None
        m = self.m.pos if self.mf else None
        b = self.b.pos if self.bf else None

        if a is None:
            self.a.set_pos(2 * m - b)
        elif m is None:
            self.m.set_pos((a + b / 2).astype(int))
        elif b is None:
            self.b.set_pos(2 * m - a)

# parse
nodes = {}
links = set()
at_links = set()

word_to_pos = lambda w : np.array(tuple(map(int, w.split(","))))
def new_node(w):
    n = nodes.get(w)
    if n is None:
        n = Node()
        nodes[w] = n
        return n
    else:
        return n

for line in open("input", 'r').readlines():
    words = line[:-1].split(" ")
    if words[2] == 'at':
        node = new_node(words[0])
        at_links.add(At(node, word_to_pos(words[3])))
    elif words[2] == "between":
        a, m, b = new_node(words[0]), new_node(words[3]), new_node(words[5])
        links.add(Between(a, m, b))
    else:
        dst, src = new_node(words[0]), new_node(words[4])
        links.add(From(src, dst, word_to_pos(words[2])))
