import json
from playwright.sync_api import sync_playwright
pw=sync_playwright().start()
b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--enable-unsafe-swiftshader'])
p=b.new_page(is_mobile=True,has_touch=True,viewport={'width':740,'height':360})
errors=[]
p.on('pageerror',lambda e:errors.append(str(e)))
p.route('http://localhost:3000/**',lambda r:r.fulfill(path='82solo.html',content_type='text/html'))
p.goto('http://localhost:3000/')
p.set_default_timeout(12000)
ev=p.evaluate
assert ev("Math.abs((hallFront82-.13-.1)-5.77*4/3)<1e-8 && Math.abs((-40.1-hallRear82-.15)-4.55*4/3)<1e-8")
assert ev("Math.abs(aisleHalf82/oldHalfAisle82-4/3)<1e-10")
assert ev("""()=>{
 const initial={...player}
 const snapshot=structuredClone(fleet)
 const allParked=fleet.units.every((u,i)=>u.x===parking82[i].x&&u.z===parking82[i].z&&fits81(u,i))
 const axle={x:X(7),z:-12,yaw:.22,load:2,h:.15,reach:0}
 const everyAisle=Array.from({length:15},(_,i)=>X(i)).every(x=>fits81({...axle,x},2))
 const stacker=fleet.units[2]
 Object.assign(stacker,{...axle,z:3,yaw:0})
 const center=stacker.x
 fleet.driver=2
 for(let i=0;i<510;i++)drive81(.02,0,-1)
 const travelled=stacker.z<-11&&stacker.x===center&&stacker.load===2
 Object.assign(fleet,snapshot);Object.assign(player,initial);clear();walk(0)
 return allParked&&everyAisle&&travelled
}""")
assert ev("fleetAvailability82().map(t=>[t.total,t.free])")==[[4,1],[4,4],[4,1]]
assert ev("Math.abs(shelfY82(2)-shelfY82(1)-2.98)<1e-8 && roofHeight82>rackHeight82")
assert ev("""()=>{
 const initial={...player}
 const snapshot=structuredClone(fleet)
 const stacker=fleet.units[2]
 Object.assign(stacker,{x:X(7),z:-12,yaw:0,load:2,h:.15,reach:0})
 fleet.driver=2
 keys.add('KeyT')
 for(let i=0;i<220;i++)hydraulics(.05)
 keys.clear()
 render81(0)
 const reached=stacker.h>=storageDeckY82(3)&&rigs[2].mastStages[1].position.y>6
 const electric=fleet.units[5]
 Object.assign(electric,{x:X(14),z:-12,yaw:0,load:-1,h:0,reach:0})
 fleet.driver=5
 clear()
 keys.add('KeyT')
 for(let i=0;i<60;i++)drive81(.02,0,-1)
 const electricMoves=electric.z<-14&&Math.abs(electric.h-.18)<.001&&fleetAvailability82()[1].free===3
 Object.assign(fleet,snapshot);Object.assign(player,initial);clear();walk(0)
 return reached&&electricMoves
}""")
assert ev("""()=>{
 const snapshot=structuredClone(fleet)
 const initial={...player}
 const truck=fleet.units[1]
 Object.assign(truck,{x:0,z:-8,yaw:0,load:-1,h:0,reach:0})
 Object.assign(fleet.pallets[1],{x:.23,z:-10.78,yaw:.18})
 fleet.driver=1
 const next=sign=>({...truck,...offset81(truck,sign*.03)})
 const palletExit=!fits81(truck,1)&&fits81(next(-1),1,truck)&&!fits81(next(1),1,truck)
 for(let i=0;i<60;i++)drive81(.02,0,1)
 const leftPallet=truck.z>-7.8
 Object.assign(fleet.pallets[1],snapshot.pallets[1])
 Object.assign(truck,{x:0,z:-8,yaw:0})
 Object.assign(fleet.units[2],{x:0,z:-9.59,yaw:0,h:0,reach:0,load:-1})
 clear()
 const vehicleExit=!fits81(truck,1)&&fits81(next(-1),1,truck)&&!fits81(next(1),1,truck)
 for(let i=0;i<60;i++)drive81(.02,0,1)
 const leftVehicle=truck.z>-7.8
 Object.assign(fleet,snapshot);Object.assign(player,initial);clear();walk(0)
 return palletExit&&leftPallet&&vehicleExit&&leftVehicle
}"""), ev("[fleet.units,parking82]")
assert ev("""()=>{
 const initial={...player}
 Object.assign(player,{x:-20,z:crossZ82(10),yaw:Math.PI/2,pitch:0})
 handle81();walk(0)
 const visible=equipmentPins82.filter(marker=>!marker.hidden)
 const result=fleet.route===0&&visible.some(marker=>marker.classList.contains('selected'))&&
  visible.every(marker=>marker.textContent.includes('м'))
 fleet.route=-1
 Object.assign(player,initial);walk(0)
 return result
}""")
assert ev("picking() && !palletClaimed82() && !decks[0].visible")
assert ev("stackModels82.map(stack=>stack.count/boards82.length)")==[5,7,10]
assert ev("printers82.map(printer=>printer.name)")==['Принтер · начало ВБ','Принтер · начало ВК','Принтер · конец ВМ']
assert ev("palletStations82.every(station=>!blocked(station.spawnX,station.spawnZ,.6)&&!dispatchObstacle82(station.spawnX,station.spawnZ,.6))")
assert ev("printers82.every(p=>!walkBlock(p.x,p.z+Math.cos(p.yaw)))")
assert ev("""()=>{
 const cell=stock[order82[0]]
 Object.assign(player,{x:X(cell.r)+aisleHalf82,z:-2*Math.floor((cell.n-1)/2)-1})
 scan82()
 return !scanner82.open && !palletClaimed82()
}""")
ev("Object.assign(player,{x:palletStations82[0].x,z:palletStations82[0].z-1});walk(0)")
assert p.locator('#scanner h2').inner_text()=='Пустые поддоны'
p.keyboard.press('s')
assert p.locator(':focus').inner_text()=='Закрыть'
p.keyboard.press('a')
assert p.locator(':focus').inner_text()=='Взять поддон'
p.keyboard.press('Space')
assert ev("pick.station===0 && decks[0].visible && stackModels82[0].count===4*boards82.length")
assert ev("""()=>{
 const pallet=orderPallet82()
 const original={...pallet}
 const usable=palletStations82.every(station=>{
  Object.assign(pallet,{x:station.spawnX,z:station.spawnZ,yaw:original.yaw})
  return [Math.PI/2,-Math.PI/2].every(yaw=>{
   const truck={...offset81({...pallet,yaw},-1.79),yaw,h:0,reach:0,load:-1}
   const info=deckInfo(truck)
   return info?.id===0&&info.aligned&&Math.abs(info.gap)<.001&&fits81(truck,0)
  })
 })
 Object.assign(pallet,original)
 return usable&&Math.abs(original.yaw-Math.PI/2)<.001
}""")
assert ev("el('target').textContent===stock[order82[0]].address && goal().y>shelfY82(1)")
assert ev("""()=>{
 const start={x:player.x,z:player.z,yaw:player.yaw,pitch:player.pitch}
 Object.assign(player,fleet.units[0])
 mount81()
 const truck=unit()
 Object.assign(truck,{load:0,h:.15})
 walk(0)
 const address=stock[order82[0]].address
 const followsOrder=el('target').textContent===address&&
  el('where').textContent.includes(address)&&!el('sku').textContent.includes('G')
 const {x,z}=goal()
 Object.assign(truck,offset81({x,z,yaw:truck.yaw},.60))
 walk(0)
 const canPark=el('where').textContent.includes('F')
 handle81()
 walk(0)
 const opened=scanner82.open&&fleet.pallets[0]&&truck.load===0
 scanner82.close()
 Object.assign(fleet,depot())
 Object.assign(player,start)
 walk(0)
 return followsOrder&&canPark&&opened
}""")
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
   assert(tornFace82.visible&&scanner82.querySelector('.carton.torn82'))
   select(stock[n].product,true)
   assert(scanner82.querySelector('.reader.torn82 .handScanner82'))
   read();assert(pick.carry===null);click(0)
   assert(!tornFace82.visible)
   assert(pick.rejects===1)
  }
  select(stock[n].product);read()
  assert(pick.carry===n&&left82(n)===before-1-(i===1?1:0))
  reach()
  assert(scanner82.querySelectorAll('.palletTop82 button').length===4&&
   scanner82.querySelector('.palletProfiles82'))
  if(i===1)assert(scanner82.querySelector('.palletTop82 button').dataset.loaded==='true'&&
    !scanner82.querySelector('.palletTop82 button').disabled)
  click(i%4)
  assert(pick.stack.length===i+1)
  if(i+1<order82.length)assert(el('target').textContent===stock[order82[i+1]].address)
 }
 assert(pick.finish==='wrap'&&!label82.visible&&!wrapBands82.visible)
}""")
state=ev('JSON.stringify(pick)')
p.reload()
assert ev('JSON.stringify(pick)')==state
assert ev("fleet.pallets[0].kg>20 && pick.finish==='wrap' && !label82.visible")
for label, phase, key in [
    ('Обмотать плёнкой','print','Enter'),
    ('Распечатать этикетку','label','Space'),
    ('Наклеить этикетку','deliver','Enter'),
]:
    ev("const destination=goal();Object.assign(player,{x:destination.x+.9,z:destination.z});walk(0)")
    p.get_by_role('button',name=label,exact=True).focus()
    p.keyboard.press(key)
    p.wait_for_function('phase=>pick.finish===phase',arg=phase)
assert ev('wrapBands82.visible && label82.visible')
# A grounded pallet in the neighbouring bay must not complete the order.
assert ev("""()=>{
 Object.assign(orderPallet82(),{x:7.5,z:crossZ82(11),yaw:.7})
 walk(0)
 return pick.finish==='deliver'&&!atGate82()
}""")
# Set up a real lowering action with the pallet skewed and well outside
# the old 1.4 m circle, but still on the marked floor of bay 5.
assert ev("""()=>{
 const pallet={x:4.15,z:crossZ82(10.15),yaw:.7}
 const truck=fleet.units[0]
 Object.assign(truck,offset81(pallet,-1.79),{yaw:pallet.yaw,load:0,h:.15})
 fleet.driver=0
 walk(0)
 return atGate82()&&palletLifted82()&&dist81(orderPallet82(),gate82)>1.4&&pick.finish==='deliver'
}""")
p.keyboard.press('g')
p.wait_for_function("pick.finish==='done'",timeout=12000)
assert ev("unit().load===-1 && Math.abs(orderPallet82().yaw-.7)<.001 && !gateMark82.visible")
assert p.locator('#scanner h2').inner_text()=='Заказ сдан'
p.keyboard.press('Escape')
p.reload()
assert ev("pick.finish==='done' && !scanner82.open")
assert ev("""()=>{
 const before=order82.join(',')
 pick.nextAt=0
 startNewOrder82()
 return picking()&&!palletClaimed82()&&order82.length===6&&
  order82.join(',')!==before&&new Set(order82).size===6&&order82.every(id=>!teamStorage82.has(id))
}""")

ev("""()=>{
 Object.assign(fleet,depot())
 pick.finish='assemble'
 pick.station=0
 refreshDispatch82()
 Object.assign(fleet.units[0],{x:0,z:4.82,yaw:0})
 Object.assign(orderPallet82(),{x:.19,z:1.43,yaw:0})
 weigh82()
 Object.assign(player,fleet.units[0])
 mount81()
 const drive=(key,frames)=>{
  keys.add(key)
  for(let i=0;i<frames;i++)drive81(.02,0,key==='KeyS'?1:0)
  keys.clear()
 }
 drive('KeyR',25)
 drive('KeyS',220)
 walk(0)
}""")
assert ev('deckInfo(unit())?.aligned && Math.abs(deckInfo(unit()).gap)<.075'), ev('[unit(),deckInfo(unit())]')
for height in (.053,.103,.15):
    p.locator('#up').tap()
    p.wait_for_function('height=>Math.abs(unit().h-height)<.001',arg=height)
assert ev('unit().load===0 && fleet.pallets[0].kg===20')
assert ev("""()=>{
 const [holding,free]=rigs[0].hands
 return holding.s===-1&&holding.upper.visible&&holding.fore.visible&&!free.upper.visible&&
  holding.upper.scale.z<.4&&holding.fore.scale.z<.4&&limbs.find(limb=>limb.s===-1).arm.visible
}""")
assert ev("""()=>{
 const start=fleet.pallets[0].z
 for(let i=0;i<32;i++)drive81(.02,0,-1)
 keys.add('KeyB')
 for(let i=0;i<30;i++)drive81(.02,0,0)
 keys.clear()
 walk(0)
 return fleet.pallets[0].z-start>.1&&player.z>unit().z&&unit().z>fleet.pallets[0].z&&decks[0].position.z===fleet.pallets[0].z
}""")
p.locator('#down').tap()
p.wait_for_function('unit().h===0 && unit().load===-1')
assert not errors,errors
desktop=b.new_page(viewport={'width':900,'height':500})
desktop.route('http://localhost:3000/**',lambda r:r.fulfill(path='82.html',content_type='text/html'))
desktop.goto('http://localhost:3000/?3d&v=8214')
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
scene.evaluate("Object.assign(player,{x:0,z:crossZ82(-44.23),yaw:Math.PI,pitch:0,mode:1});walk(0)")
assert scene.evaluate("cam.position.distanceTo(new T.Vector3(player.x,1.63,player.z))<.5")
yaw=scene.evaluate('cam.rotation.y')
desktop.mouse.move(545,300)
scene.wait_for_function('yaw=>Math.abs(cam.rotation.y-yaw)>.03',arg=yaw)
desktop.keyboard.press('m')
assert scene.locator('#opts').evaluate('dialog=>dialog.open')
assert scene.evaluate('lockedLook82()')
yaw=scene.evaluate('player.yaw')
desktop.mouse.move(520,305)
assert scene.evaluate('player.yaw')==yaw
desktop.keyboard.press('Escape')
scene.wait_for_function('!lockedLook82()')
assert scene.locator('#opts').evaluate('dialog=>dialog.open')
scene.locator('#go').click()
desktop.mouse.click(510,290)
scene.wait_for_function('lockedLook82()')
scene.evaluate("Object.assign(player,{x:palletStations82[0].x,z:palletStations82[0].z-1});walk(0)")
assert scene.locator('#scanner').evaluate('dialog=>dialog.open')
assert scene.evaluate('lockedLook82()')
desktop.keyboard.press('Escape')
scene.wait_for_function('!lockedLook82()')
assert scene.locator('#scanner').evaluate('dialog=>dialog.open')
desktop.close()
legacy=ev("""()=>{
 const state=structuredClone(player)
 delete state.layout82
 state.layout82=2
 delete state.parking8211
 delete state.crossAisles8214
 state.fleet.units=state.fleet.units.slice(0,3)
 Object.assign(state.fleet.units[1],oldParking82[1])
 Object.assign(state,{x:6.4+1.86,z:-15})
 Object.assign(state.fleet.pallets[0],{x:6.4+1.86,z:-13,yaw:.7})
 state.fleet.driver=0
 state.fleet.units[0].load=0
 Object.assign(state.pick82,{station:0,finish:'assemble',carry:284})
 return state
}""")
legacy_json=json.dumps(legacy)
p.add_init_script("localStorage.setItem('sklad.8.walk.1', JSON.stringify("+legacy_json+"))")
p.reload()
assert ev("""()=>player.layout82===2 && fleet.driver===0 && pick.carry===284 &&
 fleet.units.length===6 && fleet.units[1].x===parking82[1].x && fleet.units.slice(3).every((u,i)=>u.x===parking82[i+3].x&&u.z===parking82[i+3].z) &&
 vehicleType82(5)===1""")
assert ev("""()=>{
 fleet.driver=-1
 Object.assign(player,{x:46,z:12})
 const supply=teamStock82.size
 let visibleOnRack=false
 const deliveries=new Set()
 const stockedDrivers=new Set()
 for(let i=0;i<3200;i++){
  stepTeam82(.10)
  if(i%20!==0)continue
  for(const driver of crewDrivers82)if(driver.lot)deliveries.add(driver.lane)
  for(const driver of crewDrivers82)if(driver.refill!==null)stockedDrivers.add(driver.lane)
  visibleOnRack ||= [...teamStock82.values()].some(cell=>cell.stored>0)
 }
 return supply===12&&crewPickers82.length===3&&crewDrivers82.length===3&&crewReceivers82.length===2&&
  deliveries.size===3&&stockedDrivers.size===3&&visibleOnRack&&teamStats82.orders>=3&&
  teamStats82.accepted>=3&&teamStats82.stored>=3&&teamStats82.replenished>=6
}"""), ev("[teamStats82,crewDrivers82.map(a=>[a.x,a.z]),inbound82.map(lot=>lot.phase)]")
print('OK: random orders, receipt, storage, replenishment and full player workflow')
b.close()
pw.stop()
