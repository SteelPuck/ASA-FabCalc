from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(Path(__file__).with_name('index.html').read_text());page.locator('#st').click();page.get_by_role('button',name='Equal spacing',exact=True).click()
 def click(id):page.locator('#'+id).click()
 def key(id,k):page.locator('#'+id+' button').get_by_text(k,exact=True).click()
 click('spLength');key('spFeetKeys','8');click('spNext');key('spFracKeys','3/4');click('spNext');key('spInchKeys','4');assert 'Pieces: 20' in page.locator('#spResult').inner_text();click('spDone');assert not page.locator('#spPad').is_visible()
 click('spLength');key('spFeetKeys','9');assert page.locator('#spLength').input_value()=="9'";click('spDone');page.locator('#spMode').select_option('count');click('spLimit');assert not page.locator('#spFeetWrap').is_visible();key('spInchKeys','2');key('spInchKeys','0');assert 'Pieces: 20' in page.locator('#spResult').inner_text();click('spDone');click('spWidth');page.locator('#spUnit').select_option('mm');key('spInchKeys','2');key('spInchKeys','5');assert page.locator('#spWidth').input_value()=='25 mm';click('spDone');assert not errors,errors;print('PASS keypad entry, replacement, navigation, count, metric and collapse');b.close()
