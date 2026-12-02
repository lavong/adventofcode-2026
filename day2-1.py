with open('day2.txt') as f:
    input = f.read().strip()

    color_pattern = 'roygbv'

    distance_travelled = 0
    for color in input:
        distance_travelled += 1
        while color_pattern[distance_travelled % len(color_pattern)] != color:
            distance_travelled += 1

    print(distance_travelled)
