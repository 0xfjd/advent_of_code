import itertools

octal_button = lambda i : int(oct(i)[2:])
bksp_button = lambda i : int(i/10)

def make_button(s):
    # stip [ ]
    s = s[1:-1]
    
    # constant operators
    if s == 'oct':
        return octal_button
    elif s == 'bksp':
        return bksp_button

    # number-dependant ones
    else:
        # operator-prefixed operations
        if s[0] == '*':
            return lambda i : i * int(s[1:])
        elif s[0] == '/':
            return lambda i : int(i / int(s[1:]))
        # number-prefixed operations
        else:
            split = s.split('->')
            if len(split) == 1:
                return lambda i : i * 10 + int(split[0])
            else:
                old = str(int(split[0]))
                new = str(int(split[1]))
                return lambda i : \
                    int("".join(map(lambda c : new if c == old else c, str(i))))

buttons = list(map(make_button, open("input", 'r').readline()[:-1].split(" ")))
operations = list(itertools.product(buttons, buttons, buttons))

apply_operation = lambda t : t[2](t[1](t[0](0)))

def safe_button(button, i):
    j = button(i)
    return j if j < 10000 else i

todo = set([0])
done = set()
while todo:
    new = set()
    for button in buttons:
        for number in todo:
            done.add(number)
            new.add(safe_button(button, number))
    todo = new.difference(done)

print(sum(set(map(apply_operation, operations))), sum(done))

