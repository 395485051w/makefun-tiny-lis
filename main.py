from glob import*
from bisect import*
for f in glob('/input/*.in'):
 a=[*map(int,open(f).read().split())];i=1;o=''
 for _ in range(a[0]):
  n=a[i];i+=1;t=[]
  for x in a[i:i+n]:
   j=bisect_left(t,x);t[j:j+1]=x,
  i+=n;o+=f'{len(t)}\n'
 open('/output/'+f[7:-2]+'out','w').write(o)