from bisect import*
import os
p,=os.listdir('/input')
d=[*map(int,open('/input/'+p).read().split())][1:]
r=''
while d:
 b=[]
 for x in d[1:d[0]+1]:j=bisect_left(b,x);b[j:j+1]=x,
 d=d[d[0]+1:];r+=f'{len(b)}\n'
open(f'/output/{p[:-2]}out','w').write(r)