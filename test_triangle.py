from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(Path(__file__).with_name('index.html').read_text())
 page.evaluate("tab(true);$('run').value='36';$('rise').value='48';solve()")
 assert '5′-0″' in page.locator('#triangleDiagram').text_content()
 assert page.locator('#answers button').count()==3
 page.evaluate('toggleDiagram()');assert page.locator('#answers button').count()==0
 page.evaluate('toggleDiagram()');assert page.locator('#answers button').count()==3
 page.evaluate('flipDiagram();saveTriangle();resetTri();recallTriangle(triHistory[0])');assert page.evaluate('()=>sol.diag')==60
 assert page.evaluate("()=> $('diag').value")==''
 page.locator('#answers button').nth(2).click();assert page.evaluate('()=>shown')==60
 for run,rise in [(1000,1),(1,1000)]:
  page.evaluate("([a,b])=>{resetTri();$('run').value=String(a);$('rise').value=String(b);solve()}",[run,rise]);assert page.evaluate('()=>Number.isFinite(sol.diag)')
 assert not errors,errors
 print('PASS diagram modes, flip, history recall, known values, transfer, extreme ratios')
 b.close()
