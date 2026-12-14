import os,bisect
f,=os.listdir('/input')
w=open(f'/output/{f[:-2]}out','w')
for l in list(open(f'/input/{f}'))[2::2]:
 d=[]
 for x in map(int,l.split()):j=bisect.bisect_left(d,x);d[j:j+1]=[x]
 print(len(d),file=w)