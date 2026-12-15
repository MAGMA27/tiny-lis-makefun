import os, bisect
number, = os.listdir('/input')
for line in list(open('/input/'+number))[2::2]:
    rows = []
    for n in map(int, line.split()): rows[bisect.bisect(rows, n - 1): bisect.bisect(rows, n - 1) + 1] = n,
    print(len(rows), file=open('/output/'+number[:-2]+'out', 'a'))