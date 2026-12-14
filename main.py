import os,bisect
g=os.getenv
i=g('MAKEFUN_INPUT_DIR','/input')
o=g('MAKEFUN_OUTPUT_DIR','/output')
f=os.listdir(i)[0]
with open(f'{o}/{f[:-2]}out','w')as w:
 for l in[*open(f'{i}/{f}')][2::2]:
  d=[]
  for x in map(int,l.split()):d[(j:=bisect.bisect_left(d,x)):j+1]=[x]
  print(len(d),file=w)
