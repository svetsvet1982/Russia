import sys,json
# usage: patch.py file patchfile.py ; patchfile defines R (list of (anchor, newline)) and I (list of (anchor, [newlines]))
f=sys.argv[1];ns={}
exec(open(sys.argv[2],encoding='utf8').read(),ns)
L=open(f,encoding='utf8').read().split('\n')
def find(a):
    m=[i for i,l in enumerate(L) if a in l]
    assert len(m)==1,(a,len(m))
    return m[0]
for a in ns.get('D',[]):
    del L[find(a)]
for a,n in ns.get('R',[]):
    L[find(a)]=n
for a,add in ns.get('A',[]):
    i=find(a);L[i]=L[i].rstrip()+add
for a,ns_ in ns.get('I',[]):
    i=find(a);L[i+1:i+1]=ns_
open(f,'w',encoding='utf8').write('\n'.join(L))
