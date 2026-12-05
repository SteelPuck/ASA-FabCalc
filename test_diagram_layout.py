from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=b.new_page(viewport={'width':390,'height':844},is_mobile=True,has_touch=True)
    page.set_content(Path(__file__).with_name('index.html').read_text())
    for run,rise in [(48,36),(36,48),(120,60),(120,1),(1,120),(1000,1),(1,1000)]:
        page.evaluate('([a,b])=>{tab(true);resetTri();$("run").value=String(a);$("rise").value=String(b);solve()}',[run,rise])
        for _ in range(2):
            data=page.evaluate('''()=>Array.from(document.querySelectorAll('#triangleDiagram text')).map(el=>({id:el.dataset.label,text:el.textContent,transform:el.getAttribute('transform'),box:el.getBoundingClientRect().toJSON()}))''')
            assert len(data)==4
            assert [d['id'] for d in data]==['run','rise','diagonal','angle']
            assert all(not any(word in d['text'] for word in ['Run','Rise','Diagonal','Angle']) for d in data)
            assert 'rotate(0 ' in data[0]['transform']
            assert 'rotate(-90 ' in data[1]['transform']
            box=page.locator('#triangleDiagram').bounding_box()
            for d in data:
                r=d['box']; assert r['left']>=box['x']-1 and r['right']<=box['x']+box['width']+1 and r['top']>=box['y']-1 and r['bottom']<=box['y']+box['height']+1,(run,rise,d)
            page.evaluate('flipDiagram()')
        if (run,rise)==(48,36):page.locator('#triangleDiagram').screenshot(path='/tmp/fabcalc-diagram.png')
    for n in [1,3,5]:
        assert page.evaluate('n=>{let v=13+n/16;return fmt(v).includes("\u2002") && parse(fmt(v))===v}',n)
    page.evaluate('toggleDiagram()')
    for _ in range(2):
        assert 'rotate(-90 ' in page.locator('#triangleDiagram text').nth(1).get_attribute('transform')
        page.evaluate('flipDiagram()')
    print('PASS mixed-fraction separation, parsing and simple-mode rise orientation')
    print('PASS annotation orientations and viewport bounds for seven ratios in both directions')
    b.close()
