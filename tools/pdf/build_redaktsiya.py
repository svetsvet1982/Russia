#!/usr/bin/env python3
"""《Редакция》 시즌별 PDF 생성. 사용(저장소 루트): python3 tools/pdf/build_redaktsiya.py"""
import re, subprocess, tempfile
from pathlib import Path

root = Path(__file__).resolve().parents[2]
src = root / 'redaktsiya' / 'episodes'
tools = root / 'tools' / 'pdf'
out = root / 'pdf'
seasons = {1: ('Позывные', '호출 부호', 'B1→B2'), 2: ('Источники', '취재원', 'B2'),
           3: ('Дебаты', '토론', 'B2'), 4: ('Вброс', '가짜 정보 투척', 'B2→C1'),
           5: ('Рекламодатели', '광고주', 'C1'), 6: ('Честь и достоинство', '명예와 품위', 'C1')}

for n, (ru, ko, level) in seasons.items():
    eps = sorted(src.glob(f's{n}e*.md'))
    assert len(eps) == 12, (n, len(eps))
    buf = [f'<div class="cover"><div class="cover-title">РЕДАКЦИЯ</div>'
           f'<div class="cover-season">Сезон {n} · {ru}</div>'
           f'<div class="cover-sub">시즌 {n} · {ko}</div>'
           f'<div class="cover-meta">12 эпизодов · {level}</div>'
           f'<div class="cover-note">모든 방송국·인물·기관·사건은 허구입니다</div></div>\n',
           '<div class="toc"><div class="toc-title">Содержание · 목차</div><ul>']
    bodies = []
    for k, path in enumerate(eps, 1):
        lines = path.read_text(encoding='utf-8').splitlines()
        title = re.sub(r'^# 《Редакция》 S\dE\d\d\. ', '', lines[0])
        assert title != lines[0], path
        buf.append(f'<li><a href="#ep{k}">{k}. {title}</a></li>')
        body = []
        for line in lines[1:]:
            line = re.sub(r' 장면 설계는 \[.*$', '', line)
            if line.startswith('> '):
                line += '  '
            body.append('#' + line if line.startswith('## ') else line)
        bodies.append(f'\n\n## {k}. {title} {{#ep{k}}}\n\n' + '\n'.join(body))
    buf.append('</ul></div>\n')
    with tempfile.TemporaryDirectory() as tmp:
        md, html = Path(tmp, 's.md'), Path(tmp, 's.html')
        md.write_text('\n'.join(buf) + '\n'.join(bodies) + '\n', encoding='utf-8')
        subprocess.run(['pandoc', str(md), '-s', '--embed-resources', '--css', str(tools / 'redaktsiya.css'),
                        '--metadata', f'pagetitle=Редакция S{n}', '-o', str(html)], check=True)
        pdf = out / f'redaktsiya_season{n}.pdf'
        subprocess.run(['node', str(tools / 'print_redaktsiya.js'), str(html), str(pdf), f'РЕДАКЦИЯ · Сезон {n}'], check=True)
        print(pdf.name, pdf.stat().st_size // 1024, 'KB')
