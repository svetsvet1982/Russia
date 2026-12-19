import sys
L=open(sys.argv[1],encoding='utf8').read().splitlines()
sc=0
for l in L:
    if l.startswith('## '):sc+=1;print('--',sc);continue
    w=len(l.split(':',1)[1].split())
    if w>=24:print(w,l[:70])
