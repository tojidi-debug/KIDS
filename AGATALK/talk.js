/* 아가톡 — 달래기 소리(기기 안에서 만들어 재생) · 아기 신호 읽기 · 마음카드 저장 */
let tctx=null,cur=null,stopT=0;const AC=()=>{tctx=tctx||new AudioContext();if(tctx.state==='suspended')tctx.resume();return tctx};
function noise(kind){const c=AC(),n=c.sampleRate*2,b=c.createBuffer(1,n,c.sampleRate),d=b.getChannelData(0);let l=0;
 for(let i=0;i<n;i++){const w=Math.random()*2-1;if(kind==='brown'){l=(l+.02*w)/1.02;d[i]=l*3.5}else d[i]=w*.5}
 const s=c.createBufferSource();s.buffer=b;s.loop=true;return s}
const SOUNDS={
 white:{t:'백색소음',ic:'41',mk(c,g){const s=noise('white'),f=c.createBiquadFilter();f.type='lowpass';f.frequency.value=6000;s.connect(f).connect(g);s.start();return [s]}},
 shush:{t:'쉬~ 소리',ic:'42',mk(c,g){const s=noise('white'),f=c.createBiquadFilter();f.type='bandpass';f.frequency.value=3500;f.Q.value=.8;const a=c.createGain();s.connect(f).connect(a).connect(g);
  const o=c.createOscillator();o.frequency.value=.5;const og=c.createGain();og.gain.value=.45;o.connect(og).connect(a.gain);a.gain.value=.55;s.start();o.start();return [s,o]}},
 heart:{t:'심장 소리',ic:'40',mk(c,g){const s=noise('brown'),f=c.createBiquadFilter();f.type='lowpass';f.frequency.value=120;const a=c.createGain();a.gain.value=0;s.connect(f).connect(a).connect(g);s.start();
  let t=c.currentTime+.1;const beat=()=>{if(!cur)return;while(t<c.currentTime+2){for(const [dt,v] of [[0,1],[.28,.7]]){a.gain.setValueAtTime(0,t+dt);a.gain.linearRampToValueAtTime(v*2.2,t+dt+.03);a.gain.exponentialRampToValueAtTime(.001,t+dt+.18)}t+=.85}cur&&(cur.hb=setTimeout(beat,800))};beat();return [s]}},
 lullaby:{t:'자장가',ic:'44',mk(c,g){const N=[67,67,64,65,67,72,71,69,67,0,65,64,62,64,65,67,64,0];let i=0,t=c.currentTime+.1;const os=[];
  const play=()=>{if(!cur)return;while(t<c.currentTime+2){const n=N[i++%N.length];if(n){const o=c.createOscillator(),e=c.createGain();o.type='sine';o.frequency.value=440*Math.pow(2,(n-69)/12);e.gain.setValueAtTime(0,t);e.gain.linearRampToValueAtTime(.35,t+.05);e.gain.exponentialRampToValueAtTime(.001,t+.7);o.connect(e).connect(g);o.start(t);o.stop(t+.75)}t+=.5}cur&&(cur.ll=setTimeout(play,900))};play();return os}},
 rain:{t:'빗소리',ic:'43',mk(c,g){const s=noise('brown'),f=c.createBiquadFilter();f.type='highpass';f.frequency.value=400;const s2=noise('white'),f2=c.createBiquadFilter();f2.type='lowpass';f2.frequency.value=2500;const g2=c.createGain();g2.gain.value=.25;s.connect(f).connect(g);s2.connect(f2).connect(g2).connect(g);s.start();s2.start();return [s,s2]}}};
function stopSound(){if(!cur)return;clearTimeout(cur.hb);clearTimeout(cur.ll);clearTimeout(stopT);try{cur.g.gain.setTargetAtTime(0,AC().currentTime,.4)}catch(e){}const n=cur.nodes;setTimeout(()=>n.forEach(x=>{try{x.stop()}catch(e){}}),1500);cur=null;paintSound()}
function playSound(k){const was=cur?.k;stopSound();if(was===k)return;const c=AC(),g=c.createGain();g.gain.value=0;g.connect(c.destination);g.gain.setTargetAtTime(+$('vol').value,c.currentTime,.6);
 cur={k,g,nodes:[]};cur.nodes=SOUNDS[k].mk(c,g);const m=+$('stimer').value;if(m)stopT=setTimeout(stopSound,m*60000);paintSound()}
function paintSound(){[...$('talkGrid').children].forEach(b=>b.classList.toggle('on',b.dataset.k===cur?.k));$('vtpMsg').textContent=cur?SOUNDS[cur.k].t+' 재생 중'+(+$('stimer').value?' · '+$('stimer').value+'분 뒤 꺼짐':''):'눌러서 켜고, 한 번 더 누르면 꺼져요'}
function renderTalk(){const g=$('talkGrid');if(g.children.length&&g.dataset.p===pet)return paintSound();g.textContent='';g.dataset.p=pet;
 for(const [k,s] of Object.entries(SOUNDS)){const b=document.createElement('button');b.type='button';b.dataset.k=k;b.innerHTML=PIC(pet,s.ic)+'<span>'+s.t+'</span>';b.onclick=()=>{playSound(k);b.classList.remove('pop');void b.offsetWidth;b.classList.add('pop')};g.append(b)}paintSound()}
/* 아기 신호 읽기 */
const BCUE={tail:[['입 오물오물·고개 돌려 찾기','hungry'],['눈 비비기·하품','sleepy'],['다리를 배로 끌어올림','uncomf'],['팔다리 버둥·방긋','happy']],
 ear:[['손·주먹 빨기','hungry'],['멍하니 한곳 보기','sleepy'],['등을 활처럼 젖힘','uncomf'],['엄마·아빠 쪽으로 팔 뻗기','hold']],
 eye:[['눈 맞추며 옹알이','happy'],['칭얼대다 장난감 보면 멈춤','bored'],['얼굴이 빨개지며 힘주기','diaper'],['안으면 울음 그침','hold']],
 act:[['기저귀 갈 때가 지남','diaper'],['땀이 나거나 몸이 뜨끈','uncomf'],['한참 깨어 있었음','sleepy'],['혼자 오래 누워 있었음','bored']]};
const BLAB={boy:['입·얼굴','손·몸','표정·행동','상황'],girl:['입·얼굴','손·몸','표정·행동','상황']};
let bodySel={};
function openBody(){bodySel={};const box=$('bodyRows');box.textContent='';
 ['tail','ear','eye','act'].forEach((k,i)=>{const r=document.createElement('div');r.className='brow';r.innerHTML='<b>'+BLAB[pet][i]+'</b>';
  for(const [t,s] of BCUE[k]){const b=document.createElement('button');b.type='button';b.textContent=t;b.onclick=()=>{bodySel[k]=bodySel[k]===s&&b.classList.contains('on')?undefined:s;[...r.querySelectorAll('button')].forEach(x=>x.classList.toggle('on',x===b&&bodySel[k]))};r.append(b)}box.append(r)});
 $('bodySheet').hidden=false}
function bodyResult(){const v=Object.values(bodySel).filter(Boolean);if(!v.length)return;const c={};for(const s of v)c[s]=(c[s]||0)+1;const st=Object.entries(c).sort((a,b)=>b[1]-a[1])[0][0];
 $('bodySheet').hidden=true;const r={st,p:{},sounds:[],why:['아기 신호로 본 마음 ('+v.length+'가지)'],conf:c[st]/v.length,when:Date.now(),pet};last=r;showResult(r);addLog(r);$('teach').hidden=true;
 document.querySelector('#tabs button[data-t=listen]')?.click()}
/* 결과 카드 이미지로 저장 */
async function saveCard(){if(!last)return;const cv=document.createElement('canvas');if(!CanvasRenderingContext2D.prototype.roundRect)CanvasRenderingContext2D.prototype.roundRect=function(x,y,w,h){this.rect(x,y,w,h)};cv.width=720;cv.height=420;const g=cv.getContext('2d');
 const col=getComputedStyle(document.body);g.fillStyle='#ffffff';g.fillRect(0,0,720,420);g.fillStyle=col.getPropertyValue('--tb')||'#fff';g.beginPath();g.roundRect(20,20,680,380,36);g.fill();
 const img=document.querySelector('#resChar img');if(img){await img.decode().catch(()=>{});g.drawImage(img,40,60,300,300)}
 g.fillStyle='#fff';g.strokeStyle=col.getPropertyValue('--t2')||'#ccc';g.lineWidth=6;g.beginPath();g.roundRect(360,130,320,120,40);g.fill();g.stroke();
 g.fillStyle=col.getPropertyValue('--t3')||'#555';g.textAlign='center';let fs=34;do{g.font='900 '+fs+'px \"Noto Sans KR\",sans-serif'}while(g.measureText(last.line||'').width>290&&--fs>16);g.fillText(last.line||'',520,203);
 g.fillStyle='#8a7d78';g.font='500 22px "Noto Sans KR",sans-serif';g.fillText(nick()+'의 마음 · 아가톡',520,300);g.font='400 16px "Noto Sans KR",sans-serif';g.fillStyle='#b3a8a2';g.fillText('참고용 추정이에요',520,330);
 const blob=await new Promise(r=>cv.toBlob(r,'image/png'));
 try{const f=new File([blob],'아가톡_마음카드.png',{type:'image/png'});if(navigator.canShare?.({files:[f]})){await navigator.share({files:[f]});return}}catch(e){}
 const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download='아가톡_마음카드.png';a.click()}
$('vol').oninput=()=>{if(cur)cur.g.gain.setTargetAtTime(+$('vol').value,AC().currentTime,.2)};$('stimer').onchange=()=>{if(cur){clearTimeout(stopT);const m=+$('stimer').value;if(m)stopT=setTimeout(stopSound,m*60000)}paintSound()};
$('bodyBtn').onclick=openBody;$('bodyOk').onclick=bodyResult;$('bodyX').onclick=()=>$('bodySheet').hidden=true;$('cardBtn').onclick=saveCard;
$('replyBtn').onclick=()=>{if(!last)return;const m={hungry:'heart',sleepy:'lullaby',diaper:'shush',uncomf:'shush',hold:'heart',happy:'lullaby',bored:'lullaby'};document.querySelector('#tabs button[data-t=talk]')?.click();renderTalk();if(cur?.k!==(m[last.st]||'white'))playSound(m[last.st]||'white')};
