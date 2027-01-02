import json,data_pcgw as D
c=json.load(open('caps.json'));p=json.load(open('prompts.json'))
RG={'pc':('경기 포천','#포천 {} #산정호수 #경기여행 #주말나들이'),'gw':('인천 강화','#강화도 {} #강화여행 #인천여행 #주말나들이')}
T={'f':('추천 맛집',{'pc':'#포천맛집','gw':'#강화도맛집'}),'c':('추천 카페',{'pc':'#포천카페','gw':'#강화도카페'}),'g':('가볼 만한 곳',{'pc':'#포천가볼만한곳','gw':'#강화도가볼만한곳'})}
for k,(r,t,L) in D.Q.items():
    a,b=k.split('_');pl,h=RG[a];nm,tg=T[b[0]]
    assert len(L)==5
    c[k]=f'{pl}, {nm} 5곳 ({b[1]})\n\n'+'\n'.join(f'{"①②③④⑤"[i]} {x[0]} | {x[2]} | {x[1][0]}, {x[1][1]}' for i,x in enumerate(L))+'\n\n영업시간과 쉬는 날은 가기 전에 한 번 더 확인하세요.\n\n그림은 AI로 만들었습니다 (Gemini)\n\n'+h.format(tg[a])
    for i,x in enumerate(L,1):p[f'{k}_{i}']=x[7]
    p[k+'_0']=D.CV[k]
json.dump(c,open('caps.json','w'),ensure_ascii=False,indent=1);json.dump(p,open('prompts.json','w'),ensure_ascii=False,indent=1)
print(len(p));print(c['pc_g2'])
