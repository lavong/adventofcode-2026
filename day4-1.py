from itertools import product

with open('day4.txt') as f:
    input = f.read().strip()

    def matches(l, p):
        for i in range(len(l)):
            if l[i] != '?' and l[i] != p[i % len(p)]:
                return False
        return True

    instructions = 0
    for line in input.splitlines():
        chars = set(line)-{'?'}
        if len(chars) == 0:
            instructions += 1
            continue
        for i in range(1, 1 + len(line)):
            instruction = 0
            for pattern in product(chars, repeat = i):
                if matches(line, ''.join(pattern)):
                    instruction = i
                    break
            if instruction > 0:
                instructions += instruction
                break

    print(instructions)
