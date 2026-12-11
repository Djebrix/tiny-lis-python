from bisect import*;import os
e=os.environ.get
i=e('INPUT_FILE')or'/input/'+os.listdir('/input')[0]
z=iter(map(int,open(i).read().split()))
o=[]
for _ in range(next(z)):
 t=[]
 for _ in range(next(z)):x=next(z);j=bisect_left(t,x);t[j:j+1]=[x]
 o+=len(t),
os.makedirs('/output',0o777,1)
print(*o,sep='\n',file=open(e('OUTPUT_FILE')or'/output/'+i[7:-3]+'.out','w'))
