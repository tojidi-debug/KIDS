/* 아가톡 — 여러 마리 · 접종·병원 알림 · 이번주 브리핑 (모두 이 기기 안에만 저장) */
const pad2=n=>String(n).padStart(2,'0');
/* ---------- 여러 마리 ---------- */
const petIds=()=>{const ids=LS.get('ids_'+pet,null);return Array.isArray(ids)&&ids.length?ids:[pet]};
const petName=id=>LS.get('prof_'+id,{}).name||'';
function renderPets(){const row=$('petRow');row.textContent='';const ids=petIds(),cur=PID();
 ids.forEach((id,i)=>{const b=document.createElement('button');b.type='button';b.className='pchip'+(id===cur?' on':'');b.textContent=petName(id)||('아이'+(i+1));
  b.onclick=()=>{if(id===cur)return;LS.set('cur_'+pet,id);enter(pet)};row.append(b)});
 const add=document.createElement('button');add.type='button';add.className='pchip add';add.textContent='＋ 아이 추가';add.title='아이 추가';
 add.onclick=()=>{const ids=petIds();let n=ids.length+1,id;do{id=pet+'_'+n++}while(ids.includes(id));LS.set('ids_'+pet,[...ids,id]);LS.set('cur_'+pet,id);enter(pet);setTimeout(openProf,250)};row.append(add)}
function delPet(){const ids=petIds(),cur=PID();if(ids.length<2)return alert('한 아이만 있을 때는 지울 수 없어요.');
 if(!confirm((petName(cur)||'이 아이')+'의 정보·기록·일정을 이 기기에서 지울까요?'))return;
 for(const k of ['prof','profskip','meal','diary','learn','rate','care'])localStorage.removeItem('agatalk_'+k+'_'+cur);
 LS.set('log',LS.get('log',[]).filter(x=>(x.pid||x.pet)!==cur));const rest=ids.filter(x=>x!==cur);LS.set('ids_'+pet,rest);LS.set('cur_'+pet,rest[0]);$('profSheet').hidden=true;enter(pet)}

/* ---------- 접종·병원 일정 ---------- */
const CK=[['vac','💉','예방접종'],['check','📋','영유아검진'],['vet','🏥','병원'],['med','💊','약'],['etc','📌','기타']];
const care=()=>LS.get('care_'+PID(),[]).sort((a,b)=>(a.d+a.h).localeCompare(b.d+b.h));
const setCare=v=>LS.set('care_'+PID(),v);
const dday=d=>{const t=new Date(d+'T00:00:00'),n=new Date();n.setHours(0,0,0,0);return Math.round((t-n)/864e5)};
const ddTxt=n=>n===0?'오늘':n===1?'내일':n>0?'D-'+n:(-n)+'일 지남';
function renderCare(){const ul=$('careList');ul.textContent='';const L=care().filter(x=>!x.done||dday(x.d)>=-1);
 $('careEmpty').hidden=L.length>0;
 for(const x of L.slice(0,8)){const K=CK.find(k=>k[0]===x.k)||CK[4],n=dday(x.d),li=document.createElement('li');li.className=(n<=1&&!x.done?'soon':'')+(x.done?' done':'');
  li.innerHTML=`<b>${K[1]}</b><span class="ct">${esc(x.t||K[2])}<small>${esc(x.d.slice(5).replace('-','.'))}${x.h?' '+esc(x.h):''} · ${ddTxt(n)}</small></span>`;
  const ok=document.createElement('button');ok.type='button';ok.textContent=x.done?'↩':'✓';ok.title=x.done?'다시 할 일로':'다녀왔어요';ok.onclick=()=>{const v=LS.get('care_'+PID(),[]);const y=v.find(z=>z.id===x.id);y.done=!y.done;setCare(v);
   if(y.done&&['vac','vet','check'].includes(x.k))addDiary(x.k==='vac'?'vet':'vet',(K[2]+' '+(x.t||'')).trim());renderCare();renderBrief()};
  const cal=document.createElement('button');cal.type='button';cal.textContent='📅';cal.title='휴대폰 달력에 넣기(알림 포함)';cal.onclick=()=>ics(x);
  const del=document.createElement('button');del.type='button';del.textContent='×';del.title='지우기';del.onclick=()=>{setCare(LS.get('care_'+PID(),[]).filter(z=>z.id!==x.id));renderCare();renderBrief()};
  li.append(ok,cal,del);ul.append(li)}
 const nb=$('notiBtn');nb.hidden=!('Notification' in window)||Notification.permission!=='default';hello2()}
function addCare(){const d=$('cDate').value;if(!d)return $('cDate').focus();const v=LS.get('care_'+PID(),[]);
 v.push({id:Date.now(),k:$('cKind').value,d,h:$('cTime').value||'',t:$('cMemo').value.trim(),done:false});setCare(v);$('cMemo').value='';$('careForm').hidden=true;renderCare();renderBrief();
 if('Notification' in window&&Notification.permission==='default')Notification.requestPermission().then(renderCare)}
function ics(x){const K=CK.find(k=>k[0]===x.k)||CK[4],dt=x.d.replace(/-/g,''),hm=(x.h||'09:00').replace(':','')+'00',nm=petName(PID())||PETS[pet].name;
 const ie=v=>String(v).replace(/[\\,;]/g,'\\$&').replace(/\n/g,'\\n');const txt=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//agatalk//KO','BEGIN:VEVENT','UID:agatalk-'+x.id,'DTSTAMP:'+new Date().toISOString().replace(/[-:]/g,'').slice(0,15)+'Z','DTSTART:'+dt+'T'+hm,'DURATION:PT1H',
  'SUMMARY:'+ie(nm+' '+K[2]+(x.t?' - '+x.t:'')),'BEGIN:VALARM','TRIGGER:-P1D','ACTION:DISPLAY','DESCRIPTION:'+ie('내일 '+nm+' '+K[2]),'END:VALARM','BEGIN:VALARM','TRIGGER:-PT1H','ACTION:DISPLAY','DESCRIPTION:1시간 뒤 '+K[2],'END:VALARM','END:VEVENT','END:VCALENDAR'].join('\r\n');
 saveFile('아가톡_'+K[2]+'_'+x.d+'.ics',txt,'text/calendar')}
/* 앱을 열면: 오늘·내일 일정을 인사말 아래에 띄우고, 허용했으면 알림도 (모든 아이 대상) */
function dueAll(){const out=[];for(const p of ['boy','girl']){const ids=LS.get('ids_'+p,null)||[p];for(const id of ids)for(const x of LS.get('care_'+id,[]))if(!x.done){const n=dday(x.d);if(n>=0&&n<=1)out.push({...x,n,who:LS.get('prof_'+id,{}).name||PETS[p].name})}}return out}
function hello2(){const el=$('careDue');const L=dueAll();el.hidden=!L.length;el.textContent=L.slice(0,2).map(x=>{const K=CK.find(k=>k[0]===x.k)||CK[4];return K[1]+' '+(x.n?'내일':'오늘')+' '+x.who+' '+K[2]+(x.h?' '+x.h:'')}).join(' · ')}
const showNoti=(t,o)=>(navigator.serviceWorker?navigator.serviceWorker.getRegistration().then(r=>r?r.showNotification(t,o):Promise.reject()):Promise.reject()).catch(()=>{try{new Notification(t,o)}catch(e){}});
function notifyDue(){try{for(let i=localStorage.length-1;i>=0;i--){const k=localStorage.key(i);if(/_notied_/.test(k)&&!k.endsWith(new Date().toDateString()))localStorage.removeItem(k)}}catch(e){}if(!('Notification' in window)||Notification.permission!=='granted')return;const key='notied_'+new Date().toDateString(),seen=LS.get(key,[]);
 for(const x of dueAll()){if(seen.includes(x.id))continue;const K=CK.find(k=>k[0]===x.k)||CK[4];try{showNoti('아가톡 '+K[1]+' '+(x.n?'내일':'오늘')+' '+K[2],{body:x.who+(x.t?' · '+x.t:'')+(x.h?' · '+x.h:''),icon:'icon192.png'})}catch(e){}seen.push(x.id)}LS.set(key,seen)}

/* ---------- 이번주 브리핑 ---------- */
const MOODE={hungry:'🍼',sleepy:'😴',diaper:'🩲',uncomf:'😣',hold:'🤗',happy:'😊',bored:'🧸'};
const ADV7={hungry:'수유 간격을 기록해 보면 배고픈 때를 미리 알 수 있어요.',sleepy:'잠드는 순서(목욕→수유→잠)를 매일 같게 해주세요.',diaper:'기저귀를 조금 더 자주 확인해 주세요.',uncomf:'옷·실내 온도와 트림을 챙겨 주세요. 열이 나면 소아청소년과에!',hold:'안아 주고 눈을 맞추는 시간을 늘려 주세요.',happy:'지금처럼 잘 해주고 있어요!',bored:'짧은 놀이를 자주 바꿔 가며 해주세요.'};
function renderBrief(){const now=Date.now(),W=7*864e5,nm=nick();
 const lg=LS.get('log',[]).filter(x=>(x.pid||x.pet)===PID()&&x.st!=='unknown'),th=lg.filter(x=>now-x.when<W),pr=lg.filter(x=>now-x.when>=W&&now-x.when<2*W);
 const cnt=a=>{const c={};for(const x of a)c[x.st]=(c[x.st]||0)+1;return c},c1=cnt(th),c0=cnt(pr),top=Object.entries(c1).sort((a,b)=>b[1]-a[1]);
 const D=diary().filter(x=>now-x.t<W),dc={};let pm=0;for(const x of D){dc[x.k]=(dc[x.k]||0)+1;if(['walk','play','out'].includes(x.k))pm+=mins(x.n)}
 const days=Math.max(1,Math.min(7,Math.ceil((now-Math.min(now,...D.map(x=>x.t),...th.map(x=>x.when)))/864e5)));
 const s=new Date(now-6*864e5),e=new Date();$('briefTitle').textContent=`📋 ${nm} 이번주 브리핑 (${s.getMonth()+1}.${s.getDate()}~${e.getMonth()+1}.${e.getDate()})`;
 const L=[];
 if(top.length){const [st,n]=top[0];const pct=Math.round(n/th.length*100),prev=c0[st]||0;L.push(`${MOODE[st]||'🐾'} 마음: ${th.length}번 들었고 「${NAME[st]}」 마음이 가장 많았어요(${pct}%)${pr.length?(n>prev?' · 지난주보다 늘었어요':n<prev?' · 지난주보다 줄었어요':''):''}`)}
 else L.push('🎤 이번주 들려준 소리가 없어요. 하루 한 번 들려주세요.');
 const meal=dc.meal||0;L.push(meal?`🍼 수유: ${meal}번 (하루 약 ${(meal/days).toFixed(1)}번)${dc.snack?` · 이유식 ${dc.snack}번`:''}${dc.diaper?` · 기저귀 ${dc.diaper}번`:''}`:'🍼 수유 기록이 없어요. 기록하면 배고픔을 더 잘 맞혀요.');
 const act=(dc.play||0)+(dc.walk||0)+(dc.out||0);L.push((dc.sleep?`😴 낮잠 ${dc.sleep}번`:'😴 낮잠 기록 없음')+` · 🧸 놀이 ${dc.play||0}번 · 🚼 외출 ${dc.walk||0}번`);
 const cond=[];if((c1.uncomf||0)>=Math.max(2,th.length/3))cond.push('불편해하는 울음이 잦아요');if(dc.temp)cond.push('체온 '+dc.temp+'번 확인');if(dc.med)cond.push('약 '+dc.med+'번');if(dc.vet)cond.push('병원 '+dc.vet+'번');
 L.push('💗 컨디션: '+(cond.length?cond.join(' · '):(th.length||D.length?'무난한 한 주였어요':'기록이 쌓이면 알려줘요')));
 const nx=care().find(x=>!x.done&&dday(x.d)>=0);if(nx){const K=CK.find(k=>k[0]===nx.k)||CK[4];L.push(`${K[1]} 다음 일정: ${nx.t||K[2]} ${nx.d.slice(5).replace('-','.')} (${ddTxt(dday(nx.d))})`)}
 if(top.length)L.push('💡 이번주 한 가지: '+ADV7[top[0][0]]);
 $('briefList').innerHTML=L.map(x=>'<li>'+esc(x)+'</li>').join('')}

/* ---------- 연결 ---------- */
(()=>{const _enter=enter;enter=function(p){_enter(p);renderPets();renderCare();renderBrief();notifyDue()};
 const _addLog=addLog;addLog=function(r){_addLog(r);renderBrief()};
 const _ad=addDiary;addDiary=function(k,n){_ad(k,n);renderBrief()};
 const _sp=saveProf;saveProf=function(){_sp();renderPets();renderBrief()};
 $('careAdd').onclick=()=>{$('careForm').hidden=!$('careForm').hidden;if(!$('cDate').value){const t=new Date(Date.now()+864e5);$('cDate').value=t.getFullYear()+'-'+pad2(t.getMonth()+1)+'-'+pad2(t.getDate())}};
 $('cOk').onclick=addCare;$('notiBtn').onclick=()=>Notification.requestPermission().then(()=>{renderCare();notifyDue()});$('petDel').onclick=delPet;
 $('cKind').innerHTML=CK.map(k=>`<option value="${k[0]}">${k[1]} ${k[2]}</option>`).join('');
 setInterval(()=>{if(document.visibilityState==='visible'){hello2();notifyDue()}},10*60*1000);
 if(pet&&!$('main').hidden){renderPets();renderCare();renderBrief();notifyDue()}})();
