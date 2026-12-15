import os,bisect
f,=os.listdir('/input')
w=open('/output/'+f[:-2]+'out','w')
for l in list(open('/input/'+f))[2::2]:
 d=[]
 for i in map(int,l.split()):d[bisect.bisect(d,i-1):bisect.bisect(d,i-1)+1]=[i]
 print(len(d),file=w)