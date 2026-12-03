with open('day3.txt') as f:
    input = f.readlines()
    map = [list(line.strip()) for line in input]

    trees = set()
    for y in range(len(map)):
        for x in range(len(map[0])):
            if map[y][x] == '#':
                trees.add((y, x))

    square_count = 0
    for (y1, x1) in trees:
        for (y2, x2) in trees:
            has_opposite_corners = (y1, x2) in trees and (y2, x1) in trees
            forms_square = has_opposite_corners and y1 < y2 and x1 < x2 and y2 - y1 == x2 - x1
            if forms_square:
                square_count += 1

    print(square_count)
