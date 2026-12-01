"""Smoke-test the static site locally. This is not exhaustive financial validation."""
from pathlib import Path
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from threading import Thread
import xml.etree.ElementTree as ET
from playwright.sync_api import sync_playwright
import functools
root=Path(__file__).resolve().parents[1]
server=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(SimpleHTTPRequestHandler,directory=str(root)))
Thread(target=server.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{server.server_port}'
urls=[x.text.removeprefix('https://loanpay.pro') for x in ET.parse(root/'sitemap.xml').findall('{*}url/{*}loc')]
fail=[]; count=0
with sync_playwright() as p:
    browser=p.chromium.launch()
    page=browser.new_page(viewport={'width':390,'height':844})
    errors=[]
    page.on('pageerror',lambda error:errors.append(str(error)))
    for url in urls:
        errors.clear()
        try:
            resp=page.goto(base+url,wait_until='load')
            assert resp.status==200
            assert page.locator('h1').count()==1
            assert page.locator('html').get_attribute('lang')=='fr'
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 2'), 'horizontal overflow'
            # Validate JSON-LD from both static HTML and the shared rendered schema.
            schemas=page.evaluate("""() => Array.from(document.querySelectorAll('script[type="application/ld+json"]')).flatMap(s => {const d=JSON.parse(s.textContent); return d['@graph'] || (Array.isArray(d)?d:[d]);})""")
            types={kind for node in schemas for kind in (node.get('@type') if isinstance(node.get('@type'),list) else [node.get('@type')])}
            canonical='https://loanpay.pro'+url
            if url=='/':
                assert {'Organization','WebSite','WebPage'} <= types, 'missing homepage identity schema'
                org=next(n for n in schemas if n.get('@type')=='Organization')
                assert org['url']==canonical and org['@id']==canonical+'#organization', 'incorrect organization identity'
                assert (root/'logo.svg').is_file(), 'missing logo asset'
            else:
                assert 'BreadcrumbList' in types, 'missing BreadcrumbList'
                trails=[n for n in schemas if n.get('@type')=='BreadcrumbList']
                assert len(trails)==1, 'duplicate breadcrumb schema'
                items=trails[0]['itemListElement']
                assert len(items)>=2 and items[-1]['item']==canonical, 'incorrect breadcrumb target'
                assert [i['position'] for i in items]==list(range(1,len(items)+1)), 'incorrect breadcrumb positions'
                assert all(i.get('name') and i.get('item','').startswith('https://loanpay.pro/') for i in items), 'invalid breadcrumb names or URLs'
                assert types.intersection({'WebPage','CollectionPage','AboutPage','ContactPage'}), 'missing page schema'
                if url.startswith('/guides/') and url!='/guides/':
                    assert 'Article' in types, 'missing guide Article'
            form=page.locator('form[data-utility],form[data-mode]')
            if form.count():
                count+=1
                currency=form.first.locator('select#currency,select[name=currency]')
                if currency.count(): assert currency.first.input_value()=='EUR', 'EUR default missing'
                form.first.locator('button[type=submit]').first.click() if form.first.locator('button[type=submit]').count() else form.first.evaluate('(f)=>f.requestSubmit()')
                if page.locator('#utility-output').count():
                    assert page.locator('#utility-output strong').count()>0, 'utility output missing'
            france=page.locator('form[data-fr-tool]')
            if france.count():
                count+=1
                france.locator('button[type=submit]').click()
                assert page.locator('#fr-output strong').count()>0, 'France simulator output missing'
            assert not errors, str(errors)
        except Exception as e: fail.append(f'{url}: {e}')
    page.goto(base+'/mortgage-calculator/')
    assert '12' in page.locator('#fr-insurance-result').inner_text()
    page.goto(base+'/vat-gst-calculator/')
    page.locator('[data-fr-vat="5.5"]').click()
    assert page.locator('input[name=v1]').input_value()=='5.5'
    browser.close()
server.shutdown()
print(f'Browser checked {len(urls)} pages; {count} forms submitted.')
for e in fail: print('FAIL:',e)
if fail: raise SystemExit(1)
