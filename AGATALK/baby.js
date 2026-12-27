/* 아가톡 전용: 우리 아기 비서·기록 칩·정보 칸 (app.js 위에 덮어씀) */
adviceList=function(){const D=diary(),now=Date.now(),h=new Date().getHours(),out=[],m=months();
 const since=k=>{const t=lastOf(k);return t?(now-t)/3600000:null},cnt=(k,hrs)=>D.filter(x=>x.k===k&&now-x.t<hrs*36e5).length;
 const gap=m==null?3:m<1?2.5:m<3?3:m<6?3.5:4,sm=since('meal');
 if(sm==null)out.push('🍼 수유 시간을 기록하면 배고픈 울음을 더 잘 맞혀요.');else if(sm>gap)out.push(`🍼 마지막 수유가 ${Math.round(sm*10)/10}시간 전이에요. 배고픈 신호를 살펴봐 주세요.`);
 const sd=since('diaper');if(sd==null||sd>3)out.push('🩲 기저귀 기록이 '+(sd==null?'없어요':Math.round(sd)+'시간 전이에요')+'. 확인해 볼까요?');
 const ss=since('sleep');if(ss!=null&&ss>(m!=null&&m<3?1.5:3))out.push('😴 깨어 있은 지 꽤 됐어요. 졸린 신호(눈 비비기·하품)를 살펴봐 주세요.');
 const tp=D.find(x=>x.k==='temp'&&now-x.t<24*36e5),tv=tp?parseFloat((String(tp.n).match(/\d+(\.\d+)?/g)||[]).pop()):NaN;if(tv>=38)out.push('🌡️ 최근 체온이 '+tv+'℃예요. 소아청소년과에 꼭 물어봐 주세요.');
 if(!cnt('play',24)&&h>=10&&h<19)out.push('🧸 오늘 놀이 기록이 없어요. 눈 맞추고 노래 불러 주기만 해도 좋아요.');
 if(m!=null&&m>=6&&!cnt('snack',24)&&h>=12)out.push('🥣 이유식 시기예요. 오늘 이유식을 기록해 보세요.');
 const lg=LS.get('log',[]).filter(x=>(x.pid||x.pet)===PID()&&now-x.when<2*864e5),mc={};for(const x of lg)mc[x.st]=(mc[x.st]||0)+1;
 if((mc.uncomf||0)>=2)out.push('😣 요즘 불편해하는 울음이 자주 나왔어요. 트림·옷·온도를 확인하고, 계속되면 소아청소년과에 물어보세요.');
 if((mc.hold||0)>=2)out.push('🤗 안아 달라는 마음이 자주 나왔어요. 안고 눈 맞추는 시간을 늘려 주세요.');
 const R=Object.values(rates()).filter(r=>r.n&&r.s/r.n>=4);if(R.length)out.push('⭐ 잘 통한 방법: '+R.sort((a,b)=>b.s/b.n-a.s/a.n)[0].t);
 return out.slice(0,4)};
const BADV={'🍼':'c21','🩲':'c31','😴':'c14','🌡️':'c33','🧸':'c10','🥣':'c22','😣':'c13','🤗':'c12'};
advLi=function(x){const em=Object.keys(BADV).find(k=>x.startsWith(k));if(!em)return `<li>${esc(x)}</li>`;return `<li class="ai"><img src="img/rec/${BADV[em]}.webp" alt=""><span>${esc(x.slice(em.length).trim())}</span></li>`};
renderChips=function(k){const C={meal:['모유','60ml','90ml','120ml','160ml'],snack:['조금','보통','많이'],diaper:['소변','대변','둘 다'],sleep:['30분','1시간','2시간'],play:['10분','20분','30분'],walk:['20분','30분','1시간'],temp:['36.5','37.0','37.5','38.0']}[k]||[];
 const box=$('dchips');box.textContent='';for(const c of C){const b=document.createElement('button');b.type='button';b.textContent=c;b.onclick=()=>{dChip=dChip===c?'':c;[...box.children].forEach(x=>x.classList.toggle('on',x.textContent===dChip));if(k==='temp')$('dnoteIn').value=dChip};box.append(b)}box.hidden=!C.length};
mins=function(n){const h=/(\d+)\s*시간/.exec(n||''),m=/(\d+)\s*분/.exec(n||'');return (h?+h[1]*60:0)+(m?+m[1]:0)};
(()=>{const _o=openProf;openProf=function(){_o();$('fFood').placeholder='예: 분유, 쌀미음';$('fToy').placeholder='예: 딸랑이, 자장가';if(months()==null)$('fUnit').value='m'}})();
/* 월령별 팁 (예방접종은 질병관리청 표준일정 기준 · 정확한 날짜는 예방접종도우미·소아과 확인) */
const BMON=[
 [0,1,['💉 B형간염 1차(출생 직후)·BCG(4주 이내)','🍼 2~3시간마다 조금씩 자주','🛁 배꼽 떨어질 때까지 통목욕은 짧게']],
 [1,2,['💉 B형간염 2차(1개월)','😴 밤낮 구분: 낮엔 밝게, 밤엔 어둡게','👀 눈 맞추고 말 걸어 주기']],
 [2,3,['💉 2개월 접종: DTaP·폴리오·Hib·폐렴구균·로타 1차','🙂 방긋 웃기 시작해요','🧸 깨어 있을 때 짧게 터미타임']],
 [3,4,['😊 옹알이에 대답해 주기','✋ 손 빨기는 자연스러운 행동이에요','📅 다음 달 4개월 접종 예약']],
 [4,6,['💉 4개월 접종: DTaP·폴리오·Hib·폐렴구균·로타 2차','🦷 침이 늘고 잇몸이 가려울 수 있어요 → 치발기 준비','🔄 뒤집기 시작! 침대 가장자리 조심']],
 [6,7,['💉 6개월 접종: B형간염 3차·DTaP 3차 등','🥣 이유식 시작 시기(소아과 상담)','🦷 첫 이가 나는 시기 → 치발기·잇몸 마사지','🤧 독감 접종 대상(6개월~)']],
 [7,10,['🦷 이앓이로 밤에 자주 깰 수 있어요 → 차가운 치발기','🧸 혼자 앉기·기기 연습','🧹 바닥 작은 물건 치우기']],
 [10,12,['🚶 잡고 서기 시작! 모서리 보호대','👋 짝짜꿍·까꿍 놀이','📅 돌 접종(MMR·수두·A형간염) 미리 확인']],
 [12,16,['💉 12~15개월: MMR·수두·Hib·폐렴구균 추가, A형간염·일본뇌염 시작','🚶 걸음마 시기, 계단 안전문','🪥 첫 이 닦기 시작']],
 [16,24,['💉 15~18개월: DTaP 4차','📖 그림책 함께 읽기','🩺 영유아 건강검진 시기 확인']],
 [24,37,['💉 일본뇌염 추가 접종 확인','🗣️ 말이 늘어요, 많이 대답해 주기','🦷 구강검진 시기 확인']]];
const BSEX={boy:['🩲 기저귀 갈 때 잠깐 덮어 두면 쉬 튀는 걸 막아요'],girl:['🩲 기저귀는 앞에서 뒤로 닦아 주세요']};
const monTips=()=>{const m=months();if(m==null)return [];const R=BMON.find(([a,b])=>m>=a&&m<b);return R?R[2]:[]};
todayList=function(){const out=[...monTips()],mo=new Date().getMonth()+1,h=new Date().getHours();
 const se=mo>=3&&mo<=5?'spring':mo>=6&&mo<=8?'summer':mo>=9&&mo<=11?'autumn':'winter';out.push(...(SEASON[se].all||[]).map(t=>({spring:'🌸',summer:'☀️',autumn:'🍂',winter:'❄️'})[se]+' '+t));
 const tb=h>=5&&h<10?'morning':h>=10&&h<17?'day':h>=17&&h<22?'evening':'night';out.push(({morning:'🌅',day:'🌤️',evening:'🌇',night:'🌙'})[tb]+' '+TIMEOF[tb][pet]);
 out.push(...(BSEX[pet]||[]));if(months()==null)out.unshift('✏️ 개월 수를 적으면 맞춤 팁!');return out};
(()=>{const _t=showTips;showTips=function(st){_t(st);const m=months();if(m==null)return;if(typeof picTip==='function'&&last&&last.st===st&&picTip(last.pic))return;const add=[];
 if(m>=4&&m<12&&['uncomf','bored','hold','sleepy'].includes(st))add.push('🦷 이가 나는 시기라 잇몸이 가려워 울 수 있어요. 치발기를 추천해요.');
 const v=monTips().find(t=>t.startsWith('💉'));if(v&&['uncomf','hold'].includes(st))add.push(v+' — 접종 뒤 1~2일은 보챌 수 있어요.');
 const ul=$('tips');for(const t of add.slice(0,1)){const li=document.createElement('li');li.innerHTML='<span>'+esc(t)+'</span>';ul.prepend(li)}}})();

addEventListener('DOMContentLoaded',()=>{const o=$('dnoteOk').onclick;$('dnoteOk').onclick=()=>{if(dPend==='temp')dChip='';o()}}); /* 체온은 입력칸 값 하나만 저장 */
