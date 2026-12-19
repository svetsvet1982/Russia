import html,re,sys,json
M=json.load(open(sys.argv[2],encoding='utf8'))
SRC=sys.argv[1]; OUT=sys.argv[3]
scenes=[];
for l in open(SRC,encoding='utf8').read().splitlines():
    if l.startswith('## '):
        h,loc,tm=l[3:].split('|');scenes.append([h,loc,tm,[]]);continue
    sp,t=l.split(':',1);scenes[-1][3].append((sp,t.strip()))
cast={k:tuple(v) for k,v in M['cast'].items()}
vocab=[tuple(x) for x in M['vocab']];idioms=[tuple(x) for x in M['idioms']];grammar=M['grammar'];summ=M['summ']
allt=[t for s in scenes for _,t in s[3]];nw=sum(len(t.split()) for t in allt);nl=sum(len(t.split())>=40 for t in allt)
meta=f"총 {sum(len(s[3]) for s in scenes)}턴 (6장면 × 30턴) · 수준 {M['level']} · 가변 턴 길이(긴 턴 {nl}개) · 약 {round(nw,-1):,}단어"
# ---------- markdown
md=[f"# 제{M['season']}부 «{M['season_ru']}» — 제{M['num']}화 «{M['ru'].replace('<br>',' ')}»",f"_{M['ko']}_\n",'- '+meta]+['- '+x for x in M['info']]
n=0
for h,loc,tm,ls in scenes:
    md.append(f'\n### {h}\n_{loc} · {tm}_\n')
    for sp,t in ls:
        n+=1;md.append(f'{n}. **{sp}:** {t}')
md+=['\n---\n\n## 부록\n','### 핵심 어휘 25','| 러시아어 | 뜻 |\n|---|---|']+[f'| {a} | {b} |' for a,b in vocab]
md+=['\n### 관용·표현 3']+[f'{i+1}. **{a}** — {b}' for i,(a,b) in enumerate(idioms)]
md+=['\n### 문법 포인트']+['- '+g for g in grammar]
md+=['\n### 장면별 요약']+[f'{i+1}. {s}' for i,s in enumerate(summ)]
open(OUT+'.md','w',encoding='utf8').write('\n'.join(md)+'\n')
# ---------- html
e=html.escape
css='''
@page{size:A4;margin:16mm 17mm 15mm}
@page cover{size:A4;margin:0}
*{box-sizing:border-box}
body{font-family:"DejaVu Serif","WenQuanYi Zen Hei",serif;font-size:10pt;line-height:1.55;color:#1c1c1c;margin:0}
.sans{font-family:"DejaVu Sans","WenQuanYi Zen Hei",sans-serif}
.cover{page:cover;height:297mm;width:210mm;padding:0;display:flex;flex-direction:column;page-break-after:always;background:#12161d;color:#f1ede4}
.cover .top{padding:40mm 22mm 0}
.cover .kicker{letter-spacing:.25em;font-size:9pt;color:#c9a24b;text-transform:uppercase}
.cover h1{font-size:34pt;line-height:1.15;margin:10mm 0 3mm;font-weight:700}
.cover .sub{font-size:15pt;color:#c9a24b}
.cover .ko{font-size:12pt;margin-top:2mm;color:#cfc9bb}
.cover .rule{width:40mm;height:2px;background:#c9a24b;margin:12mm 0}
.cover .meta{font-size:9.5pt;color:#cfc9bb;line-height:1.9}
.cover .legend{margin-top:auto;padding:0 22mm 20mm;display:grid;grid-template-columns:1fr 1fr;gap:3px 18px;font-size:8.5pt}
.cover .legend div{display:flex;align-items:center;gap:7px}
.dot{width:9px;height:9px;border-radius:50%;display:inline-block;flex:none}
.page{padding:0}
.scene{break-before:page;margin:0}
.scene:first-of-type{break-before:auto}
.banner{display:flex;align-items:center;gap:12px;background:#12161d;color:#f1ede4;padding:9px 14px;border-radius:5px;margin:0 0 12px;break-after:avoid}
.banner .no{font-size:22pt;color:#c9a24b;font-weight:700;line-height:1}
.banner .h{font-size:11.5pt;font-weight:700}
.banner .l{font-size:8.5pt;color:#cfc9bb}
.row{display:grid;grid-template-columns:20px 74px 1fr;gap:0 6px;padding:4px 0;border-bottom:.5px solid #e4e0d6;break-inside:avoid}
.row .n{font-family:"DejaVu Sans",sans-serif;font-size:7pt;color:#aaa;padding-top:4px;text-align:right}
.row .s{font-family:"DejaVu Sans",sans-serif;font-size:7.4pt;font-weight:700;letter-spacing:.04em;padding-top:3px}
.row .t{font-size:10pt}
.row.long .t{background:#faf7ef;border-left:2.5px solid #c9a24b;padding:3px 8px;border-radius:0 4px 4px 0}
.app{break-before:page;padding:0}
.app h2{font-size:17pt;margin:0 0 6mm;border-bottom:2px solid #c9a24b;padding-bottom:3px}
.app h3{font-size:11pt;margin:7mm 0 2mm;color:#12161d}
.voc{display:grid;grid-template-columns:1fr 1fr 1fr;gap:3px 14px;font-size:9pt}
.voc div{border-bottom:.5px dotted #ccc;padding:2px 0}.voc b{font-weight:700}
.app ol,.app ul{margin:0;padding-left:1.3em;font-size:9.5pt}.app li{margin:2px 0}
'''
b=[f'<html><head><meta charset="utf-8"><style>{css}</style></head><body>']
b.append(f'<div class="cover"><div class="top sans"><div class="kicker">СВЕТ И ТЕНЬ · Сезон {M['season']} · Серия {M['num']}</div><h1 style="font-family:DejaVu Serif">{M["ru"]}</h1><div class="sub">{M["season_ru"]}</div><div class="ko">제{M["season"]}부 «{M["season_ko"]}» · 제{M["num"]}화 «{M["ko"]}»</div><div class="rule"></div><div class="meta">'+e(meta).replace(' · ','<br>')+'<br>정치 첩보 스릴러 · 러시아어 대화문</div></div>')
b.append('<div class="legend sans">'+''.join(f'<div><span class="dot" style="background:{c}"></span>{e(k)} · {ko}</div>' for k,(ko,c) in cast.items())+'</div></div>')
b.append('<div class="page">')
n=0
for i,(h,loc,tm,ls) in enumerate(scenes):
    title=h.split(' ',2)[2]; num=i+1
    b.append(f'<div class="scene"><div class="banner sans"><div class="no">{num}</div><div><div class="h">{e(h.replace("장면 ","").split(" ",1)[1])}</div><div class="l">{e(loc)} · {e(tm)} · {n+1}–{n+len(ls)}턴</div></div></div>')
    for sp,t in ls:
        n+=1;c=cast[sp][1];lg=' long' if len(t.split())>=40 else ''
        b.append(f'<div class="row{lg}"><div class="n">{n}</div><div class="s" style="color:{c}">{sp}</div><div class="t">{e(t)}</div></div>')
    b.append('</div>')
b.append('</div><div class="app sans"><h2>부록 · 학습 노트</h2><h3>핵심 어휘 25</h3><div class="voc">'+''.join(f'<div><b>{e(a)}</b> {e(c)}</div>' for a,c in vocab)+'</div>')
b.append('<h3>관용·표현 3</h3><ol>'+''.join(f'<li><b>{e(a)}</b> — {e(c)}</li>' for a,c in idioms)+'</ol>')
b.append('<h3>문법 포인트</h3><ul>'+''.join(f'<li>{e(g)}</li>' for g in grammar)+'</ul>')
b.append('<h3>장면별 요약</h3><ol>'+''.join(f'<li>{e(s)}</li>' for s in summ)+'</ol></div></body></html>')
open(OUT+'.tmp.html','w',encoding='utf8').write(''.join(b))
