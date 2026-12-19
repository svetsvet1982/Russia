import sys
sc=int(sys.argv[2]);L=open(sys.argv[1],encoding='utf8').read().splitlines()
n=0;k=0
for l in L:
    if l.startswith('## '):
        n+=1;k=0;continue
    if n==sc:
        k+=1;print(k,l[:70],len(l.split())-1)
