from playwright.sync_api import sync_playwright
pw=sync_playwright().start()
b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--enable-unsafe-swiftshader'])
p=b.new_page(is_mobile=True,has_touch=True,viewport={'width':740,'height':360})
errors=[]
p.on('pageerror',lambda e:errors.append(str(e)))
p.route('http://localhost:3000/**',lambda r:r.fulfill(path='82solo.html',content_type='text/html'))
p.goto('http://localhost:3000/')
p.set_default_timeout(5000)
p.locator('#menu').tap()
p.locator('#order').tap()
ev=p.evaluate
ev("""()=>{
 const click=i=>scanner82.querySelectorAll('button')[i].click()
 const assert=ok=>{if(!ok)throw Error(scanner82.textContent)}
 const reach=()=>{
  const {x,z}=goal()
  Object.assign(player,{x:x+.6,z})
  walk(0);assert(scanner82.open)
 }
 const cartons=()=>[...scanner82.querySelectorAll('.carton')]
 const select=(product,damaged=false)=>cartons().find(b=>b.textContent.startsWith(product)&&
  b.textContent.includes('надрыв')===damaged).click()
 const read=(aligned=true)=>{
  const laser=scanner82.querySelector('.laser')
  laser.style.animation='none'
  laser.style.top=aligned?'50%':'5%'
  click(0)
 }
 for(const [i,n] of order82.entries()){
  pick.foreign[n]=i%2+1
  const before=left82(n)
  reach()
  assert(cartons().filter(b=>b.textContent.startsWith(stock[n+2].product)).length===pick.foreign[n])
  select(stock[n+2].product)
  read(false);assert(scanner82.textContent.includes('Луч прошёл мимо'))
  read()
  assert(pick.carry===null&&left82(n)===before&&scanner82.textContent.includes('Пересорт'))
  if(i===1){
   select(stock[n].product,true);read();assert(pick.carry===null);click(0)
   assert(pick.rejects===1)
  }
  select(stock[n].product);read()
  assert(pick.carry===n&&left82(n)===before-1-(i===1?1:0))
  reach();click(i%4)
  assert(pick.stack.length===i+1)
 }
 assert(scanner82.textContent.includes('Заказ собран'))
}""")
state=ev('JSON.stringify(pick)')
p.reload()
assert ev('JSON.stringify(pick)')==state
assert ev('fleet.pallets[0].kg>20 && !picking()')
ev("""()=>{
 Object.assign(fleet,depot())
 weigh82()
 Object.assign(player,fleet.units[0])
 mount81()
 const drive=(key,frames)=>{
  keys.add(key)
  for(let i=0;i<frames;i++)drive81(.02,0,key==='KeyW'?-1:0)
  keys.clear()
 }
 drive('KeyR',25)
 drive('KeyW',220)
 walk(0)
}""")
for height in (.053,.103,.15):
    p.locator('#up').tap()
    p.wait_for_function('height=>Math.abs(unit().h-height)<.001',arg=height)
assert ev('unit().load===0 && fleet.pallets[0].kg>20')
assert ev("""()=>{
 const start=fleet.pallets[0].z
 for(let i=0;i<32;i++)drive81(.02,0,1)
 keys.add('KeyB')
 for(let i=0;i<30;i++)drive81(.02,0,0)
 keys.clear()
 walk(0)
 return Math.abs(start-fleet.pallets[0].z)>.1&&decks[0].position.z===fleet.pallets[0].z
}""")
p.locator('#down').tap()
p.wait_for_function('unit().h===0 && unit().load===-1')
assert not errors,errors
desktop=b.new_page(viewport={'width':900,'height':500})
desktop.route('http://localhost:3000/**',lambda r:r.fulfill(path='82.html',content_type='text/html'))
desktop.goto('http://localhost:3000/?3d&v=8203')
desktop.frame_locator('iframe').locator('#act').wait_for()
scene=desktop.frames[-1]
desktop.mouse.move(350,265)
yaw=scene.evaluate('player.yaw')
desktop.mouse.move(460,245)
assert scene.evaluate('player.yaw')==yaw
desktop.mouse.click(460,245)
scene.wait_for_function('document.pointerLockElement===screen3')
desktop.mouse.move(497,240)
scene.wait_for_function('yaw=>player.yaw!==yaw',arg=yaw)
desktop.keyboard.press('Escape')
scene.wait_for_function('document.pointerLockElement===null')
yaw=scene.evaluate('player.yaw')
desktop.mouse.move(510,290)
assert scene.evaluate('player.yaw')==yaw
desktop.mouse.click(510,290)
scene.wait_for_function('document.pointerLockElement===screen3')
print('OK: order, pallet lift and release by tap, click-to-lock, Escape and relock')
b.close()
pw.stop()
