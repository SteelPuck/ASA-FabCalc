from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(Path(__file__).with_name('index.html').read_text());
 tests=[("length times scalar", "clearAll(); key('f','1');key('f','0');op('*');key('i','3');equal()",30*12,1),("area", "clearAll();key('f','1');key('f','0');op('xd');key('f','3');equal()",4320,2),("volume", "op('xd');key('f','2');equal()",103680,3),("ratio", "clearAll();key('f','1');key('f','0');op('dd');key('f','2');key('i','6');equal()",4,0),("length divide", "clearAll();key('f','1');key('f','0');op('/');key('i','4');equal()",30,1),("negative", "clearAll();key('f','2');signEntry();op('+');key('i','6');equal()",-18,1),("metric", "clearAll();$('entryUnit').value='mm';changeUnit();key('i','2');key('i','5');key('i','4');equal()",10,1),("mixed units", "op('+');$('entryUnit').value='imperial';changeUnit();key('i','2');equal()",12,1)]
 for name,code,v,d in tests:
  got=page.evaluate('()=>{'+code+';return [shown,power]}');assert abs(got[0]-v)<1e-8 and got[1]==d,(name,got);print('PASS',name)
 for mode,val,expected in [('up',-1.03,-16),('down',-1.03,-17),('nearest',-1.03125,-17),('nearest',11.99,192)]:
  assert page.evaluate('([v,m])=>roundedTicks(v,16,m)',[val,mode])==expected
 print('PASS rounding cases')
 page.evaluate("clearAll();key('f','3');send();$('triTarget').value='run';setTri();$('rise').value='4\\\' 0';solve()")
 assert abs(page.evaluate('()=>sol.diag')-60)<1e-8
 page.evaluate("back('diag')");assert page.evaluate('()=>shown')==60
 print('PASS triangle transfer both directions')
 page.evaluate("resetTri();$('run').value='250 mm';$('angleMode').value='pitch';changeAngleMode();$('angle').value='6/12';solve()")
 assert abs(page.evaluate('()=>sol.rise')-125/25.4)<1e-9
 page.evaluate("$('angleMode').value='slope';changeAngleMode()")
 assert abs(float(page.locator('#angle').input_value())-50)<1e-8
 print('PASS metric triangle and pitch conversion')
 page.evaluate("clearAll();key('f','1');op('/');equal()")
 assert 'zero' in page.locator('#msg').inner_text();print('PASS division by zero')
 assert not errors,errors
 page.evaluate("clearAll();$('entryUnit').value='imperial';changeUnit()")
 page.locator('#fk button').filter(has_text='3').click();page.locator('#ik button').filter(has_text='6').click();page.locator('#fr button').get_by_text('1/2',exact=True).click() if False else page.locator('#fr').get_by_text('1/2',exact=True).click()
 assert abs(page.evaluate('()=>raw()')-42.5)<1e-9
 print('PASS actual keypad and fraction clicks')
 assert not errors,errors
 b.close()
