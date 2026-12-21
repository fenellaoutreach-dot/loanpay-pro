/* Region-aware advertising: explicit choice required in consent regions.
 * Each tag runs in a separate-origin sandbox, never in the calculator document.
 */
(() => {
  'use strict';
  const placements = {
    native: {key:'606f46f526754a8f6a84c36cfda87cbd',w:0,h:320,kind:21},
    rectangle:{key:'977b4d7fefc2315a2616efd4a9159cff',w:300,h:250,kind:22},
    skyscraper:{key:'a717db73f8ba37ea0043becd5d473d86',w:160,h:600,kind:22},
    leaderboard:{key:'220ae9d3a2122b923f4978c0187f4605',w:728,h:90,kind:22},
    mobile:{key:'dab1bdff554df1fad0df3cad8bac5ecc',w:320,h:50,kind:22},
    banner:{key:'1196cff783073a7eac741dbb9dd19039',w:468,h:60,kind:22},
    smallsky:{key:'dbc473085dda763c68b2da0cf4bc6a7d',w:160,h:300,kind:22}
  };
  const frameOrigin='https://floy-finance.pages.dev';
  const frameRecords=new Map();
  const storageKey='floy-ad-preferences-v1';
  const duration=180*24*60*60*1000;
  const slots=[...document.querySelectorAll('.floy-ad-slot')];
  const settings=document.querySelector('.floy-ad-settings');
  const panel=document.querySelector('.floy-ad-consent');
  if(!panel || !settings)return;
  let allowed=false, choice=null, observer=null;
  // Include the EEA, UK, Switzerland, European countries and EU overseas territories.
  const europe=new Set('AD AL AM AT AX AZ BA BE BG BY CH CY CZ DE DK EE ES EU FI FO FR GB GE GG GI GR HR HU IE IM IS IT JE LI LT LU LV MC MD ME MK MT NL NO PL PT RO RS RU SE SI SJ SK SM TR UA UK VA XK GF GP MQ RE YT MF BL PM WF PF NC TF'.split(' '));
  // Other markets where an affirmative choice may be necessary: no automatic
  // popup outside Europe, but users may opt in from the preferences control.
  const cautious=new Set('BR CA KR ZA TH'.split(' '));
  function privacySignal(){
    return navigator.globalPrivacyControl===true || navigator.doNotTrack==='1' || window.doNotTrack==='1';
  }
  async function visitorCountry(){
    const abort=new AbortController();
    const timeout=setTimeout(()=>abort.abort(),3000);
    try{
      const response=await fetch('/cdn-cgi/trace',{cache:'no-store',credentials:'omit',referrerPolicy:'no-referrer',signal:abort.signal});
      if(!response.ok)return null;
      const match=(await response.text()).match(/^loc=([A-Z]{2})\s*$/m);
      return match && !['XX','ZZ','AP','A1','A2'].includes(match[1]) ? match[1] : null;
    }catch(_){return null;}finally{clearTimeout(timeout);}
  }
  function mark(status){for(const slot of slots)slot.dataset.adStatus=status;}
  function getChoice(){
    try {const v=JSON.parse(localStorage.getItem(storageKey)||'null');return v && (v.value==='yes'||v.value==='no') && v.until>Date.now()?v.value:null;} catch(_){return null;}
  }
  function save(value){choice=value;try{localStorage.setItem(storageKey,JSON.stringify({value,until:Date.now()+duration}));}catch(_){}}
  function select(slot){
    const minViewport=Number(slot.dataset.minViewport||0);
    if(minViewport && window.innerWidth<minViewport)return null;
    const parent=slot.parentElement;
    if(!parent)return null;
    const available=Math.floor(parent.getBoundingClientRect().width) - parseFloat(getComputedStyle(parent).paddingLeft||0) - parseFloat(getComputedStyle(parent).paddingRight||0);
    const type=slot.dataset.placement;
    if(type==='horizontal')return available>=728?'leaderboard':available>=468?'banner':available>=320?'mobile':available>=300?'rectangle':null;
    if(type==='rectangle')return available>=300?'rectangle':null;
    if(type==='native')return available>=300?'native':null;
    if(type==='rail-long')return window.innerWidth>=1100&&available>=160?'skyscraper':null;
    if(type==='rail-short')return window.innerWidth>=1100&&available>=160?'smallsky':null;
    return null;
  }
  function mount(slot){
    if(!allowed||slot.hidden||slot.dataset.loaded||!slot.isConnected)return;
    const type=select(slot), ad=placements[type];
    if(!ad)return;
    const host=slot.querySelector('.floy-ad-host');
    const frame=document.createElement('iframe');
    frame.title='Publicité — réseau externe';
    frame.setAttribute('sandbox','allow-scripts allow-same-origin allow-popups');
    frame.referrerPolicy='strict-origin-when-cross-origin';
    frame.width=ad.w||Math.floor(host.getBoundingClientRect().width);
    frame.height=ad.kind===21&&window.innerWidth<600?380:ad.h;
    frame.loading='eager';
    frame.src=frameOrigin+'/ad-units/'+type+'?v=4';
    slot.dataset.adStatus='loading';
    frame.addEventListener('load',()=>{
      if(frame.isConnected && allowed)frame.contentWindow.postMessage({kind:'floy-ad-start',version:4},frameOrigin);
    });
    host.appendChild(frame);
    slot.dataset.loaded=type;
    const record={slot,frame,ready:false,timer:null};
    frameRecords.set(frame.contentWindow,record);
    record.timer=setTimeout(()=>{if(!record.ready && frame.isConnected)collapse(slot,frame,'frame-not-ready');},30000);
    frame.addEventListener('error',()=>collapse(slot,frame,'frame-error'),{once:true});
  }
  function collapse(slot,frame,reason){
    slot.dataset.adStatus=reason;
    const record=frameRecords.get(frame.contentWindow);
    if(record)clearTimeout(record.timer);
    frameRecords.delete(frame.contentWindow);
    frame.remove();
    slot.hidden=true;
    console.warn('[Floy ads]',slot.dataset.loaded,reason);
  }
  window.addEventListener('message',event=>{
    if(event.origin!==frameOrigin || !event.data || event.data.kind!=='floy-ad-status')return;
    const record=frameRecords.get(event.source);
    if(!record)return;
    const {slot,frame}=record;
    const state=event.data.state;
    if(state==='frame-ready'){record.ready=true;clearTimeout(record.timer);}
    slot.dataset.adStatus=state;
    if(state==='script-error'||state==='no-creative')collapse(slot,frame,state);
    else if(state==='creative-detected')console.info('[Floy ads]',slot.dataset.loaded,state);
  });
  function clear(){
    for(const record of frameRecords.values())clearTimeout(record.timer);
    frameRecords.clear();
    if(observer){observer.disconnect();observer=null;}
    for(const slot of slots){slot.querySelector('.floy-ad-host').replaceChildren();delete slot.dataset.loaded;delete slot.dataset.adStatus;slot.hidden=true;}
  }
  function enable(){
    clear();
    allowed=true;
    if('IntersectionObserver' in window){
      observer=new IntersectionObserver(entries=>{for(const entry of entries)if(entry.isIntersecting){mount(entry.target);observer.unobserve(entry.target);}}, {rootMargin:'600px 0px'});
    }
    for(const slot of slots){
      const type=select(slot);
      if(!type){slot.dataset.adStatus='ineligible-size';continue;}
      slot.hidden=false;
      slot.dataset.adStatus='waiting-for-viewport';
      const ad=placements[type];
      slot.querySelector('.floy-ad-host').style.minHeight=(ad.kind===21&&window.innerWidth<600?380:ad.h)+'px';
      if(observer)observer.observe(slot);else mount(slot);
    }
  }
  function apply(value){
    save(value);panel.hidden=true;
    if(value==='yes'){if(!allowed)enable();}else{allowed=false;clear();for(const slot of slots)slot.dataset.adStatus='consent-declined';}
    settings.textContent='Préférences publicitaires';
  }
  panel.querySelector('[data-floy-choice=yes]').addEventListener('click',()=>apply('yes'));
  panel.querySelector('[data-floy-choice=no]').addEventListener('click',()=>apply('no'));
  settings.addEventListener('click',()=>{panel.hidden=false;panel.querySelector('[data-floy-choice=no]').focus();});
  choice=getChoice();
  if(slots.length){
    if(choice==='no')mark('consent-declined');
    else if(privacySignal())mark('privacy-signal');
    else if(choice==='yes')enable();
    else {
      mark('checking-region');
      visitorCountry().then(country=>{
        // Never override a choice made during the lookup.
        if(choice!==null)return;
        if(country && europe.has(country)){
          mark('awaiting-consent');panel.hidden=false;
        }else if(country && !cautious.has(country)){
          // Default display is not an affirmative consent record.
          enable();
        }else{
          mark(country?'manual-consent-required':'region-unavailable');
        }
      });
    }
  }
  let timer;
  window.addEventListener('resize',()=>{if(!allowed)return;clearTimeout(timer);timer=setTimeout(()=>{
    // Avoid refreshing already served creatives on ordinary resizes.
    for(const slot of slots){
      const wanted=select(slot);
      if(slot.dataset.adStatus==='script-error'||slot.dataset.adStatus==='no-creative'||slot.dataset.adStatus==='frame-error'||slot.dataset.adStatus==='frame-not-ready')continue;
      if(slot.dataset.loaded){
        // Preserve the already served creative; resizing must not refresh impressions.
        slot.hidden=!wanted||slot.dataset.loaded!==wanted;
        continue;
      }
      if(!wanted){if(observer)observer.unobserve(slot);slot.hidden=true;continue;}
      const ad=placements[wanted];
      slot.querySelector('.floy-ad-host').style.minHeight=(ad.kind===21&&window.innerWidth<600?380:ad.h)+'px';
      slot.hidden=false;
      if(observer)observer.observe(slot);else mount(slot);
    }
  },250);});
})();
