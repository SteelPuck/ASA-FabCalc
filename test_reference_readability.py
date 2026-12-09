from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for w in (320,390,430,768):
  page=b.new_page(viewport={'width':w,'height':844},is_mobile=True,has_touch=True)
  page.set_content(Path(__file__).with_name('index.html').read_text());page.locator('#st').click();page.get_by_role('button',name='Shape reference').click()
  for cat,parts in [('W',['14','22']),('channel',['C','12','30']),('WT',['7','11']),('L',['4','3','1/4']),('hssSquare',['6','1/4']),('hssRect',['6','4','1/4']),('hssRound',['4.000','0.250']),('schedule',['2','80'])]:
   page.locator('#refType').select_option(cat)
   for i,v in enumerate(parts):page.locator('#refTier'+str(i)).select_option(v)
   box=page.locator('#refDiagram').bounding_box(); assert box['height']>=240,(w,box)
   assert page.locator('#refDiagram text').evaluate_all('els=>els.every(e=>{let b=e.getBoundingClientRect(),s=e.ownerSVGElement.getBoundingClientRect();return b.left>=s.left-1&&b.right<=s.right+1&&b.top>=s.top-1&&b.bottom<=s.bottom+1&&parseFloat(getComputedStyle(e).fontSize)>=17})'),(w,cat)
  page.close()
 b.close()
 print('PASS eight reference categories at 320, 390, 430 and 768 CSS px; label bounds and font size')
