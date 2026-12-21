/* This frame stays on an isolated origin. Only a consenting Floy parent can
 * initialize its vendor tag. A valid postMessage origin works even if the
 * browser omits document.referrer. No automatic or synthetic ad requests. */
(function () {
  'use strict';
  var parentOrigins = ['https://floy.pro', 'https://www.floy.pro'];
  var frameOrigin = 'https://floy-finance.pages.dev';
  var tag = __TAG__;
  var started = false;
  if (window.parent === window || location.origin !== frameOrigin) return;

  function activate(event) {
    if (started || event.source !== window.parent ||
        !parentOrigins.includes(event.origin) ||
        !event.data || event.data.kind !== 'floy-ad-start' ||
        event.data.version !== 4) return;
    started = true;

    // The vendor's original parser-inserted tags must remain parser-inserted:
    // a dynamically appended vendor script cannot reliably document.write().
    // Rewrite only this isolated frame, never the finance page.
    var parentOrigin = JSON.stringify(event.origin);
    var monitor = `(function(){
      var origin=${parentOrigin},failed=false,done=false,observer,timer;
      function send(state){parent.postMessage({kind:'floy-ad-status',state:state},origin);}
      function creative(){
        return Array.from(document.querySelectorAll('iframe,img,video,object,canvas,a[href]')).some(function(el){
          var box=el.getBoundingClientRect();
          if(box.width<20||box.height<20||getComputedStyle(el).visibility==='hidden')return false;
          if(el.tagName==='IMG')return el.complete&&el.naturalWidth>0;
          if(el.tagName==='IFRAME')return !!el.getAttribute('src')&&!/^about:blank$/i.test(el.getAttribute('src'));
          return true;
        });
      }
      function stop(state){
        if(done)return;done=true;if(observer)observer.disconnect();clearTimeout(timer);send(state);
      }
      function check(){if(!failed&&creative())stop('creative-detected');}
      window.addEventListener('error',function(e){
        if(e.target&&e.target.tagName==='SCRIPT'&&e.target.src.indexOf('https://bauval.org/')===0){
          failed=true;stop('script-error');
        }
      },true);
      window.addEventListener('load',check);
      observer=new MutationObserver(check);
      observer.observe(document.documentElement,{childList:true,subtree:true,attributes:true,attributeFilter:['src','style','class']});
      timer=setTimeout(function(){if(creative())stop('creative-detected');else stop('no-creative');},45000);
      send('frame-ready');
    })();`;
    var markup = '<!doctype html><html lang="fr"><head><meta charset="utf-8">' +
      '<meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1">' +
      '<meta name="referrer" content="origin"><title>Publicité</title>' +
      '<style>html,body{margin:0;padding:0;background:transparent;overflow:hidden}body{width:100%;text-align:center}iframe{max-width:100%;border:0}</style>' +
      '</head><body><script>' + monitor + '<' + '/script>' + tag + '</body></html>';
    document.open();
    document.write(markup);
    document.close();
  }
  window.addEventListener('message', activate);
})();
