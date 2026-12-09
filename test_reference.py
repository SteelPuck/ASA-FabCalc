from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(Path(__file__).with_name('index.html').read_text());page.locator('#st').click();page.get_by_role('button',name='Shape reference').click()
 for cat,parts,expected in [('W',['14','22'],['13.7','0.335','22 lb/ft']),('channel',['C','12','30'],['30 lb/ft','Web thickness']),('WT',['7','11'],['6.87','11 lb/ft']),('L',['4','3','1/4'],['First leg','4″','3″','5.8 lb/ft']),('hssSquare',['6','1/4'],['0.233','19.02 lb/ft']),('hssRect',['6','4','1/4'],['0.233','15.62 lb/ft']),('hssRound',['4.000','0.250'],['10 lb/ft','Design wall']),('schedule',['2','80'],['2.375','0.218','5.03 lb/ft'])]:
  page.locator('#refType').select_option(cat)
  for i,v in enumerate(parts):page.locator('#refTier'+str(i)).select_option(v)
  result=page.locator('#refValues').inner_text();assert all(v in result for v in expected),(cat,result);assert page.locator('#refDiagram path').count()>0;page.locator('#refTransfer').click();assert page.locator('#wtShape').input_value()==cat;assert page.locator('#reference').is_hidden();page.get_by_role('button',name='Shape reference').click()
 assert not errors,errors
 print('PASS eight reference categories, sample dimensions, diagrams and transfers');b.close()
