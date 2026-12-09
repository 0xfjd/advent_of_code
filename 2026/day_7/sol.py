import numpy as np

class Node:
    def __init__(self, name):
        self.name = name
        self.links = []
        self.pos = None

    def __str__(self):
        return self.name

    def connect(self, link):
        if not link in self.links:
            self.links.append(link)

    def find_inner_self(self):
        visited = set()
        
        class StackLink:
            def __init__(self, link):
                self.link = link
                self.node_stack = [n for n in link.nodes if not n in visited]

            def __bool__(self):
                return bool(self.node_stack)

        class StackNode:
            def __init__(self, node):
                self.node = node
                visited.add(node)
                print(f"Visiting {node}")
                self.link_stack = [StackLink(l) for l in node.links]# if not l in visited]

            def __bool__(self):
                return bool(self.link_stack) and self.node.pos is None
        
        node_stack = [StackNode(self)]

        print(f"Starting from {node_stack[0].node}")
        # while we haven't gone back to the root
        while node_stack:
            print(f"Node stack is {len(node_stack)}-long, " +
                  f"top node is {node_stack[-1].node} with {len(node_stack[-1].link_stack)} links")
            if node_stack[-1]:
                # we can still explore from current node, grab a link
                link_stack = node_stack[-1].link_stack
                print(f"\tLink stack is {len(link_stack)}-long, top link is {link_stack[-1].link} with " +
                      f"{len(link_stack[-1].node_stack)} nodes")
                #visited.add(link_stack[-1].link)
                #print(f"\tVisiting {link_stack[-1].link}")
                if link_stack[-1].link.solve():
                    # this node is now placed, go back to previous one
                    print(f"{node_stack[-1].node} found at {node_stack[-1].node.pos}")
                    node_stack.pop()
                    continue

                # can't solve this link, can we explore from it?
                if link_stack[-1]:
                    node_stack.append(StackNode(link_stack[-1].node_stack.pop()))
                else:
                    link_stack.pop()
            else:
                # gotta go back, unvisit the node so it can be accessed later
                print(f"{node_stack[-1].node} is a deadend")
                #node = node_stack[-1].node
                #visited.remove(node)
                #for link in node.links:
                #    visited.remove(link)
                node_stack.pop()

        return not self.pos is None

class Link:
    def __init__(self):
        self.nodes = []

    def __str__(self) -> str:
        return "x"

    def solve(self) -> bool:
        return True

class At(Link):
    def __init__(self, node, pos):
        self.nodes = [node]
        self.node = node
        self.pos = pos
        node.connect(self)

    def __str__(self):
        return f'{self.node} = {self.pos}'

    def solve(self):
        self.node.pos = self.pos
        return True

class From(Link):
    def __init__(self, src: Node, dst: Node, path):
        self.nodes = [dst, src]
        self.src = src
        self.dst = dst
        self.path = path
        src.connect(self)
        dst.connect(self)

    def __str__(self):
        return f'{self.dst} = {self.src} + {self.path}'

    def solve(self):
        if not self.src.pos is None:
            self.dst.pos = self.src.pos + self.path
            return True
        elif not self.dst.pos is None:
            self.src.pos = self.dst.pos - self.path
            return True
        else:
            return False

class Between(Link):
    def __init__(self, a, m, b):
        self.nodes = [m, b, a]
        self.a = a
        self.m = m
        self.b = b
        a.connect(self)
        m.connect(self)
        b.connect(self)

    def __str__(self):
        return f'{self.m} = ({self.a} + {self.b}) / 2'

    def solve(self):
        p = (self.a.pos, self.m.pos, self.b.pos)
        known = sum([int(not x is None) for x in p])

        if known < 2:
            return False
        elif known == 3:
            return True

        if p[0] is None:
            self.a.pos = 2 * p[1] - p[2]
        elif p[1] is None:
            self.m.pos = ((p[0] + p[2])/2).astype(int)
        elif p[2] is None:
            self.b.pos = 2 * p[1] - p[0]
        return True

# parse
nodes = {}
links = set()
at_links = set()

word_to_pos = lambda w : np.array(tuple(map(int, w.split(","))))

def new_node(w):
    n = nodes.get(w)
    if n is None:
        n = Node(w)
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
        a, m, b = new_node(words[3]), new_node(words[0]), new_node(words[5])
        links.add(Between(a, m, b))
    else:
        dst, src = new_node(words[0]), new_node(words[4])
        links.add(From(src, dst, word_to_pos(words[2])))

nodes['X'].find_inner_self()
