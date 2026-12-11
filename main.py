import glob,bisect as b
p=glob.glob('/input/*')[0];q=map(int,open(p).read().split());r=[]
for _ in range(next(q)):
 t=[]
 for x in [next(q) for _ in range(next(q))]:
  j=b.bisect_left(t,x);t[j:j+1]=[x]
 r+=[str(len(t))]
open('/output/'+p[7:-3]+'.out','w').write('\n'.join(r))