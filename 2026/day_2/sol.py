program = open("input", 'r').readline().split('\n')[0]

int_to_color = 'roygbv'
color_to_int = {c:i for i,c in enumerate(int_to_color)}

def travel(prog):
    current_color = 0
    travelled = 0
    for c in prog:
        new_color = color_to_int[c]
        step = new_color - current_color
        if step <= 0:
            step += 6
        travelled += step
        current_color = new_color
    return travelled

def succ(prog, letter):
    count = 0
    succed = []
    for i in range(len(prog)):
        if prog[i] == letter:
            count += 1
        else:
            succed.append(prog[i])
    return "".join(succed), count

def rearrange(prog):
    current_color = 0
    new_prog = []
    while len(prog):
        prog, count = succ(prog, int_to_color[current_color])
        if count:        
            new_prog.append(count * int_to_color[current_color])
        current_color = current_color - 1
        if current_color < 0:
            current_color += 6
    return "".join(new_prog)

print(travel(program), travel(rearrange(program)))
