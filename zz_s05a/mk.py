import json,sys
def mk(num,ru,ko,info,cast,vocab,idioms,grammar,summ):
    colors={'АРТЁМ':'#1f4e79','МАЙЯ':'#6a3d9a','ЛАРИН':'#0b6e6e','ЗУБОВ':'#444444','ДИМОН':'#b35806','СЕРГЕЙ':'#8a5a2b','ЛЕНА':'#2f5233','СОНЯ':'#2a7fbb','СЕДЫХ':'#7a5c00'}
    c={}
    for k,v in cast.items():c[k]=[v,colors.get(k,'#666666')]
    d=dict(season=5,season_ru='Архив Андропова',season_ko='안드로포프의 문서고',num=num,ru=ru,ko=ko,level='C1',info=info,cast=c,vocab=vocab,idioms=idioms,grammar=grammar,summ=summ)
    assert len(vocab)==25 and len(idioms)==3 and len(grammar)==4 and len(summ)==6,(len(vocab),len(idioms),len(grammar),len(summ))
    json.dump(d,open(f'../s05/src/E{num:02d}.json','w',encoding='utf8'),ensure_ascii=False,indent=1)
