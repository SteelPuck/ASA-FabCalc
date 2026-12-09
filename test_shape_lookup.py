from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(Path(__file__).with_name('index.html').read_text())
 page.locator('#st').click();page.get_by_role('button',name='Material weight',exact=True).click();page.locator('#wtShape').select_option('schedule');page.locator('#wtL').fill("10'");assert '36.6 lb' in page.locator('#wtResult').inner_text();assert '2.067' in page.locator('#wtDetail').inner_text();page.locator('#wtSch').select_option('80');assert '50.3 lb' in page.locator('#wtResult').inner_text();assert '1.939' in page.locator('#wtDetail').inner_text()
 for cat,name,weight in [('hssSquare','HSS6X6X1/4','190.2 lb'),('hssRect','HSS6X4X1/4','156.2 lb'),('hssRound','HSS4.000X0.250','100 lb'),('W','W14X22','220 lb'),('L','L3X3X1/4','49 lb')]:
  page.locator('#wtShape').select_option(cat);page.locator('#wtFilter').fill(name);options=page.locator('#wtPick option');assert options.count()==2,(cat,name,options.count());page.locator('#wtPick').select_option(index=1);assert weight in page.locator('#wtResult').inner_text(),page.locator('#wtResult').inner_text();page.locator('#wtAdd').click()
 assert page.evaluate('wtShapes.length')==1501;assert not errors,errors;print('PASS pipe schedules, HSS/shape lookup, filters, list and browser errors');b.close()
