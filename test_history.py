from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(Path(__file__).with_name('index.html').read_text())
 page.evaluate("addHistory(120,36,'xd',4320,1,1,2);toggleHistory()")
 assert page.locator('.historyDate').inner_text()!='Date not recorded'
 page.get_by_role('button',name='Recall',exact=True).first.click();assert page.evaluate('()=>[shown,power]')==[4320,2]
 page.evaluate('toggleHistory()');page.get_by_role('button',name='Edit',exact=True).first.click()
 page.locator('#historyEditor input').nth(0).fill("12' 0\"");page.locator('#historyEditor input').nth(1).fill("4' 0\"");page.get_by_role('button',name='Calculate',exact=True).click();assert page.evaluate('()=>[shown,power]')==[6912,2]
 assert page.evaluate('()=>history.length')==2
 page.evaluate('toggleHistory()');page.get_by_role('button',name='Edit',exact=True).first.click();page.locator('#historyEditor select').select_option('/');page.locator('#historyEditor input').nth(1).fill('0');page.get_by_role('button',name='Calculate',exact=True).click();assert 'zero' in page.locator('#historyEditor').inner_text();page.locator('#historyEditor input').nth(1).fill('2');page.get_by_role('button',name='Calculate',exact=True).click();assert page.evaluate('()=>[shown,power]')==[72,1]
 page.evaluate('toggleHistory()');page.get_by_role('button',name='Delete',exact=True).first.click();assert page.evaluate('()=>history.length')==2
 page.evaluate("history.push({a:12,b:24,o:'+',r:36});drawHistory()")
 assert 'Date not recorded' in page.locator('#historyItems').inner_text()
 assert page.evaluate("()=>historyParse('−1′-1 3/16″',1)")==-13.1875
 page.on('dialog',lambda d:d.accept());page.get_by_role('button',name='Clear history',exact=True).first.click();assert page.evaluate('()=>history.length')==0
 assert not errors,errors
 print('PASS timestamps, typed recall, editing both operands and operation, validation, deletion, legacy entries, negative dimensions, clear history')
 b.close()
