/* 오늘의 팁: 시간·계절·나이·성향·최근 기록·평소 습관을 보고 지금 가장 알맞은 팁부터 (짧게) */
const _hr=t=>new Date(t).getHours();
function habitHour(k,days=14){const D=diary().filter(x=>x.k===k&&Date.now()-x.t<days*864e5);if(D.length<3)return null;const c={};for(const x of D){const h=_hr(x.t);c[h]=(c[h]||0)+1}
 const [h,n]=Object.entries(c).sort((a,b)=>b[1]-a[1])[0];return n>=2?+h:null}
const doneToday=k=>diary().some(x=>x.k===k&&isToday(x.t));
function habitTips(add,h,n){ /* 자주 하는 기록(산책·목욕·놀이·수유·낮잠 등)을 평소 하던 시간 즈음에 추천 */
 for(const [k,ic,nm] of DKIND()){if(['memo','med','vet','temp'].includes(k))continue;const hh=habitHour(k);if(hh==null)continue;
  const cnt=diary().filter(x=>x.k===k&&Date.now()-x.t<14*864e5).length,fav=cnt>=6&&['walk','play','out','bath','snack','brush'].includes(k);
  if(!doneToday(k)&&h>=hh-1&&h<=hh)add(fav?8:6.5,ic+' '+(fav?nm+' 좋아하는 '+n+', ':'')+'평소 '+nm+' 시간이에요!')}}
/* 나이·종류별 음악·운동·장난감 추천 (낮엔 놀이·운동, 저녁·밤엔 음악) */
const RECO={
 cat:{music:['🎵 혼자 있을 땐 느리고 잔잔한 음악','🎵 고양이용 음악(가르랑 소리 섞인 곡)'],move:[[0,12,'🏃 낚싯대 사냥놀이 10분씩 여러 번'],[12,132,'🏃 낚싯대 놀이 하루 2번 10~15분'],[132,999,'🏃 바닥에서 하는 느린 놀이']],toy:[[0,12,'🧸 깃털·작은 공 장난감'],[12,132,'🧸 노즈워크·숨숨집·캣타워'],[132,999,'🧸 부드러운 쿠션·낮은 스크래처']]},
 dog:{music:['🎵 혼자 있을 땐 잔잔한 클래식 틀어 두기','🎵 천둥·폭죽 날엔 백색소음'],move:[[0,12,'🏃 짧은 산책 여러 번(무리 금지)'],[12,96,'🏃 하루 30분~1시간 산책·공놀이'],[96,999,'🏃 천천히 짧게 자주 걷기']],toy:[[0,12,'🧸 이갈이용 개껌·말랑 장난감'],[12,96,'🧸 터그·노즈워크 장난감'],[96,999,'🧸 부드러운 인형·쉬운 노즈워크']]},
 bird:{music:['🎵 새소리·잔잔한 음악 들려주기','🎵 말 걸기·휘파람 따라 하기'],move:[[0,999,'🏃 새장 밖에서 날개 운동(창문 닫기!)']],toy:[[0,999,'🧸 그네·종·부수는 장난감']]},
 baby:{music:[[0,3,'🎵 자장가·잔잔한 피아노 클래식'],[3,12,'🎵 동요 들려주며 손뼉 놀이'],[12,99,'🎵 율동 동요 함께 춤추기']],move:[[0,3,'🏃 깨어 있을 때 터미타임 조금씩'],[3,6,'🏃 자전거 다리 운동(배앓이에도 좋아요)'],[6,12,'🏃 앉기·기기 연습 놀이'],[12,99,'🏃 걸음마·공 굴리기 놀이']],toy:[[0,3,'🧸 흑백 초점책·모빌'],[3,6,'🧸 딸랑이·거울·촉감책'],[6,12,'🧸 치발기·쌓기컵·까꿍 놀이'],[12,99,'🧸 블록·그림책·밀기 장난감']]}};
function recoTips(add,h,m,kind){const R=RECO[kind];if(!R)return;const pick=v=>Array.isArray(v[0])?(v.find(([a,b])=>m!=null&&m>=a&&m<b)||v[Math.min(1,v.length-1)])[2]:v[Math.floor(Date.now()/36e5)%v.length];
 if(h>=19||h<7)add(3.5,pick(R.music));else add(2.6,pick(R.music));
 if(h>=9&&h<19){add(3.4,pick(R.move));add(3.2,pick(R.toy))}else{add(2,pick(R.toy))}}
function todayScored(){const T=[],now=Date.now(),d=new Date(),h=d.getHours(),mo=d.getMonth()+1,m=months(),n=nick(),add=(w,t)=>T.push({w,t});
 const se=mo>=3&&mo<=5?'spring':mo>=6&&mo<=8?'summer':mo>=9&&mo<=11?'autumn':'winter',SE={spring:'🌸',summer:'☀️',autumn:'🍂',winter:'❄️'}[se];
 const tb=h>=5&&h<10?'morning':h>=10&&h<17?'day':h>=17&&h<22?'evening':'night',TE={morning:'🌅',day:'🌤️',evening:'🌇',night:'🌙'}[tb];
 if(typeof BMON!=='undefined'){ /* 아가톡 */
  for(const t of monTips())add(t.startsWith('💉')?5:3,t);
  const lm=lastOf('meal'),gap=m==null?3:m<1?2.5:m<3?3:m<6?3.5:4;if(lm&&(now-lm)/36e5>gap)add(7,'🍼 수유한 지 '+Math.round((now-lm)/36e5*10)/10+'시간, 배고플 때예요');
  habitTips(add,h,n);
  const ld=lastOf('diaper');if(!ld||(now-ld)/36e5>3)add(5,'🩲 기저귀 확인할 때예요');
  if(h>=20||h<6)add(4,'🌙 밤엔 어둡고 조용히, 짧게 달래기');
  add(3,TE+' '+TIMEOF[tb][pet]);for(const t of SEASON[se].all||[])add(1.5,SE+' '+t);for(const t of BSEX[pet]||[])add(.5,t);
  recoTips(add,h,m,'baby');
  if(m==null)add(8,'✏️ 개월 수를 적으면 맞춤 팁!');
 }else{ /* 집사용 */
  const L=m!=null?LIFE[pet].find(([a,b])=>m>=a&&m<b):null;if(L)for(const t of L[2])add(2,'🎂 '+t);
  const act={dog:['walk','🚶 산책'],cat:['play','🧶 놀이'],bird:['out','🕊️ 새장 밖 놀이']}[pet];
  habitTips(add,h,n);const hh=habitHour(act[0]);
  if(hh==null&&!doneToday(act[0])&&(pet==='dog'?h>=16&&h<20:h>=18&&h<22))add(5,act[1]+' 아직이에요, 지금 어때요?');
  const lw=lastOf('walk');if(pet==='dog'&&se==='winter'&&lw&&now-lw<2*36e5)add(6,'❄️ 산책 후 발 말리기');
  if(pet==='dog'&&se==='summer'&&h>=11&&h<16)add(5,'☀️ 한낮 산책은 피하기(뜨거운 바닥)');
  const lm=lastOf('meal');if(lm&&(now-lm)/36e5>8)add(7,'🍚 밥 시간 확인!');
  const lg=LS.get('log',[]).filter(x=>(x.pid||x.pet)===PID()&&now-x.when<3*864e5),mc={};for(const x of lg)mc[x.st]=(mc[x.st]||0)+1;const top=Object.entries(mc).sort((a,b)=>b[1]-a[1])[0];
  if(top&&top[1]>=2)add(4.5,{lonely:'🥺 요즘 외로움이 잦아요, 곁에 있어 주기',annoyed:'😾 요즘 예민해요, 조용한 쉼터 만들기',play:'🧶 요즘 놀고 싶어 해요, 짧게 자주 놀기',hungry:'🍚 요즘 배고픔이 잦아요, 밥 시간 일정하게',sleepy:'😴 요즘 졸려 해요, 푹 자게 두기',happy:'💛 요즘 기분 최고! 칭찬 많이'}[top[0]]||'');
  const p=prof();if(p.toy&&h>=17&&h<22&&!doneToday('play'))add(3.5,'🧸 '+p.toy+ro(p.toy)+' 놀아 주기');
  if(m!=null&&((pet==='cat'&&m>=132)||(pet==='dog'&&m>=96)))add(3,'🩺 나이 든 친구, 6개월~1년 검진');
  add(3,TE+' '+TIMEOF[tb][pet]);for(const t of [...(SEASON[se].all||[]),...(SEASON[se][pet]||[])])if(!/발 말리기|산책은 아침/.test(t))add(1.5,SE+' '+t);
  recoTips(add,h,m,pet);
  if(m==null)add(8,'✏️ 나이를 적으면 맞춤 팁!');
 }
 return T.filter(x=>x.t).sort((a,b)=>b.w-a.w).map(x=>x.t).filter((t,i,a)=>a.indexOf(t)===i)}
todayList=todayScored;
renderToday=function(){const L=todayScored();todayI=0;$('todayTxt').textContent=L[0]||'';$('today').onclick=()=>{todayI=(todayI+1)%L.length;$('todayTxt').textContent=L[todayI]}};
(()=>{const _a=addDiary;addDiary=function(k,n){_a(k,n);renderToday()}})();
