from bisect import*
import os
p=os.listdir('/input')[0]
d=list(map(int,open('/input/'+p).read().split()))
i=1;r=[]
while i<len(d):
 n=d[i];i+=1;b=[]
 for x in d[i:i+n]:j=bisect_left(b,x);b[j:j+1]=[x]
 i+=n;r.append(str(len(b)))
open('/output/'+p[:-2]+'out','w').write('\n'.join(r))
