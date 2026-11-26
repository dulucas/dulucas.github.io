"""Render the local homepage and exercise its public browsing interactions."""
from pathlib import Path
import json
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]
url=(ROOT/'index.html').as_uri()
(ROOT/'preview').mkdir(exist_ok=True)
with sync_playwright() as p:
 browser=p.chromium.launch(executable_path='/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',headless=True)
 page=browser.new_page(viewport={'width':1440,'height':1000},device_scale_factor=1)
 errors=[];failed=[]
 page.on('pageerror',lambda e:errors.append(str(e)))
 page.on('requestfailed',lambda r:failed.append({'url':r.url,'error':r.failure}))
 page.goto(url);page.wait_for_load_state('networkidle');page.evaluate('document.fonts.ready');page.evaluate("async () => { const images = [...document.images]; images.forEach(i => i.loading='eager'); await Promise.all(images.map(i => i.decode())); }");page.wait_for_timeout(900)
 page.screenshot(path=str(ROOT/'preview/desktop.png'),full_page=True)
 page.screenshot(path=str(ROOT/'preview/desktop-hero.png'))
 assert page.locator('.publication:visible').count()==17
 feature = page.locator('.feature-image').bounding_box();assert feature['height'] < feature['width']
 page.locator('[data-filter=all]').click();assert page.locator('.publication:visible').count()==17
 page.locator('[data-filter=motion]').click();assert page.locator('.publication:visible').count()==4
 page.locator('[data-filter=generation]').click();assert page.locator('.publication:visible').count()==6
 page.locator('[data-filter=all]').click()
 page.locator('#publication-search').fill('PIZZA');assert page.locator('.publication:visible').count()==1
 page.locator('.publication:visible .cite-btn').click();assert page.locator('#citation-dialog').is_visible();assert '2209.07589' in page.locator('#citation-code').inner_text()
 page.locator('#copy-citation').click();page.wait_for_function("/Copied|manually/.test(document.getElementById('copy-status').textContent)",timeout=5000)
 page.keyboard.press('Escape');assert not page.locator('#citation-dialog').is_visible()
 page.locator('#publication-search').fill('nonexistent-paper-xyz');assert page.locator('#empty-state').is_visible()
 page.locator('#show-all').click();assert page.locator('.publication:visible').count()==17
 page.locator('[data-filter=all]').click()
 imgs=page.locator('img').evaluate_all('(xs)=>xs.filter(i=>!i.complete||!i.naturalWidth).map(i=>i.src)');assert not imgs,imgs
 ids=page.locator('[id]').evaluate_all('(xs)=>xs.map(x=>x.id)');assert len(ids)==len(set(ids))
 broken=page.locator('a[href^="#"]').evaluate_all('(xs)=>xs.filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash)');assert not broken,broken
 page.locator('#publications-title').scroll_into_view_if_needed();page.screenshot(path=str(ROOT/'preview/desktop-publications.png'))
 for w in [390,768,1024,1440]:
  page.set_viewport_size({'width':w,'height':844 if w<500 else 1000});page.evaluate('window.scrollTo(0,0)');page.wait_for_timeout(100)
  assert not page.evaluate('document.documentElement.scrollWidth>innerWidth'),f'overflow at {w}'
  if w==390:
   page.screenshot(path=str(ROOT/'preview/mobile.png'),full_page=True)
   page.screenshot(path=str(ROOT/'preview/mobile-hero.png'))
 assert not errors,errors
 assert not failed,failed
 result={'javascript_errors':errors,'failed_requests':failed,'broken_images':imgs,'broken_anchors':broken,'publications':17,'tested_widths':[390,768,1024,1440],'interactions':['filters','search entire archive','empty state','citation dialog','copy feedback','escape close','show all']}
 (ROOT/'preview/qa-results.json').write_text(json.dumps(result,indent=2));print(json.dumps(result))
 browser.close()
