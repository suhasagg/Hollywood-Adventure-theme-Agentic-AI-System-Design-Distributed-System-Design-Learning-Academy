from pathlib import Path
from playwright.sync_api import sync_playwright
p=Path(__file__).parent
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-gpu','--disable-dev-shm-usage']); page=b.new_page(viewport={'width':1000,'height':650}); errors=[];page.on('pageerror',lambda e: errors.append(str(e)))
 html=(p/'Play.html').read_text().replace('<script>const COURSE','<script>window.requestAnimationFrame=f=>{window.frame=f;return 0};</script><script>const COURSE',1).replace('window.riftwalkers={snapshot:', '''window.testOnly={go:(x,z)=>{px=x;pz=z;py=0;update(.04)},tick:()=>update(.04),relics:()=>relics.map(r=>[r.x,r.z]),bridges:()=>bridges,move:()=>{keys.w=true;update(.04);keys.w=false}};window.riftwalkers={snapshot:''',1)
 page.set_content(html,wait_until='domcontentloaded',timeout=8000)
 result=page.evaluate('''()=>{const click=s=>{let e=document.querySelector(s);if(!e||e.disabled)throw Error('invalid '+s);e.click()};click('#start');window.testOnly.move();if(window.riftwalkers.snapshot().pz<=-19)throw Error('movement');click('#pause');click('#explore');for(let w=0;w<6;w++){click('[data-travel="'+w+'"]');let snap=window.riftwalkers.snapshot();if(snap.level!==w)throw Error('travel');for(let [x,z] of window.testOnly.relics())window.testOnly.go(x,z);if(window.riftwalkers.snapshot().relics!==3)throw Error('relics');let hp=window.riftwalkers.snapshot().health;window.testOnly.go(0,10);if(window.riftwalkers.snapshot().health>=hp)throw Error('hazard');window.testOnly.go(window.testOnly.bridges()[0],10);if(window.riftwalkers.snapshot().pz!==10)throw Error('bridge');if(w!==5)click('#mission-control')}return window.riftwalkers.snapshot()}''')
 print(result);print('page errors',errors);assert not errors;b.close()
