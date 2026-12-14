import os
from bisect import*
i=os.getenv('MAKEFUN_INPUT_DIR','/input');o=os.getenv('MAKEFUN_OUTPUT_DIR','/output');f,=os.listdir(i)
a=list(map(int,open(i+'/'+f).read().split()));p=1;r=''
for _ in[0]*a[0]:
 d=[]
 for x in a[p+1:p+a[p]+1]:
  j=bisect_left(d,x);d[j:j+1]=x,
 p+=a[p]+1;r+=f'{len(d)}\n'
open(o+'/'+f[:-2]+'out','w').write(r)
