from pathlib import Path
from playwright.sync_api import sync_playwright
import re, hashlib, base64
root=Path(__file__).parent
source=(root/'index.html').read_text()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
 page.set_content('<iframe id="test" style="width:390px;height:844px"></iframe>'); page.locator("#test").evaluate("(el,s)=>el.srcdoc=s",source); page=page.frames[1]; page.wait_for_selector("#fk button"); page.evaluate("window.violations=[]; document.addEventListener('securitypolicyviolation',e=>violations.push(e.effectiveDirective));")
 page.locator('#ct').click(); page.locator('#fk button').first.click(); page.locator('button[onclick="equal()"]').click(); page.locator('#tt').click(); page.locator('#st').click(); page.get_by_role('button',name='Code Reference').click(); page.locator('#codeCategory').select_option(label='Handrails'); page.locator('#codeTopic').select_option(label='Height'); assert page.locator('#codeCard svg').count()==1
 assert page.evaluate('violations')==[],page.evaluate('violations')
 page.evaluate('''()=>{let s=document.createElement('script');s.textContent='window.injected=true';document.body.append(s);let b=document.createElement('button');b.setAttribute('onclick','window.injected=true');document.body.append(b);b.click();fetch('https://blocked.invalid/test').catch(()=>{});let f=document.createElement('iframe');f.src='https://blocked.invalid/';document.body.append(f)}''');page.evaluate("()=>new Promise(r=>setTimeout(r,300))")
 assert page.evaluate('window.injected') is None
 v=page.evaluate('violations'); assert 'script-src-elem' in v and 'script-src-attr' in v and 'connect-src' in v and 'frame-src' in v,v
 print('PASS approved UI controls; injected script, unapproved handler, foreign fetch and iframe blocked',v)
 b.close()
