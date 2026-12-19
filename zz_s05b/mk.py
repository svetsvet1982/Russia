import json,sys
def mk(n,ru,ko,info,cast,vocab,idioms,grammar,summ,path):
    M={"season":5,"season_ru":"Архив Андропова","season_ko":"안드로포프 문서고","num":n,"ru":ru,"ko":ko,"level":"C1","info":info,"cast":cast,"vocab":vocab,"idioms":idioms,"grammar":grammar,"summ":summ}
    assert len(vocab)==25 and len(idioms)==3 and len(grammar)==4 and len(summ)==6,(len(vocab),len(idioms),len(grammar),len(summ))
    json.dump(M,open(path,'w',encoding='utf8'),ensure_ascii=False,indent=1)
C={"АРТЁМ":["아르툠","#1f4e79"],"МАЙЯ":["마이야","#6a3d9a"],"ДИМОН":["디몬","#b35806"],"ЛАРИН":["라린","#0b6e6e"],"ЗУБОВ":["주브프 대령","#444444"],"РЫБИН":["리빈 대위","#888888"],"БРАНД":["브란드(필적 감정가)","#8c564b"]}
