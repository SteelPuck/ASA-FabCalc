from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
 page.set_content(Path(__file__).with_name('index.html').read_text())
 for n,title in [(8675309,'Jenny?'),(1999,'★ GO STARS!')]:
  page.evaluate(f'()=>{{clearAll();i="{n}";op("dd");i="1";render()}}')
  page.locator('button[onclick="equal()"]').click()
  assert page.locator('#eggDialog').is_visible() and page.locator('#eggTitle').inner_text()==title
  assert page.evaluate('()=>[shown,power]')==[n,0]
  page.locator('#eggClose').click()
  print('PASS',title)
 page.evaluate('()=>{clearAll();i="1999";render()}');page.locator('button[onclick="equal()"]').click();assert not page.locator('#eggDialog').is_visible()
 for state in [True,False]:
  for _ in range(6):page.locator('.brandMark').tap()
  assert page.locator('#eggDialog').is_visible();assert page.evaluate('document.body.classList.contains("victoryGreen")')==state
  page.locator('#eggClose').click()
 print('PASS six taps and reversible theme')
 mark=page.locator('.brandMark').bounding_box();page.mouse.move(mark['x']+mark['width']/2,mark['y']+mark['height']/2);page.mouse.down();page.wait_for_timeout(5100);page.mouse.up();assert page.locator('#eggTitle').inner_text()=='Advanced Construction Settings';page.locator('#eggClose').click();print('PASS long press')
 page.evaluate('()=>{Math.random=()=>0.9999;clearAll();i="12";op("/");i="0";equal()}');page.wait_for_timeout(100);assert page.locator('#msg').inner_text()=='Cannot divide by zero';assert page.locator('#eggHumor').is_visible();page.evaluate('clearAll()');page.wait_for_timeout(100);assert not page.locator('#eggHumor').is_visible();print('PASS humor preserves error and clears')
 b.close()
