import sys
# usage: ins.py file  < spec ; spec blocks: "@@ anchor-substring" line then lines to insert after the line containing anchor (first match)
f=sys.argv[1]
L=open(f,encoding='utf8').read().split('\n')
spec=sys.stdin.read().split('\n')
blocks=[];cur=None
for s in spec:
    if s.startswith('@@ '):
        cur=[s[3:],[]];blocks.append(cur)
    elif s.strip() and cur is not None:cur[1].append(s)
for a,ls in blocks:
    idx=[i for i,l in enumerate(L) if a in l]
    if not idx:print('NOANCHOR',a);continue
    i=idx[0];L[i+1:i+1]=ls
open(f,'w',encoding='utf8').write('\n'.join(L))
