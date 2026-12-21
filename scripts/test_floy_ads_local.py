"""Local fixture only: no production ad network calls or impressions."""
import ast
import http.server
import json
import pathlib
import shutil
import threading
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).parent
P=8821; Q=8822
PARENT=f'http://localhost:{P}'
FRAME=f'http://127.0.0.1:{Q}'
js=(ROOT/'floy_ads_runtime.js').read_text().replace('https://floy-finance.pages.dev',FRAME).replace("frame.referrerPolicy='strict-origin-when-cross-origin'","frame.referrerPolicy='no-referrer'")
frame=(ROOT/'floy_ad_frame.js').read_text().replace('https://floy-finance.pages.dev',FRAME).replace('https://floy.pro',PARENT).replace('https://bauval.org/',FRAME+'/')
# Test a legacy parser-writing vendor and a native text-link creative without loading network advertisements.
vendor='<script>var atOptions={format:"iframe"};</script><script src="'+FRAME+'/vendor.js"></script>'
gen=frame.replace('__TAG__',json.dumps(vendor).replace('<',r'\u003c'))
# Reuse the production stylesheet and slot builder, not a copied layout.
build_ast=ast.parse((ROOT/'build_floy_preview.py').read_text())
css=''
for node in build_ast.body:
  if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id=='FLOY_AD_CSS':
    css=ast.literal_eval(node.value)
  elif isinstance(node,ast.AugAssign) and isinstance(node.target,ast.Name) and node.target.id=='FLOY_AD_CSS':
    css+=ast.literal_eval(node.value)
slot_ast=next(node for node in build_ast.body if isinstance(node,ast.FunctionDef) and node.name=='ad_slot')
slot_env={}
exec(compile(ast.Module(body=[slot_ast],type_ignores=[]),'ad_slot','exec'),slot_env)
slot=slot_env['ad_slot']
top='<div class="floy-ad-top">'+slot('horizontal')+slot('horizontal',900)+slot('rectangle',900)*2+'</div>'
lending='<!doctype html><html><head><style>body{margin:0}header{height:76px}main{max-width:1160px;width:calc(100% - 32px);margin:40px auto}'+css+'</style></head><body><header></header><main>'+top+'<h1>Prêts, paiement fractionné et crédit</h1></main><section hidden class="floy-ad-consent"><button data-floy-choice="no">No</button><button data-floy-choice="yes">Yes</button></section><button class="floy-ad-settings">Preferences</button><script>'+js+'</script></body></html>'
requests=[]
fixture_country="FR"
class Handler(http.server.BaseHTTPRequestHandler):
  def log_message(self,*_): pass
  def do_GET(self):
    requests.append(self.path)
    frame_side=self.server.server_port==Q
    if not frame_side and self.path=='/cdn-cgi/trace':
      body=f'loc={fixture_country}\n';kind='text/plain'
    elif not frame_side:
      runtime=js
      body='<!DOCTYPE html><html><head><style>body{margin:0}.floy-ad-slot{width:100%}.floy-ad-host{width:100%}iframe{border:0}</style></head><body><main style="width:310px"><aside hidden class="floy-ad-slot" data-placement="horizontal"><div class="floy-ad-host"></div></aside></main><section hidden class="floy-ad-consent"><button data-floy-choice="no">No</button><button data-floy-choice="yes">Yes</button></section><button class="floy-ad-settings">Preferences</button><script>'+runtime+'</script></body></html>'
      if self.path=='/lending/':body=lending
      kind='text/html'
    elif self.path.startswith('/ad-units/'):
      body='<!doctype html><html><body><script>'+gen+'</script></body></html>'
      kind='text/html'
    elif self.path=='/vendor.js':
      body='document.write(\'<a href="#test" style="display:block;width:300px;height:80px">Mock creative (not an ad)</a>\');'
      kind='application/javascript'
    else:
      body='not found';kind='text/plain'
    self.send_response(200);self.send_header('Content-Type',kind)
    if frame_side and self.path.startswith('/ad-units/'):
      self.send_header('Content-Security-Policy',f'frame-ancestors {PARENT}; sandbox allow-scripts allow-same-origin allow-popups')
    self.end_headers();self.wfile.write(body.encode())
servers=[http.server.ThreadingHTTPServer(('127.0.0.1',p),Handler) for p in [P,Q]]
for srv in servers: threading.Thread(target=srv.serve_forever,daemon=True).start()
try:
  with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=shutil.which('google-chrome') or shutil.which('chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    ctx=browser.new_context(viewport={'width':360,'height':800})
    # For absolute assurance that no ad traffic is created, block every external request.
    ctx.route('**/*',lambda route: route.continue_() if route.request.url.startswith((PARENT,FRAME)) else route.abort())
    page=ctx.new_page();page.set_default_timeout(7000)
    page.on('console',lambda msg: print('console:',msg.text) if msg.type in ('error','warning') else None)
    page.goto(PARENT+'/')
    page.wait_for_function("document.querySelector('.floy-ad-slot').dataset.adStatus==='awaiting-consent'")
    assert '/vendor.js' not in requests
    page.get_by_text('No',exact=True).click()
    assert page.locator('.floy-ad-slot').get_attribute('data-ad-status')=='consent-declined'
    assert '/vendor.js' not in requests
    page.locator('.floy-ad-settings').click()
    page.get_by_text('Yes',exact=True).click()
    page.wait_for_function("document.querySelector('.floy-ad-slot').dataset.adStatus==='creative-detected'",timeout=10000)
    assert page.locator('.floy-ad-slot').get_attribute('data-loaded')=='rectangle'
    assert requests.count('/vendor.js')==1,requests
    print('PASS — blocked referrer, responsive 310px rectangle, mock parser-written creative, single request')
    page.locator('.floy-ad-settings').click();page.get_by_text('No',exact=True).click()
    assert page.locator('.floy-ad-host iframe').count()==0
    assert page.locator('.floy-ad-slot').get_attribute('data-ad-status')=='consent-declined'
    print('PASS — consent withdrawal removes frame')
    # An unrelated direct visit to the frame must never start any vendor script.
    isolated=ctx.new_page()
    before=requests.count('/vendor.js')
    isolated.goto(FRAME+'/ad-units/rectangle?v=4')
    assert isolated.locator('script[src*="vendor.js"]').count()==0
    assert requests.count('/vendor.js')==before
    print('PASS — standalone frame cannot start an ad')
    for width,expected in ((1366,4),(900,4),(768,1),(360,1)):
      test=browser.new_context(viewport={'width':width,'height':768})
      test.route('**/*',lambda route: route.continue_() if route.request.url.startswith((PARENT,FRAME)) else route.abort())
      p2=test.new_page();p2.set_default_timeout(7000)
      before=requests.count('/vendor.js')
      p2.goto(PARENT+'/lending/')
      assert p2.locator('.floy-ad-host iframe').count()==0
      assert p2.locator('.floy-ad-top').bounding_box()['height']==0
      p2.get_by_text('Yes',exact=True).click()
      p2.wait_for_function(f"document.querySelectorAll('.floy-ad-slot[data-ad-status=creative-detected]').length=={expected}",timeout=10000)
      assert requests.count('/vendor.js')==before+expected
      area=p2.locator('.floy-ad-top').bounding_box();heading=p2.locator('h1').bounding_box()
      if expected==4:
        a,b,c,d=[f.bounding_box() for f in p2.locator('.floy-ad-host iframe').all()]
        assert a['width']==b['width']==728 and a['y']+90<=b['y'] and b['y']+90<=c['y']
        assert c['y']==d['y'] and c['x']+300<=d['x'] and c['width']==d['width']==300
      assert heading['y']>=area['y']+area['height']
      assert p2.evaluate('document.documentElement.scrollWidth <= window.innerWidth')
      print(f'PASS — lending {width}px: {expected} ads above content, heading at y={heading["y"]:.0f}, no overflow')
      p2.locator('.floy-ad-settings').click();p2.get_by_text('No',exact=True).click()
      assert p2.locator('.floy-ad-top').bounding_box()['height']==0
      test.close()
    # No consent popup for fresh non-European users; no false consent record.
    for country,expected in (('PK','creative-detected'),('US','creative-detected'),('BR','manual-consent-required'),('XX','region-unavailable')):
      fixture_country=country
      test=browser.new_context(viewport={'width':1366,'height':768})
      test.route('**/*',lambda route: route.continue_() if route.request.url.startswith((PARENT,FRAME)) else route.abort())
      p2=test.new_page();before=requests.count('/vendor.js')
      p2.goto(PARENT+'/lending/')
      p2.wait_for_function(f"document.querySelector('.floy-ad-slot').dataset.adStatus==='{expected}'",timeout=12000)
      if expected=='creative-detected':
        p2.wait_for_function("document.querySelectorAll('.floy-ad-slot[data-ad-status=creative-detected]').length===4",timeout=12000)
        assert requests.count('/vendor.js')==before+4
      else: assert requests.count('/vendor.js')==before
      assert p2.locator('.floy-ad-consent').is_hidden()
      assert p2.evaluate("localStorage.getItem('floy-ad-preferences-v1')") is None
      if country=='PK':
        p2.locator('.floy-ad-settings').click();p2.get_by_text('No',exact=True).click()
        p2.reload()
        assert p2.locator('.floy-ad-slot[data-ad-status=consent-declined]').count()==4
        assert p2.locator('.floy-ad-host iframe').count()==0
      print(f'PASS — {country}: {expected}; no automatic consent popup')
      test.close()
    fixture_country='PK'
    test=browser.new_context()
    test.add_init_script("Object.defineProperty(navigator,'globalPrivacyControl',{get:()=>true})")
    test.route('**/*',lambda route: route.continue_() if route.request.url.startswith((PARENT,FRAME)) else route.abort())
    p2=test.new_page();p2.goto(PARENT+'/lending/')
    assert p2.locator('.floy-ad-slot[data-ad-status=privacy-signal]').count()==4
    assert p2.locator('.floy-ad-host iframe').count()==0
    assert p2.locator('.floy-ad-consent').is_hidden()
    test.close()
    print('PASS — Global Privacy Control respected')
    browser.close()
finally:
  for srv in servers:srv.shutdown()
