document.addEventListener('DOMContentLoaded',()=>{const btn=document.querySelector('.ws-menu'),side=document.querySelector('.ws-sidebar');if(!btn||!side)return;const overlay=document.createElement('button');overlay.type='button';overlay.className='ws-overlay';overlay.setAttribute('aria-label','Close navigation');document.body.append(overlay);function setOpen(open){side.classList.toggle('open',open);overlay.classList.toggle('open',open);btn.setAttribute('aria-expanded',String(open));btn.setAttribute('aria-label',open?'Close navigation':'Open navigation');}btn.addEventListener('click',()=>setOpen(!side.classList.contains('open')));overlay.addEventListener('click',()=>{setOpen(false);btn.focus()});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&side.classList.contains('open')){setOpen(false);btn.focus()}});window.matchMedia('(min-width:1051px)').addEventListener('change',()=>setOpen(false));});

// Keep the voluntary support link accessible on every workspace page.
document.addEventListener('DOMContentLoaded',()=>{const top=document.querySelector('.ws-top');if(top&&!top.querySelector('.ws-support-top')){const theme=top.querySelector('.theme-toggle');if(theme)theme.insertAdjacentHTML('beforebegin',"<a class=\"ws-support-top\" href=\"/support/\"><svg aria-hidden=\"true\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"1.8\" stroke-linecap=\"round\" stroke-linejoin=\"round\"><path d=\"M20.8 4.6a5.5 5.5 0 0 0-7.8 0l-1 1-1-1a5.5 5.5 0 0 0-7.8 7.8l1 1L12 21l7.8-7.6 1-1a5.5 5.5 0 0 0 0-7.8Z\"/></svg><span>Support Us</span></a>");}const side=document.querySelector('.ws-sidebar');if(side){const support=side.querySelector('.ws-support');const labels=side.querySelectorAll('.ws-menu-label');if(support&&labels.length>1){side.insertBefore(support,labels[1]);support.classList.add('ws-support-promoted');}}});

/* Homepage support invitation: automatic once per week; manual preview always available. */
(function(){
 function init(){
   const panel=document.getElementById('support-nudge');
   if(!panel)return;
   const key='loanpay-support-invitation-v2',interval=7*24*60*60*1000;
   let timer,shown=false;
   function read(){try{return Number(localStorage.getItem(key)||0)}catch{return 0}}
   function remember(){try{localStorage.setItem(key,String(Date.now()))}catch{}}
   function dismiss(){clearTimeout(timer);panel.hidden=true;remember()}
   panel.querySelector('.support-nudge-close').addEventListener('click',dismiss);
   panel.querySelector('.support-nudge-later').addEventListener('click',dismiss);
   panel.querySelector('.support-nudge-action').addEventListener('click',dismiss);
   document.addEventListener('keydown',e=>{if(e.key==='Escape'&&!panel.hidden)dismiss()});
   function show(manual=false){
     if(!manual&&(shown||(read()>0&&Date.now()-read()<interval)))return;
     if(!manual&&(document.hidden||document.querySelector('.ws-sidebar.open')||document.querySelector('dialog[open]')||document.activeElement?.matches('input,textarea,select,[contenteditable="true"]'))){timer=setTimeout(()=>show(),3000);return}
     shown=true;panel.hidden=false;remember();
   }
   if(new URLSearchParams(location.search).get('support_preview')==='1')show(true);
   else if(!read()||Date.now()-read()>=interval)timer=setTimeout(()=>show(),5000);
   window.addEventListener('pagehide',()=>clearTimeout(timer),{once:true});
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
