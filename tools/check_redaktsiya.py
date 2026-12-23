#!/usr/bin/env python3
"""Редакция 대본 규격 검사. 사용: python3 tools/check_redaktsiya.py FILE..."""
import re, sys

failed = 0
for path in sys.argv[1:]:
    text = open(path, encoding='utf-8').read()
    body = text.split('## 핵심 표현')[0]
    errors = []
    lines = body.split('\n')
    scenes, turns, prev = [], [], None
    for i, line in enumerate(lines):
        if line.startswith('## Сцена'):
            scenes.append(set())
            continue
        m = re.match(r'\*\*(\d+)\. (.+?):\*\* (.+)$', line)
        if not m:
            continue
        n, who, ru = int(m[1]), m[2], m[3].strip()
        turns.append(n)
        if scenes:
            scenes[-1].add(who)
        if n != len(turns):
            errors.append(f'번호 어긋남 {n}')
        if who == prev:
            errors.append(f'화자 연속 {n}')
        prev = who
        if len(ru.split()) > 35:
            errors.append(f'35단어 초과 {n}')
        if re.search(r'[0-9]', ru):
            errors.append(f'숫자 {n}')
        if re.search(r'[가-힣]|[A-Za-z]{2,}', ru):
            errors.append(f'러시아어 줄에 다른 문자 {n}')
        if not line.endswith('  ') or i + 1 >= len(lines) or not re.match(r'\*.*[가-힣].*\*$', lines[i + 1]):
            errors.append(f'번역 형식 {n}')
    if not 130 <= len(turns) <= 150:
        errors.append(f'턴 수 {len(turns)}')
    if not 8 <= len(scenes) <= 12:
        errors.append(f'장면 수 {len(scenes)}')
    errors += [f'장면 {k} 화자 1명' for k, s in enumerate(scenes, 1) if len(s) < 2]
    rows = re.findall(r'^\| (?:A2|B1|B2|C1) \|', text, re.M)
    if len(rows) < 12:
        errors.append(f'핵심 표현 {len(rows)}개')
    failed += bool(errors)
    print(path, len(turns), 'OK' if not errors else errors[:12])
sys.exit(1 if failed else 0)
