from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(Path(__file__).with_name('index.html').read_text())
 page.locator('#st').click();page.get_by_role('button',name='Material weight',exact=True).click();page.locator('#wtShape').select_option('schedule');page.locator('#wtL').fill("10'");assert '36.6 lb' in page.locator('#wtResult').inner_text();page.locator('#wtSch').select_option('80');assert '50.3 lb' in page.locator('#wtResult').inner_text()
 for cat,parts,weight in [('hssSquare',['6','1/4'],'190.2 lb'),('hssRect',['6','4','1/4'],'156.2 lb'),('hssRound',['4.000','0.250'],'100 lb'),('W',['14','22'],'220 lb'),('L',['3','3','1/4'],'49 lb'),('channel',['C','12','30'],'300 lb'),('WT',['22','204'],'2,040 lb')]:
  page.locator('#wtShape').select_option(cat)
  for i,v in enumerate(parts):page.locator('#wtTier'+str(i)).select_option(v)
  assert weight in page.locator('#wtResult').inner_text(),(cat,page.locator('#wtResult').inner_text());assert page.locator('#wtL').input_value()=="10'";page.locator('#wtAdd').click()
 print(page.evaluate('''()=>{let n=0;for(let [i,r] of wtShapes.entries()){let t=['C','MC'].includes(r[0])?'channel':r[0];$('wtShape').value=t;wtPopulate(true);for(let [j,v] of wtParts(r).entries()){let e=$('wtTier'+j);if(![...e.options].some(o=>o.value===v))throw Error('missing '+r[1]);e.value=v;wtPopulate()}if($('wtPick').value!==String(i))throw Error('incorrect selection '+r[1]);n++}return n}'''))
 assert not errors,errors;print('PASS all 1501 shape selections, pipe schedules, example weights, list and preserved length');b.close()
