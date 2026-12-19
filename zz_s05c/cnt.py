import sys
L=[l for l in open(sys.argv[1],encoding='utf8').read().splitlines() if l.strip()]
sc=-1;out=[]
for l in L:
    if l.startswith('## '): sc+=1;out.append([]);continue
    out[sc].append(len(l.split(':',1)[1].split()))
for i,o in enumerate(out):print(i+1,len(o),sum(o),sum(x>=40 for x in o))
