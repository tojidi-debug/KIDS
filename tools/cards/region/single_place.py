# 한 곳만 소개한 글(성수 감자탕, 안국 카페 수달)을 다른 지역과 같은 카드, 같은 영상으로
import sys,os; sys.path.insert(0,'/home/claude/tojidi-debug/kids/tools/cards/region')
import region_all as R,place_video as V,music2,mk10,re
import numpy as np
from PIL import Image
T='/tmp/claude-tool-results/16a7aaff-04e5-580a-a54b-82b8574f2027/mcp-claude-in-chrome-blob-17988'
os.makedirs('/home/claude/zip/one',exist_ok=True); os.chdir('/home/claude/zip'); _F=mk10.F; PK=(232,138,120,240); GR=(126,160,120,235)
def art(src,out,bg,warm,s=.9,dx=0,top=150):
    a=Image.open(T+src+'.png').convert('RGB').crop((4,0,1442,716)); a=a.resize((int(1438*s),int(716*s)),Image.LANCZOS); x=(a.width-1080)//2+dx; a=np.asarray(a.crop((x,0,x+1080,a.height))).astype(np.float32)
    if warm: a=np.clip(a/np.array([253,242,222])*np.array([254,248,242]),0,255)
    h=len(a); im=np.ones((1350,1080,3),np.float32)*np.array(bg); k=np.clip(np.arange(h)/top,0,1); k=(k*k*(3-2*k))[:,None,None]; im[1350-h:]=im[1350-h:]*(1-k)+a*k
    Image.fromarray(im.astype(np.uint8)).save(out,quality=95); return out
def make(pre,place,kind,region,name,addr,warm,bg,arts,cards,items,tips,tags,title,mood):
    im=[]; src=[art(a,f'one/{pre}_{i}a.jpg',bg,warm,s,dx,tp) for i,(a,s,dx,tp) in enumerate(arts)]; cr='메뉴와 가격은 2027년 1월 기준'
    mk10.cover(src[1],f'one/{pre}_0.jpg',region,R.KN[kind][0],'','AI',PK if kind=='f' else GR,items,place=place); im.append(R.page(f'one/{pre}_0.jpg','mg',True))
    for i,(tg,rows,bub,lab,a,b,tip) in enumerate(cards):
        mk10.F=(lambda z:_F(56 if z==74 else z)) if len(name)>=8 else _F
        mk10.card(src[i],f'one/{pre}_{i+1}.jpg',tg,name,addr,'알아두기',rows,bub,lab,a,b,None,'AI',cr,tip=tip); mk10.F=_F
        im.append(R.page(f'one/{pre}_{i+1}.jpg','mg',best=i==0))
    V.T['x']=(title,''); im.append(R.lastpage(place,'x',tips,()))
    nm=f'{place} {name}'; o=f'out/{place}'; os.makedirs(o,exist_ok=True); cl=lambda s:re.sub(r'[^0-9A-Za-z가-힣]','',s); tg=[]
    for s in tags:
        if cl(s) not in tg: tg.append(cl(s))
    b=f'[제목]\n{nm} #{tags[0]}\n\n[설명]\n{nm}\n{addr}\n\n'+''.join(f'{i}. {x[0]}\n{x[2]}\n{" / ".join(x[3])}\n\n' for i,x in enumerate(tips,1))+'영업시간과 가격은 2027년 1월 기준이에요. 가기 전에 한 번 더 확인하세요.\n이 영상의 그림은 AI로 만들었습니다.\n\n'+' '.join('#'+s for s in tg)+'\n'
    open(f'{o}/{nm} 유튜브 글.txt','w').write(b); im[0].save(f'{o}/{nm} 표지.jpg',quality=93)
    S=Image.new('RGB',(len(im)*400,711),'gray')
    for i,x in enumerate(im): S.paste(x.resize((394,700),Image.LANCZOS),(i*400,5))
    S.save(f'/tmp/cs/one_{pre}.jpg',quality=92)
    if len(sys.argv)>1: music2.PAD=music2.PAD+(mood,); R.INT=3.0; R.render([np.asarray(x) for x in im],f'{o}/{nm}.mp4',mood,f'/tmp/o{pre}.wav')
C='2027년 1월 기준'
make('ss','서울 성수','f','성수역 4번 출구','소문난성수감자탕','성동구 연무장길 45',False,(240,247,253),[('92884587-gnsg8v-56e1d9c6',.9,-40,120),('92884610-10w4j6-b29e611f',.94,60,190),('92884612-x7yhka-41e56959',.94,0,150)],
[(['24시간','감자탕','성수역'],['매일 24시간, 쉬는 날 없어요','성수역 4번 출구에서 걸어서 4분','전용 주차장 (관리비 2,000원)'],'새벽에도 열려요!','붉은 벽돌 골목',(770,520),(690,1030),'감자국식사, 감자탕'),
(['감자국','뼈해장국','든든한 한 끼'],['감자국식사 12,000원','우거지 13,000원, 곱빼기 13,000원','감자탕 소 32,000원, 중 37,000원','감자탕 대 49,000원'],'보글보글 감자탕!','큼직한 등뼈',(760,520),(640,960),'감자국식사, 감자탕'),
(['볶음밥','사리 추가','마무리'],['감자탕 볶음밥 4,000원','수제비 사리 4,000원','라면 사리 3,000원','공기밥 2,000원'],'마지막엔 볶음밥!','남은 국물에 볶아요',(720,520),(640,930),'볶음밥, 수제비, 라면 사리')],
['소문난성수감자탕','24시간 연중무휴','걸어서 4분'],
[('웨이팅',[],'번호표 없이 대기석 순서대로',['일행이 모두 도착해야 들어가요'],'','',''),('혼밥',[],'1인 카운터 자리가 있어요',['혼자면 줄 서지 않고 바로 앉기도 해요'],'','',''),('별관',[],'연무장7길 4',['매일 11:00~22:00 (본관은 24시간)'],'','',''),('주차',[],'전용 주차장',['식사 시간만, 차량 관리비 2,000원'],'','',''),('포장',[],'포장할 수 있어요',['1인분 15,000원 / 대 49,000원'],'','','')],
['성수맛집','성수감자탕','소문난성수감자탕','성수동맛집','성수역맛집','서울맛집','성수','감자탕','감자국','뼈해장국','24시간맛집','연중무휴','볶음밥','수제비','라면사리','혼밥','연무장길','서울숲맛집'],'감자탕 한눈에','따뜻한식탁')
make('sdl','서울 안국','c','안국역 1번 출구','카페 수달','종로구 율곡로 49-14',True,(254,247,242),[('92924594-e6u620-51af61c6',.9,-20,120),('92924620-st5nj8-810bdda4',.86,35,200),('92924621-5rgm76-81fa0040',.9,60,110)],
[(['한옥 카페','안국역','골목 안'],['매일 10:00~22:00','안국역 1번 출구에서 걸어서 1분','주차장 없어요 (근처 공영주차장)'],'골목 안 한옥 카페!','따뜻한 등불',(790,520),(690,1040),'수달슈페너, 브라운수달크로플'),
(['수달슈페너','크로플','대표 메뉴'],['수달슈페너 6,000원','민트수달슈페너 6,500원','브라운수달크로플 10,000원','수달 드립백 5개 9,000원'],'귀여운 수달 크림!','브라운치즈 듬뿍',(740,520),(560,1010),'수달슈페너, 브라운수달크로플'),
(['커피','방 자리','한옥 창가'],['아메리카노 4,800원','카페라떼 5,300원','플랫화이트 6,300원','리치솔티 6,000원'],'창가에서 한 잔!','햇살 드는 창가',(760,520),(860,900),'아메리카노, 카페라떼, 플랫화이트')],
['카페 수달','수달슈페너','안국역 1번 출구'],
[('위치',[],'안국역 1번 출구에서 약 95m',['골목 안 한옥이에요'],'','',''),('주문',[],'키오스크로 주문',['진동벨로 알려 줘요 / 물과 시럽은 셀프'],'','',''),('공간',[],'한옥 그대로의 공간',['신발 벗고 앉는 방 자리도 있어요'],'','',''),('주차',[],'전용 주차장 없어요',['근처 공영주차장을 이용해요'],'','',''),('포장',[],'포장할 수 있어요',['수달 드립백 2,000원 (5개 9,000원)'],'','','')],
['안국카페','카페수달','안국역카페','한옥카페','서울카페','안국','북촌카페','삼청동카페','인사동카페','수달슈페너','민트수달슈페너','브라운수달크로플','크로플','드립백','아메리카노','카페라떼','플랫화이트','종로카페'],'카페 수달 한눈에','카페오후')
