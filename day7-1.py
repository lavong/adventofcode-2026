with open('day7.txt') as f:
    input = f.read().strip()

    locations = {}
    instructions = {}
    for line in input.splitlines():
        s = line.split()
        id = s[0]
        if 'is at' in line:
            x, y = s[-1].split(',')
            locations[id] = (int(x), int(y))
        elif 'from' in line:
            dx, dy = s[2].split(',')
            src = s[-1]
            instructions[id] = ('from', src, int(dx), int(dy))
        elif 'between' in line:
            a = s[3]
            b = s[-1]
            instructions[id] = ('between', a, b)

    while 'SHOVEL' not in locations and len(instructions) > 0:
        done = set()
        for id, i in instructions.items():
            if 'from' == i[0] and i[1] in locations:
                x, y = locations[i[1]]
                dx = i[2]
                dy = i[3]
                locations[id] = (x + dx, y + dy)
                done.add(id)
            elif 'between' == i[0] and i[1] in locations and i[2] in locations:
                x1, y1 = locations[i[1]]
                x2, y2 = locations[i[2]]
                locations[id] = (int((x1 + x2) / 2), int((y1 + y2) / 2))
                done.add(id)
        instructions = { id:i for id,i in instructions.items() if id not in done }

    print(','.join(map(str, locations['SHOVEL'])))
