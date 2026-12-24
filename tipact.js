/* 팁 끝 ⭐(메모에 저장) · 🔔(정한 때 알려주기) — 이 기기 안에만 저장 */
const memos=()=>LS.get('memo_'+PID(),[]),rems=()=>LS.get('rem_'+PID(),[]);
const clean=t=>String(t).replace(/\s+/g,' ').trim();
function tipAct(text){const w=document.createElement('span');w.className='tipact';
 const s=document.createElement('span');s.setAttribute('role','button');s.tabIndex=0;s.className='ta-s';s.title='메모에 저장';s.textContent=memos().some(m=>m.t===clean(text))?'★':'☆';
 const b=document.createElement('span');b.setAttribute('role','button');b.tabIndex=0;b.className='ta-b';b.title='알림 정하기';b.textContent='🔔';
 s.onclick=e=>{e.stopPropagation();e.preventDefault();toggleMemo(text);s.textContent=memos().some(m=>m.t===clean(text))?'★':'☆'};
 b.onclick=e=>{e.stopPropagation();e.preventDefault();openRem(text)};w.append(s,b);return w}
function toggleMemo(text){const t=clean(text),L=memos(),i=L.findIndex(m=>m.t===t);if(i>=0)L.splice(i,1);else{L.unshift({t,at:Date.now()});
  try{const R=rates(),id=tid(t);R[id]=R[id]||{s:0,n:0,t};if(!R[id].memo){R[id].s+=5;R[id].n++;R[id].memo=1;LS.set('rate_'+PID(),R)}}catch(e){}} /* 저장한 팁 = 잘 맞는 팁으로 학습 */
 LS.set('memo_'+PID(),L.slice(0,100));renderMemo()}
/* 🔔 알림 정하기 */
let remText='';
function openRem(text){remText=clean(text);$('remTip').textContent=remText;const d=new Date(Date.now()+864e5),P=n=>String(n).padStart(2,'0');
 $('remDate').value=d.getFullYear()+'-'+P(d.getMonth()+1)+'-'+P(d.getDate());$('remTime').value='09:00';$('remSheet').hidden=false}
function remAt(k){const n=new Date(),t=new Date();if(k==='30m')return Date.now()+30*6e4;if(k==='1h')return Date.now()+36e5;
 if(k==='eve'){t.setHours(20,0,0,0);if(t<=n)t.setDate(t.getDate()+1);return +t}if(k==='mor'){t.setDate(t.getDate()+1);t.setHours(9,0,0,0);return +t}
 const v=new Date($('remDate').value+'T'+($('remTime').value||'09:00'));return isNaN(v)?null:+v}
function saveRem(k,how){const when=remAt(k);if(!when||when<Date.now()-6e4)return alert('알릴 시간을 다시 골라 주세요.');
 if(how==='cal'){const P=n=>String(n).padStart(2,'0'),d=new Date(when),dt=d.getFullYear()+P(d.getMonth()+1)+P(d.getDate())+'T'+P(d.getHours())+P(d.getMinutes())+'00',ie=v=>String(v).replace(/[\\,;]/g,'\\$&');
  const txt=['BEGIN:VCALENDAR','VERSION:2.0','PRODID:-//tipremind//KO','BEGIN:VEVENT','UID:tip-'+Date.now(),'DTSTAMP:'+new Date().toISOString().replace(/[-:]/g,'').slice(0,15)+'Z','DTSTART:'+dt,'DURATION:PT15M','SUMMARY:'+ie(nick()+' · '+remText),'BEGIN:VALARM','TRIGGER:PT0M','ACTION:DISPLAY','DESCRIPTION:'+ie(remText),'END:VALARM','END:VEVENT','END:VCALENDAR'].join('\r\n');
  saveFile('팁알림_'+dt.slice(0,8)+'.ics',txt,'text/calendar')}
 else{if('Notification' in window&&Notification.permission==='default')Notification.requestPermission()}
 const L=rems();L.push({id:Date.now(),t:remText,when,how,done:false});LS.set('rem_'+PID(),L.slice(-50));$('remSheet').hidden=true;renderMemo();checkRem()}
function checkRem(){const L=rems(),now=Date.now(),due=L.filter(r=>!r.done&&r.how==='app'&&r.when<=now);const bar=$('remDue');bar.textContent='';bar.hidden=!due.length;
 for(const r of due){const row=document.createElement('div');row.innerHTML='<span>🔔 '+esc(r.t)+'</span>';const ok=document.createElement('button');ok.type='button';ok.textContent='확인';
  ok.onclick=()=>{const v=rems();const x=v.find(z=>z.id===r.id);if(x)x.done=true;LS.set('rem_'+PID(),v);checkRem();renderMemo()};row.append(ok);bar.append(row);
  if(!r.noti){r.noti=1;try{typeof showNoti==='function'&&Notification.permission==='granted'&&showNoti(document.title.split(' ·')[0]+' 🔔',{body:r.t,icon:'icon192.png'})}catch(e){}}}
 if(due.some(r=>r.noti)){const v=rems();for(const x of v)if(due.find(d=>d.id===x.id))x.noti=1;LS.set('rem_'+PID(),v)}}
/* 메모 카드: 저장한 팁 · 예정된 알림 */
function renderMemo(){const ul=$('memoList');if(!ul)return;ul.textContent='';const M=memos(),R=rems().filter(r=>!r.done).sort((a,b)=>a.when-b.when);
 const fmt=t=>{const d=new Date(t);return (d.getMonth()+1)+'.'+d.getDate()+' '+String(d.getHours()).padStart(2,'0')+':'+String(d.getMinutes()).padStart(2,'0')};
 for(const r of R){const li=document.createElement('li');li.innerHTML='<span>🔔 <small>'+fmt(r.when)+(r.how==='cal'?' 📅':'')+'</small> '+esc(r.t)+'</span>';const x=document.createElement('button');x.type='button';x.textContent='×';x.title='알림 지우기';
  x.onclick=()=>{LS.set('rem_'+PID(),rems().filter(z=>z.id!==r.id));renderMemo();checkRem()};li.append(x);ul.append(li)}
 for(const m of M){const li=document.createElement('li');li.innerHTML='<span>⭐ '+esc(m.t)+'</span>';const x=document.createElement('button');x.type='button';x.textContent='×';x.title='메모에서 지우기';
  x.onclick=()=>{LS.set('memo_'+PID(),memos().filter(z=>z.t!==m.t));renderMemo();decorate()};li.append(x);ul.append(li)}
 $('memoEmpty').hidden=!!(M.length||R.length)}
/* 팁 자리마다 ⭐🔔 붙이기 */
function decorate(){const tt=$('todayTxt');if(tt){$('today').querySelector('.tipact')?.remove();if(tt.textContent)$('today').append(tipAct(tt.textContent))}
 for(const li of document.querySelectorAll('#tips li')){const sp=li.querySelector('span');li.querySelector('.stars')?.remove();li.querySelector('.tipact')?.remove();if(sp)li.append(tipAct(sp.textContent))}
 for(const li of document.querySelectorAll('#advList li')){li.querySelector('.tipact')?.remove();const t=li.textContent.trim();if(t&&!/기록을 남기면/.test(t))li.append(tipAct(t))}}
(()=>{for(const f of ['renderToday','showTips','renderAdvice','enter'])window[f]=(o=>function(...a){const r=o.apply(this,a);try{decorate();if(f==='enter'){renderMemo();checkRem()}}catch(e){}return r})(window[f]);
 const _t=$('today');_t.addEventListener('click',()=>setTimeout(decorate,0));
 for(const b of document.querySelectorAll('#remSheet [data-k]'))b.onclick=()=>saveRem(b.dataset.k,$('remHow').value);
 $('remX').onclick=()=>$('remSheet').hidden=true;addEventListener('keydown',e=>{if(e.key==='Escape')$('remSheet').hidden=true});
 setInterval(()=>{if(document.visibilityState==='visible')checkRem()},30000);document.addEventListener('visibilitychange',()=>{if(document.visibilityState==='visible')checkRem()});
 if(typeof pet!=='undefined'&&pet&&!$('main').hidden){decorate();renderMemo();checkRem()}})();
