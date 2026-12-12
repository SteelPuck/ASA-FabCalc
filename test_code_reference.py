from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(Path(__file__).with_name('index.html').read_text());page.locator('#st').click();page.get_by_role('button',name='Code Reference').click();assert page.locator('#codeRef').is_visible();n=0
 for c in page.locator('#codeCategory option').all_text_contents():
  page.locator('#codeCategory').select_option(label=c)
  for t in page.locator('#codeTopic option').all_text_contents():
   page.locator('#codeTopic').select_option(label=t);assert t in page.locator('#codeCard').inner_text();n+=1
   for y in ['2015','2018','2021']:
    page.locator('#codeEdition').select_option(y);assert 'review pending' in page.locator('#codeCard').inner_text();assert not page.locator('#codeCard svg').count()
   page.locator('#codeEdition').select_option('2024')
 page.locator('#ct').click();assert not page.locator('#codeRef').is_visible();assert not errors,errors;print('PASS',n,'topics, edition gating and navigation');b.close()
