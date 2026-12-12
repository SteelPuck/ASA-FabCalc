from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
 page.set_content(Path(__file__).with_name('index.html').read_text())
 page.locator('#st').click();page.get_by_role('button',name='Code Reference').click()
 count=0
 for c in page.locator('#codeCategory option').all_text_contents():
  page.locator('#codeCategory').select_option(label=c)
  for t in page.locator('#codeTopic option').all_text_contents():
   page.locator('#codeTopic').select_option(label=t)
   svg=page.locator('#codeCard svg')
   if not svg.count():continue
   dims=svg.locator('line.codeDim')
   for d in dims.all():
    assert d.get_attribute('marker-start')=='url(#codeArrow)' and d.get_attribute('marker-end')=='url(#codeArrow)'
    count+=1
   if t=='Headroom':
    assert svg.locator('path[d="M50 105 L200 15 H305"]').count()==1
    assert dims.count()==2
   if t=='Height' and c=='Handrails':assert svg.locator('path[d="M75 95 L195 15 L250 15 L250 24 L198 24 L75 106 Z"]').count()==1
   if t=='Height' and c=='Guards':assert svg.locator('rect[stroke="#65c48d"]').count()==1
 print(f'PASS {count} arrowed dimension lines, headroom profile, rail top geometry')
 b.close()
