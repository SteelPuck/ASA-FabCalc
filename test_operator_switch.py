from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    for first,second,rhs,expected,typ in [('*','xd',"key('f','3')",4320,2),('xd','*',"key('i','3')",360,1),('/','dd',"key('f','2')",5,0),('dd','/',"key('i','4')",30,1),('+','-',"key('f','2')",96,1),('xd','xd',"key('f','3')",4320,2)]:
        got=page.evaluate('()=>{clearAll(); key("f","1");key("f","0");let count=history.length;op('+repr(first)+');op('+repr(second)+');if(acc!==120||pending!=='+repr(second)+'||history.length!==count)throw Error("operator switch lost operand or created history");'+rhs+';equal();return [shown,power]}')
        assert got==[expected,typ],(first,second,got)
        print('PASS',first,'to',second)
    for code, expected in [("op('xd');key('f','3');op('*');key('i','2');equal()",[8640,2]),("op('*');key('i','0');op('+');key('f','2');equal()",[24,1]),("op('xd');key('f','3');op('xd');key('f','2');equal()",[103680,3])]:
        got=page.evaluate('()=>{clearAll();key("f","1");key("f","0");'+code+';return [shown,power]}');assert got==expected,(code,got);print('PASS chain',code)
    b.close()
