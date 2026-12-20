from os import*
from re import*
f=listdir('/input')[0]
print(sum(map(int,findall(r'took=(\d{1,30})ms',open('/input/'+f).read()))),file=open('/output/'+f[:-2]+'out','w'))
