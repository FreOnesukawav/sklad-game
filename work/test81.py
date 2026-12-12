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
print(ev('[player,stock.length,document.querySelector("#fail").hidden]'))
print(ev("""()=>{const a=[];for(const mode of [0,1,2]){
 player.mode=mode;walk(0);a.push([actor.visible,cam.position.toArray()])
}
for(const t of tour){
 const g=goal();player.x=g.x+(g.t.door?0:g.t.n%2?0.65:-0.65);player.z=g.z
 walk(0);if(blocked(player.x,player.z)||el('act').disabled)throw Error('failed '+t.address)
 check()
}
return [a,player.step,blocked(2.3,-4),blocked(0,6),blocked(5,6)]}"""))
f.locator('#menu').click();f.locator('#old').click()
p.wait_for_url('http://localhost:3000/')
print(p.evaluate('wallet'))
