/* 아래 탭·위 버튼 아이콘을 우리 이모티콘으로 (아이 모습에 맞춰) */
function paintIcons(){try{const S=SET(),L=k=>stList(k)[0]?.[0],T=window.TABIC||{};
 const ic={listen:T.listen||S.listen,talk:T.talk||S.greet,care:T.care||L('hungry'),log:T.log||L('happy')};
 for(const b of document.querySelectorAll('#tabs button')){const id=ic[b.dataset.t];if(id==null)continue;b.querySelector('i').innerHTML=String(id).startsWith('rec:')?`<img class="chr" src="img/rec/${id.slice(4)}.webp" alt="">`:PIC(pet,id)}
 $('profBtn').innerHTML=PIC(pet,T.prof||S.greet).replace('class="chr"','class="bic"')+'정보입력';
 $('back').innerHTML='<img class="bic" src="icon192.png" alt="">처음'}catch(e){}}
(()=>{const _e=enter;enter=function(p){_e(p);paintIcons()};const _s=saveProf;saveProf=function(){_s();paintIcons()};if(typeof pet!=='undefined'&&pet&&!$('main').hidden)paintIcons()})();
