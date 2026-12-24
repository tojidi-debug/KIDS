/* 휴대폰 홈 화면에 앱으로 설치 (안드로이드: 설치 창 · 아이폰: 사파리 공유 → 홈 화면에 추가) */
(()=>{let ev=null;const ios=/iphone|ipad|ipod/i.test(navigator.userAgent)||(navigator.platform==='MacIntel'&&navigator.maxTouchPoints>1),standalone=matchMedia('(display-mode: standalone)').matches||navigator.standalone;
 const B=[$('instBtn'),$('instBtn2')].filter(Boolean);const showB=on=>B.forEach(b=>b.hidden=!on);
 addEventListener('beforeinstallprompt',e=>{e.preventDefault();ev=e;showB(true)});
 addEventListener('appinstalled',()=>{showB(false);ev=null});
 if(!standalone&&ios)showB(true);
 const guide=()=>{$('instTxt').innerHTML=ios?'<p>1. 아래(또는 위) <b>공유 버튼 ⬆️</b>을 눌러요.<br>2. <b>「홈 화면에 추가」</b>를 눌러요.<br>3. 오른쪽 위 <b>「추가」</b>를 누르면 끝!</p><p style="color:#999;font-size:12px">사파리(Safari)에서 열어야 보여요.</p>'
  :'<p>크롬 오른쪽 위 <b>⋮ 메뉴</b> → <b>「앱 설치」</b> 또는 <b>「홈 화면에 추가」</b>를 눌러요.</p>';$('instSheet').hidden=false};
 B.forEach(b=>b.onclick=async()=>{if(ev){ev.prompt();const r=await ev.userChoice.catch(()=>null);if(r?.outcome==='accepted')showB(false);ev=null}else guide()});
 $('instX').onclick=()=>$('instSheet').hidden=true;addEventListener('keydown',e=>{if(e.key==='Escape')$('instSheet').hidden=true});
 if(standalone)showB(false)})();
