import re,sys
f=sys.argv[1];target=int(sys.argv[2]);minw=int(sys.argv[3]) if len(sys.argv)>3 else 34
L=open(f,encoding='utf8').read().split('\n')
def words():
    return sum(len(l.split(':',1)[1].split()) for l in L if l.strip() and not l.startswith('##'))
cands=[]
for i,l in enumerate(L):
    if not l.strip() or l.startswith('##'):continue
    sp,t=l.split(':',1)
    if len(t.split())<minw or 'В. Волков' in t or 'И. Б' in t or '«И.' in t or 'Не я' in t:continue
    ss=re.split(r'(?<=[.!?…])\s+',t.strip())
    if len(ss)<4 or max(len(s.split()) for s in ss[1:-1])<10:continue
    cands.append(i)
cands.sort(key=lambda i:-len(L[i].split()))
log=[]
for i in cands:
    if words()<=target:break
    sp,t=L[i].split(':',1)
    ss=re.split(r'(?<=[.!?…])\s+',t.strip())
    mid=list(range(1,len(ss)-1))
    k=max(mid,key=lambda j:len(ss[j].split()))
    log.append((i,ss[k]))
    del ss[k]
    L[i]=sp+': '+' '.join(ss)
open(f,'w',encoding='utf8').write('\n'.join(L))
for i,s in log:print(i,'-',s)
print(words())
