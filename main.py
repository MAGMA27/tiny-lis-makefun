import os, bisect
number, = os.listdir('/input')
for line in list(open('/input/'+number))[2::2]:
    rows = []
    for numbers in map(int, line.split()): rows[bisect.bisect(rows, numbers - 1): bisect.bisect(rows, numbers - 1) + 1] = numbers,
    print(len(rows), file=open('/output/'+number[:-2]+'out','a'))