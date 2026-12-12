from playwright.sync_api import sync_playwright
pw=sync_playwright().start()
b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--enable-unsafe-swiftshader'])
p=b.new_page(viewport={'width':900,'height':500})
p.on('pageerror',lambda e:print('ERROR',e.stack))
p.route('http://localhost:3000/**',lambda r:r.fulfill(path='81.html',content_type='text/html'))
p.goto('http://localhost:3000/')
p.locator('#body button').first.click()
p.evaluate("wallet=123;update()")
p.locator('#walk8').click()
p.frame_locator('iframe').locator('#act').wait_for()
f=p.frames[-1];ev=f.evaluate
p.mouse.move(340,280);p.mouse.move(455,256)
print('yaw',ev('player.yaw'))
for i in range(3):
 print(ev("""i=>{
 Object.assign(fleet,depot());Object.assign(player,fleet.units[i]);mount81()
 const u=unit(),sim=(k,n)=>{keys.add(k);for(let j=0;j<n;j++)drive81(.02,0,k==='KeyW'?-1:k==='KeyS'?1:0);keys.clear()}
 if(!i)sim('KeyR',25)
 sim('KeyW',220)
 const before=deckInfo(u)
 for(let j=0;j<3;j++){sim('KeyT',24);sim('wait',20)}
 let raised=[u.load,u.h]
 if(i===2){sim('KeyY',56);raised.push(u.reach);sim('KeyH',56);sim('KeyG',Math.floor((u.h-.14)/.0212))}
 sim('KeyS',32);sim('KeyB',30)
 const back=u.z
 sim('KeyG',100);sim('KeyS',65);sim('KeyB',40)
 const after=[u.z,u.load,u.h];park81()
 return [before,raised,back,after,fleet.driver]
 }""",i))
ev("Object.assign(fleet,depot());Object.assign(player,{x:-3,z:4.82,mode:1});mount81();walk(0)")
p.screenshot(path='drive81.jpg')
