with open('day1.txt') as f:
    lines = f.readlines()

    bucket = {}    
    for x in lines:
        if x in bucket.keys():
            bucket[x] += 1
        else:
            bucket[x] = 1
    sorted_dict = sorted(bucket.items(), key=lambda item: item[1], reverse=True)

    print(int(sorted_dict[0][0])*int(sorted_dict[1][0])*int(sorted_dict[2][0]))
