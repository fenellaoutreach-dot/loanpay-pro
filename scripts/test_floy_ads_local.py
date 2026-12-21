"""Local fixture only: no production ad network calls or impressions."""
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
requests=[]
class Handler(http.server.BaseHTTPRequestHandler):
  def log_message(self,*_): pass
  def do_GET(self):
    requests.append(self.path)
    frame_side=self.server.server_port==Q
    if not frame_side:
      runtime=js
      body='<!DOCTYPE html><html><head><style>body{margin:0}.floy-ad-slot{width:100%}.floy-ad-host{width:100%}iframe{border:0}</style></head><body><main style="width:310px"><aside hidden class="floy-ad-slot" data-placement="horizontal"><div class="floy-ad-host"></div></aside></main><section hidden class="floy-ad-consent"><button data-floy-choice="no">No</button><button data-floy-choice="yes">Yes</button></section><button class="floy-ad-settings">Preferences</button><script>'+runtime+'</script></body></html>'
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
    assert page.locator('.floy-ad-slot').get_attribute('data-ad-status')=='awaiting-consent'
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
    browser.close()
finally:
  for srv in servers:srv.shutdown()
