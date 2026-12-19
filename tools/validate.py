import sys,re
# usage: python3 tools/validate.py src.txt  -> prints problems; exit 1 if any
L=open(sys.argv[1],encoding='utf8').read().splitlines()
sc=[];prev=None;bad=[];n=0;probs=[]
for l in L:
    if not l.strip():continue
    if l.startswith('## '):
        if l.count('|')!=2:probs.append('scene header needs 2 | separators: '+l[:40])
        sc.append(0);prev=None;continue
    if ':' not in l:probs.append('line without speaker: '+l[:40]);continue
    s,t=l.split(':',1);n+=1;sc[-1]+=1
    if s!=s.upper() or ' ' in s:probs.append(f'turn {n}: speaker not UPPERCASE single token: {s}')
    if s==prev:bad.append(n)
    prev=s
w=[len(l.split(':',1)[1].split()) for l in L if l.strip() and not l.startswith('## ') and ':' in l]
if n!=180:probs.append(f'turns={n}, need 180')
if sc!=[30]*6:probs.append(f'scene turn counts={sc}, need six 30s')
if bad:probs.append(f'same speaker twice in a row at turns {bad[:10]}')
if sum(x>=40 for x in w)<20:probs.append(f'long turns (>=40 words)={sum(x>=40 for x in w)}, need >=20')
if sum(w)<3300:probs.append(f'words={sum(w)}, need >=3300')
print(f'turns={n} scenes={sc} words={sum(w)} long={sum(x>=40 for x in w)}')
for p in probs:print('PROBLEM:',p)
sys.exit(1 if probs else 0)
