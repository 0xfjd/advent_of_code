def check_sequence_length(s: str, l: int) -> bool:
    for i in range(l):
        letter = s[i]
        i += l
        while i < len(s):
            if s[i] != '?':
                if letter == '?':
                    letter = s[i]
                elif letter != s[i]:
                    return False
            i += l
    return True

def find_shortest_sequence(s: str) -> int:
    # find color number
    colors = set(filter(lambda c:c!='?', s))
    
    if len(colors) <= 1:
        return 1

    # max size = length of string without the trailing ?
    max_length = len(s)
    while max_length > 0 and s[max_length - 1] == '?':
        max_length -= 1

    # find smallest sequence
    for i in range(len(colors), max_length):
        if check_sequence_length(s, i):
            return i

    # no shorter sequence passes, let's return the whole thing
    return max_length

barcodes = list(map(lambda line : line.split('\n')[0], open("input", 'r').readlines()))
print(sum(map(find_shortest_sequence, barcodes)), find_shortest_sequence("".join(barcodes)))
