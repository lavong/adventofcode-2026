with open('day8.txt') as f:
    input = f.readlines()
    seed = input[0].split()[-1]
    start = int(input[1].split()[-1])
    length = int(input[2].split()[-1])

    end = start + length
    ext = seed
    n = 0
    while len(ext) < end:
        ext += ''.join(reversed(ext[n:2*n+1]))
        n += 1

    print(ext[start-1:end-1])
