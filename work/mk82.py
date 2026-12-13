from pathlib import Path
import runpy
runpy.run_path('mk81.py')
s=Path('world81').read_text().replace('8.1<','8.2<')
def patch(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
patch('const wood=', Path('order82').read_text()+'\nconst wood=')
patch('const layers=1+Math.floor(random()*3),h=', '''const naturalLayers=1+Math.floor(random()*3)
 const layers=!k?Math.max(2,naturalLayers):naturalLayers,h=''')
patch('const b=y+.2','const first82=batch.length\n const b=y+.2')
patch('.043,.15,navy)}','.043,.15,navy)}\n if(!k)bins82[n].push([first82,batch.length])')
patch('<dialog id="opts">','<dialog id="scanner"></dialog><dialog id="opts">')
patch('Склад и техника</h2>','Склад и техника</h2><button id="order">ТСД · Текущий заказ</button><p>Следуйте к адресу в ТСД. Если везёте поддон, оставьте рохлю рядом с ячейкой клавишей F. Для укладки подойдите к поддону.</p>')
patch('Пройдите пять контрольных точек или исследуйте склад. К ячейке подойдите со стороны прохода и нажмите «Проверить» или E.', 'Подойдите к цели пешком для сканирования или укладки.')
patch('function goal(){',Path('pick82').read_text()+'\n'+Path('dispatch82').read_text()+'\nfunction goal(){')
patch('const t=tour[player.step]',"""if(!palletClaimed82())return stationGoal82()
 if(pick.finish!=='assemble')return dispatchGoal82()
 if(pick.carry!==null){
 const b=orderPallet82()
 return {x:b.x,z:b.z,y:.75,t:{address:'Поддон · укладка',product:stock[pick.carry].product}}
 }
 const t=stock[order82[pick.stack.length]]""")
start=s.index('function job(){')
end=s.index('const dialog=',start)
s=s[:start]+"""function job(){
 const g=goal()
 el('step').textContent='ТСД · '+pick.stack.length+' / '+order82.length
 el('target').textContent=g?g.t.address:nextOrderReady82()?'Новый заказ':'Заказ сдан'
 el('sku').textContent=g?g.t.product:nextOrderReady82()?'Откройте ТСД, чтобы принять':'Ожидаем следующий заказ'
}
function check(){
 if(unit()||el('act').disabled)return
 interact82()
}
"""+s[end:]
patch(":'Проверить · E'",":(pick.carry!==null?'Уложить · E':'ТСД · E')")
patch("btn.textContent='Новый обход'","btn.textContent='Итоги заказа'")
patch('if(dialog.open)return','if(dialog.open||scanner82.open)return')
patch('</style>',Path('scanner82.css').read_text()+'</style>')
patch('<script>LIBRARY</script>', '<script>'+Path('modal82').read_text()+'</script>\n<script>LIBRARY</script>')
# Mouse input is accepted only while the scene owns pointer lock.
patch("if(e.pointerType==='mouse'){if(!document.pointerLockElement)mouseLook(e.movementX,e.movementY);return}", "if(e.pointerType==='mouse')return")
patch("if(e.code==='Escape')clear()", "if(e.code==='Escape'){document.exitPointerLock?.();clear()}")
patch("Щелчок по складу захватывает мышь, Esc освобождает.", "Клик по сцене скрывает курсор и включает обзор. Esc возвращает курсор.")
patch('трижды зажмите и отпустите T', 'трижды нажмите T. Чтобы опустить груз, нажмите G')
patch('Качайте T три раза', 'Нажмите T три раза')
patch('>↓ G</button>', '>Опустить · G</button>')
patch("let velocity=0,", "let pumpQueued=false,pumpHeld=false,lowerManual=false\nlet velocity=0,")
patch("keys.add(e.code)","""keys.add(e.code)
 if(fleet.driver===0&&e.code==='KeyT')pumpQueued=true
 if(fleet.driver===0&&e.code==='KeyG')lowerManual=true""")
patch("b.setPointerCapture(e.pointerId);held81.add(b.id)", """b.setPointerCapture(e.pointerId);held81.add(b.id)
  if(fleet.driver===0&&b.id==='up')pumpQueued=true
  if(fleet.driver===0&&b.id==='down')lowerManual=true""")
patch("function clear(){keys.clear();", "function clear(){pumpQueued=pumpHeld=lowerManual=false;keys.clear();")
patch("if(dn){\n u.h=", """const pump=manual&&(pumpQueued||(up&&!pumpHeld))
 pumpQueued=false
 pumpHeld=!!up
 if(dn||(manual&&lowerManual)){
 u.h=""")
patch("if(u.h===0&&u.load>=0){u.load=-1;notify81('Поддон на полу · сдайте назад')}", """if(u.h===0){
 lowerManual=false
 if(u.load>=0){
  const delivering=u.load===0&&pick.finish==='deliver'
  u.load=-1
  if(!delivering)notify81('Поддон на полу · сдайте назад')
  else if(!atGate82())notify81('Поддон вне зоны · довезите до площадки ворот 5')
 }
 }
 lever=stroke81
 return""")
patch("if(up&&!dn){", "if(manual?pump:up){")
patch(""" const before=stroke81
 stroke81=Math.min(1,stroke81+dt*2.35)
 if(before<1&&stroke81===1)u.h=Math.min(.15,u.h+.05)""", """ stroke81=1
 u.h=Math.min(.15,u.h+.05)""")
patch('if(dirty81||held81.size','if(dirty81||pumpQueued||lowerManual||held81.size')
patch("'Груз на вилах · G опустить'", "'Поддон поднят · W/S — ход'")
patch("el('sku').textContent=performance.now()<expiry?message:tip", """if(picking())job()
 el('sku').textContent=performance.now()<expiry?message:tip""")
patch("if(unit())return\n const g=goal()", "if(unit()&&!picking())return\n if(!unit())job()\n const g=goal()")
patch("place+='  ·  '+arrow+' '+(via||Math.ceil(distance)+' м')", """if(unit()){
 if(pick.finish==='deliver'&&unit().load===0&&atGate82())place='Опустите поддон у ворот · G'
 else if(distance<3&&pick.finish!=='deliver')place='Остановитесь и оставьте рохлю · F'
 else place=g.t.address+' · '+arrow+' '+(via||Math.ceil(distance)+' м')
 }else place+='  ·  '+arrow+' '+(via||Math.ceil(distance)+' м')""")
patch("el('where').textContent=place\n}", "el('where').textContent=place\n if(!unit())autoPick82()\n}")
patch('if(!dialog.open&&!document.hidden)','if(!dialog.open&&!scanner82.open&&!document.hidden)')
patch('Object.assign(fleet,depot());','Object.assign(fleet,depot());weigh82();')
patch('function handle81(){','function handle81(){\n if(pick.carry)return notify81("Сначала уложите коробку")')
# Keep the collision and fork geometry in truck coordinates; the manual
# operator stands at the handle and faces away from the forks.
patch('function offset81(p,d,l=0){', '''function operator82(u,index){
 return index===0?offset81(u,-.60):u
}
function offset81(p,d,l=0){''')
patch('p.x=u.x;p.z=u.z', 'const operator=operator82(u,i)\n p.x=operator.x;p.z=operator.z')
patch('yaw:u.yaw,pitch:-.38','yaw:u.yaw+(i===0?Math.PI:0),pitch:-.38')
patch('player.yaw=unit().yaw;player.pitch', 'player.yaw=unit().yaw+(fleet.driver===0?Math.PI:0);player.pitch')
patch('const desired=unit()?unit().yaw', 'const desired=unit()?unit().yaw+(fleet.driver===0?Math.PI:0)')
patch('const desired=locked||brake?0:-clamp(z,-1,1)*max', 'const desired=locked||brake?0:clamp(z,-1,1)*max*(i===0?1:-1)')
patch('offset81(u,.06,s*.255)', 'offset81(u,i===0?-.60:.06,(i===0?-s:s)*.255)')
patch('const d=dist81(player,u);if(d<min)', 'const d=dist81(player,operator82(u,i));if(d<min)')
patch('for(const d of [0,.48,1,1.45+p.reach,tip-.15])','for(const d of [id===0?-.60:0,0,.48,1,1.45+p.reach,tip-.15])')
patch('d===0?.31:', 'd<=0?.31:')
patch('if(blocked(x,z)||obstacles81({x,z},-1,true))', 'if(blocked(x,z)||dispatchObstacle82(x,z,.27)||obstacles81({x,z},-1,true))')
patch('||obstacles81(a,id))return false','||dispatchObstacle82(a.x,a.z,d>=1.45&&loaded?.62:.35)||obstacles81(a,id))return false')
patch('fleet.pallets.some(b=>{const a=', 'fleet.pallets.some((b,i)=>{if(i===0&&!palletClaimed82())return false;const a=')
patch('if(fleet.units.some(u=>u.load===id))return','if((id===0&&!palletClaimed82())||fleet.units.some(u=>u.load===id))return')
patch('if(p.load===i)continue','if(p.load===i||(i===0&&!palletClaimed82()))continue')
patch('for(let i=0;i<4;i++){\n const base=joint(scene,0,0,0)', 'function buildPallet82(base){')
patch(' if(i===1||i===2)for(let l=', ' }\nfor(let i=0;i<4;i++){\n const base=joint(scene,0,0,0)\n buildPallet82(base)\n if(i===1||i===2)for(let l=')
patch("Двигайтесь джойстиком или стрелками.", "Движение · WASD или джойстик. В окнах · WASD и пробел или Enter.")
patch("W/S — ход, A/D — руль", "W/S — ход, A/D — руль. На ручной рохле W тянет её за вами, S подаёт вилы к поддону")
patch("Object.assign(fleet,depot());weigh82();", "const orderDeck={...orderPallet82()};Object.assign(fleet,depot());if(palletClaimed82())Object.assign(orderPallet82(),orderDeck);weigh82();")
patch('const tiller=joint(base,0,i?.68:.315,.254)', """if(i===0)part(base,0,.24,.66,.135,.13,.95,boot)
 const tiller=joint(base,0,i?.68:.315,i?.254:1.10)""")
patch("hands.push({grip,arm:part(scene,0,0,0,.103,.105,1,skin),s})", """hands.push({grip,s,
  upper:part(scene,0,0,0,.126,.126,1,cloth),
  fore:part(scene,0,0,0,.10,.10,1,skin)
 })""")
start=s.index(' m.hands.forEach(({grip,arm,s})=>{')
end=s.index('\n })\n fleet.pallets',start)
s=s[:start]+" m.hands.forEach(hand=>reachGrip82(hand,u,i,active))"+s[end:]
patch('(active?lever*.67:0)', '(active?lever*(i===0?.24:.67):0)')
patch('function render81(dt){',Path('towing82').read_text()+'\nfunction render81(dt){')
patch('m.arm.visible=!unit()', 'm.arm.visible=!unit()||(fleet.driver===0&&m.s===-1)')
patch('m.arm.rotation.x=-.52*k', 'm.arm.rotation.x=(fleet.driver===0?-.32:-.52)*k')
patch('function settings(){document.exitPointerLock?.();clear();','function settings(){clear();')
patch("el('go').onclick=()=>dialog.close()",Path('look82').read_text()+"\nel('go').onclick=()=>dialog.close()")
start=s.index(' let back=0\n if(p.mode===1)')
end=s.index('\n }\n light.position',start)
s=s[:start]+""" const eye=1.63+(p.mode===0?.022*s*Math.sin(stride*2):0)
 let back=0
 if(p.mode===1){
  for(let offset=.08;offset<=3.65;offset+=.08){
   if(blocked(p.x+sn*offset,p.z+cs*offset,.14))break
   back=offset
  }
 }
 actor.visible=p.mode===1&&back>.58
 cam.position.set(p.x+sn*back,eye+back*.30,p.z+cs*back)
 // Wall contact changes only distance. The view always follows the mouse.
 cam.rotation.set(clamp(p.pitch-(p.mode===1?.20:0),-1.47,.85),p.yaw,0,'YXZ')"""+s[end:]
patch("\n ui81()\n", "\n if(completeDelivery82())return\n ui81()\n")
patch('(id===0&&!palletClaimed82())', "(id===0&&(!palletClaimed82()||pick.finish==='done'))")
patch('floor.wrapS=floor.wrapT=T.RepeatWrapping;floor.repeat.set(20,12)',Path('layout82').read_text()+'\nfloor.wrapS=floor.wrapT=T.RepeatWrapping;floor.repeat.set(hallWidth82/5,12)')
patch('plane(100,60,floor','plane(hallWidth82,60,floor')
patch('const pitch=6.4,X=i=>(i-7)*pitch,navy=', 'const navy=')
patch('wall(0,-44.8,100,.3);wall(0,14.8,100,.3)', 'wall(0,-44.8,hallWidth82,.3);wall(0,14.8,hallWidth82,.3)')
patch('wall(s*49.7,-15,.35,60);wall(s*26,6,47,.26)','wall(s*(hallWidth82/2-.3),-15,.35,60);wall(s*(hallWidth82/4+1.25),6,hallWidth82/2-2.5,.26)')
patch('for(let x=-48;x<50;x+=4)', 'for(let x=-hallWidth82/2+2;x<hallWidth82/2;x+=4)')
patch('for(let x=-48;x<49;x+=4)', 'for(let x=-hallWidth82/2+2;x<hallWidth82/2;x+=4)')
patch('box(0,7.64,z,99,','box(0,7.64,z,hallWidth82-1,')
patch('box(0,.01,z,97,','box(0,.01,z,hallWidth82-3,')
patch('roof.scale.set(100,','roof.scale.set(hallWidth82,')
patch('x+side*2.56', 'x+side*rackOffset82')
patch('a-.7,a+.7', 'a-rackHalfDepth82,a+rackHalfDepth82')
patch('x-2.54,2.36', 'x-rackOffset82,2.36')
patch('x+s*1.59', 'x+s*(aisleHalf82-.27)')
patch('x+s*1.5,.012','x+s*(aisleHalf82-.36),.012')
patch('plane(6.4,40,shade,X(i)-3.2', 'plane(pitch,40,shade,X(i)-pitch/2')
patch('(t.n%2?-1:1)*1.86','(t.n%2?-1:1)*aisleHalf82')
patch("return {driver:-1,route:-1,units:types.map((_,i)=>({x:-3-2.25*i,z:4.82,yaw:0,h:0,reach:0,load:-1})),pallets:[0,1,2,3].map(i=>({x:-3-2.25*i+(i===0?.19:0),z:1.43,yaw:0,kg:[20,220,420,20][i]}))}", """return {
  driver:-1,route:-1,
  units:parking82.map(slot=>({...slot,h:0,reach:0,load:-1})),
  pallets:trainingDecks82.map((slot,i)=>({...slot,yaw:0,kg:[20,220,420,20][i]}))
 }""")
patch('const fleet=player.fleet??=depot()', 'migrateLayout82()\nconst fleet=player.fleet??=depot()')
start=s.index('for(let j=0;j<4;j++){\n const a=-3-2.25*j')
end=s.index('flush()',start)
s=s[:start]+"""parking82.forEach((slot,i)=>{
 const {x,z}=slot
 for(const side of [-1,1])box(x+side*1.04,.023,11.4,.045,.008,5.7,0xffc354)
 box(x,.024,14.24,2.08,.01,.05,0x37e6c3)
 const map=texture(512,104,g=>{
  g.fillStyle='#13283d';g.fillRect(0,0,512,104)
  g.fillStyle='#ffc051';g.font='bold 44px Arial';g.textAlign='center'
  g.fillText(types[i],256,66,490)
 })
 plane(1.93,.4,map,x,.034,z-2.45,0,-Math.PI/2)
})
"""+s[end:]
patch('Object.assign(player,{x:-3,z:5.32,yaw:0,pitch:-.32})', 'Object.assign(player,{x:parking82[0].x,z:8.25,yaw:Math.PI,pitch:-.32})')
patch("""if(p.z<0){tx=aisle*pitch;tz=1.7;via='Выход'}
 else if(p.z<6.6){tx=0;tz=p.z<4.8?5:7.6;via='К воротам'}""", """const exit=warehouseExit82(p)
 if(exit){tx=exit.x;tz=exit.z;via=exit.name}""")
patch('const u=fleet.units[fleet.route],a=u.x-p.x,b=u.z-p.z', '''const u=fleet.units[fleet.route]
 const exit=u.z>=6.6?warehouseExit82(p):null
 const target=exit||u,a=target.x-p.x,b=target.z-p.z''')
patch("place=types[fleet.route]+' · '", "place=(exit?.name||types[fleet.route])+' · '")
patch('new T.Vector3(u.x,1.53,u.z).project(cam)', 'new T.Vector3(target.x,1.53,target.z).project(cam)')
patch('pin.textContent=types[fleet.route]', 'pin.textContent=exit?.name||types[fleet.route]')
patch('const wood=',Path('team-bins82').read_text()+'\nconst wood=')
patch('box(a,y+.14,z,1.05,.105,1.67,0x94643f)', '''const crewStorage=k===1&&teamStorage82.has(n)
 if(!crewStorage)box(a,y+.14,z,1.05,.105,1.67,0x94643f)''')
patch('for(let l=0;l<layers;l++)for(let t of [-1,1]){', 'if(crewStorage)continue\n for(let l=0;l<layers;l++)for(let t of [-1,1]){')
patch('<button id="order">','<p id="teamStats82" aria-live="polite"></p><button id="order">')
patch('function settings(){clear();save();', 'function settings(){clear();showTeamStats82();save();')
patch('let prevFrame=""',Path('team82').read_text()+'\nlet prevFrame="",teamElapsed82=0')
patch(' const p=player\n const stamp=', """ const p=player
 teamElapsed82+=dt
 const teamFrame=teamElapsed82>=.04
 const teamVisible=teamFrame&&stepTeam82(teamElapsed82)
 if(teamFrame)teamElapsed82=0
 const stamp=""")
patch('if(dirty81||pumpQueued','if(teamVisible||dirty81||pumpQueued')
patch('size();mode();job();walk(0);','size();mode();job();stepTeam82(0);walk(0);')
patch("units:parking82.map(slot=>({...slot,h:0,reach:0,load:-1}))", "units:parking82.map(reserveUnit82)")
patch("for(let i=0;i<3;i++)rigs.push(buildTruck(i))", "for(const slot of parking82)rigs.push(buildTruck(slot.type))")
patch("for(let i=0;i<3;i++)if(i!==id)", "for(let i=0;i<fleet.units.length;i++)if(i!==id)")
patch("(fleet.route+1)%3", "(fleet.route+1)%fleet.units.length")
patch("g.fillText(types[i],256,66,490)", "g.fillText(types[slot.type],256,66,490)")
patch("parking82.forEach((slot,i)=>{", "parking82.forEach(slot=>{")
patch("for(const side of [-1,1])box(x+side*1.04,.023,11.4,.045,.008,5.7,0xffc354)", """const bayCenter=z+(slot.yaw===Math.PI?1.05:-1.05)
 for(const side of [-1,1])box(x+side*1.04,.023,bayCenter,.045,.008,3.15,0xffc354)""")
patch("box(x,.024,14.24,2.08,.01,.05,0x37e6c3)", "box(x,.024,bayCenter+1.57,2.08,.01,.05,0x37e6c3)")
patch("plane(1.93,.4,map,x,.034,z-2.45", "plane(1.93,.4,map,x,.034,bayCenter-1.6")
patch("types[near]", "types[vehicleType82(near)]")
patch("types[fleet.route]", "types[vehicleType82(fleet.route)]")
patch("const u=unit(),i=fleet.driver,near=nearest81()", "const u=unit(),i=vehicleType82(fleet.driver),near=nearest81()")
patch("const p=player,u=unit(),i=fleet.driver", "const p=player,u=unit(),i=fleet.driver,type=vehicleType82(i)")
patch("(i===0?.149:.045)", "(type===0?.149:.045)")
patch("[1.86,3.88,2.46][i]", "[1.86,3.88,2.46][type]")
patch("max*(i===0?1:-1)", "max*(type===0?1:-1)")
patch("const m=rigs[i],active=i===fleet.driver", "const m=rigs[i],type=vehicleType82(i),active=i===fleet.driver")
patch("m.tiller.rotation.set((i?.65:.48)+(active?lever*(i===0?.24:.67):0)", "m.tiller.rotation.set((type?.65:.48)+(active?lever*(type===0?.24:.67):0)")
patch("reachGrip82(hand,u,i,active)", "reachGrip82(hand,u,type,active)")
patch("h=8){", "h=roofHeight82){")
patch("box(x,4,-44.49,.14,8,", "box(x,roofHeight82/2,-44.49,.14,roofHeight82,")
patch("box(x,5,14.55,.14,6,", "box(x,(roofHeight82+4)/2,14.55,.14,roofHeight82-4,")
patch("box(0,7.64,z,", "box(0,roofHeight82-.86,z,")
patch("box(x,7.92,z,", "box(x,roofHeight82-.58,z,")
patch("box(x,8.17,-15,", "box(x,roofHeight82-.33,-15,")
patch("box(x,7.31,z,", "box(x,roofHeight82-1.19,z,")
patch("box(x,7.23,z,", "box(x,roofHeight82-1.27,z,")
patch("roof.position.set(0,8.5,-15)", "roof.position.set(0,roofHeight82,-15)")
patch("box(a+l*.57,3.06,-j*2,.105,6.12", "box(a+l*.57,rackHeight82/2,-j*2,.105,rackHeight82")
patch("box(a,1.9,-j*2", "box(a,shelfY82(1),-j*2")
patch("box(a,4.7,-j*2", "box(a,shelfY82(3),-j*2")
patch("const y=.16+1.49*k", "const y=shelfY82(k)")
patch("cam.position.set(p.x,6.88,p.z)", "cam.position.set(p.x,roofHeight82+2,p.z)")
patch("(top?15:deep?", "(top?26:deep?")
patch("stack?4.62:.18", "stack?stackerLift82:.18")
patch("const base=joint(root,0,0,-1.04),carriage=joint(base,0,0,0)", """const base=joint(root,0,0,-1.04),carriage=joint(base,0,0,0)
 const mastStages=[]
 if(i===2)for(let stage=0;stage<2;stage++){
  const group=joint(base,0,0,0)
  for(const s of [-1,1])part(group,s*(.36-stage*.047),1.58,-.060-stage*.070,.070,3.16,.071,steel)
  part(group,0,3.1,-.060-stage*.070,.70-stage*.09,.075,.075,steel)
  mastStages.push(group)
 }""")
patch("return {root,carriage,wheels,tiller,hands}", "return {root,carriage,wheels,tiller,hands,mastStages}")
patch("m.carriage.position.set(0,u.h,-u.reach)", "liftRig82(m,u.h,u.reach)")
patch("function render81(dt){", Path('lift82').read_text()+"\nfunction render81(dt){")
patch('<p id="teamStats82" aria-live="polite"></p>', '<p id="teamStats82" aria-live="polite"></p><p id="fleetStats82"></p>')
patch("const stack=fleet.driver===2,manual=fleet.driver===0", "const type=vehicleType82(fleet.driver),stack=type===2,manual=type===0")
patch("return index===0?offset81", "return vehicleType82(index)===0?offset81")
patch("id===0?-.60:0", "vehicleType82(id)===0?-.60:0")
patch("id===2?.56:.4", "vehicleType82(id)===2?.56:.4")
start=s.index('function walkBlock(x,z){')
end=s.index('function nearest81(){',start)
s=s[:start]+Path('motion82').read_text()+'\n'+s[end:]
patch('if(fits81({...u,yaw},i))', 'if(fits81({...u,yaw},i,u))')
patch('if(fits81({...u,reach},fleet.driver))', 'if(fits81({...u,reach},fleet.driver,u))')
start=s.index(' const n=Math.max(1,Math.ceil(Math.abs(velocity*dt)/.035))')
end=s.index(' const operator=operator82(u,i)',start)
s=s[:start]+""" const along=velocity*dt,lateral=locked?0:side*dt*.38
 const n=Math.max(1,Math.ceil(Math.hypot(along,lateral)/.035))
 for(let j=0;j<n;j++){
  const options=[[along/n,lateral/n]]
  if(along&&lateral)options.push([along/n,0],[0,lateral/n])
  const next=options.map(([forward,shift])=>offset81(u,forward,shift))
   .find(candidate=>fits81({...u,...candidate},i,u))
  if(!next){velocity=0;break}
  Object.assign(u,next)
 }
"""+s[end:]
patch("let prevFrame=\"\",teamElapsed82=0",Path('equipment-markers82').read_text()+'\nlet prevFrame="",teamElapsed82=0')
patch(" cam.updateMatrixWorld()\n el('ui')", " cam.updateMatrixWorld()\n showEquipment82()\n el('ui')")
patch("pin.hidden=point.z>1||point.z<0||", "pin.hidden=!exit||point.z>1||point.z<-1||")
patch("'Техника · F'", "fleet.route>=0?'Следующая · F':'Найти технику · F'")
start=s.index('const floor=texture(512,512')
end=s.index('const oldPitch82=',start)
s=s[:start]+Path('visual82').read_text()+"""
const floor=texture(512,512,paintConcrete82)
// Starting seed of stock geometry from the original build.
seed=217287552
"""+s[end:]
patch('scene.background=new T.Color(0xbfd1db)','''renderer.toneMapping=T.ACESFilmicToneMapping
renderer.toneMappingExposure=1.08
scene.background=new T.Color(0xa6bac4)''')
patch('new T.FogExp2(0xc3d4df,.018)','new T.FogExp2(0xa6bac4,.013)')
patch('new T.DirectionalLight(0xfff1d8,1.5)','new T.DirectionalLight(0xffedd6,1.52)')
patch('new T.HemisphereLight(0xe2f2ff,0xaaa196,2.04)','new T.HemisphereLight(0xdff4ff,0x9a8d7a,1.45)')
patch('box(x,h/2,z,w,h,d,0x90a7b6)','box(x,h/2,z,w,h,d,0x9eafb5)')
patch('box(x,2,14.09,4,4,.14,0xcad3d6)','box(x,2,14.09,4,4,.14,0xa9b8ba)')
patch('flush()\nconst roof=', 'warehouseDetails82()\nflush()\nconst roof=')
patch('for(let i=0;i<8;i++)label(615+i,(i-3.5)*5,4.94,13.98,2,1,Math.PI)\n','')
patch(" label(s<0?623:624,s*10,3.3,6.2,7,1.25,Math.PI)\n","")
patch(" label(600+i,x,4.64,end,2.18,1,ang)",
""" box(x,4.64,end+(end?.10:-.10),2.74,1.03,.15,0x203c4a)
 label(600+i,x,4.64,end+(end?-.005:.005),2.55,.88,ang)
 label(600+i,x,4.64,end+(end?.19:-.19),2.55,.88,ang+Math.PI)""")
patch("const navy=0x153a5a,orange=0xf07924,steel=0x56758a,gold=0xffbd39",
      "const navy=0x1e4558,orange=0xe88a35,steel=0x607a86,gold=0xffc45a")
patch("'СКЛАД','ВОРОТА'][n-623]", "'СКЛАД','ВОРОТА','01','02','03','04'][n-623]")
patch("if(!k)label(n,a-side*.642,1.65,z,.83,.249,-side*Math.PI/2)",
"""const header=shelfY82(k+1)-.10
 box(a-side*.641,header,z,.055,.22,1.34,0x263e49)
 label(n,a-side*.675,header,z-side*.15,.90,.189,-side*Math.PI/2)
 label(627+k,a-side*.675,header,z+side*.48,.30,.189,-side*Math.PI/2)""")
patch("for(let k=0;k<4;k++){\n const y=shelfY82(k)", """box(a-side*.56,shelfY82(4),-20,.17,.13,40,orange)
 for(let k=0;k<4;k++){
 const y=shelfY82(k)""")
patch("y:1.58,t}","y:shelfY82(1)+.20,t}")
patch('const hadOrder82=',Path('work-animation82').read_text()+'\nconst hadOrder82=')
patch('<p id="fleetStats82"></p>', '<p id="fleetStats82"></p><button id="audio82"></button>')
patch('let prevFrame="",teamElapsed82=0',Path('audio82').read_text()+'\nlet prevFrame="",teamElapsed82=0')
patch(' if(now-autoSave>2400){autoSave=now;save()}\n }\n requestAnimationFrame(frame)',
      ' if(now-autoSave>2400){autoSave=now;save()}\n }\n driveSound82(dt,dialog.open||scanner82.open||document.hidden)\n requestAnimationFrame(frame)')
patch("const hadOrder82=",Path('pallet-view82').read_text()+"\nconst hadOrder82=")
patch("migrateLayout82()\nconst fleet=", "migrateCrossAisles82()\nmigrateLayout82()\nconst fleet=")
patch("plane(hallWidth82,60,floor,0,0,-15", "plane(hallWidth82,hallDepth82,floor,0,0,hallCenter82")
patch("floor.repeat.set(hallWidth82/5,12)", "floor.repeat.set(hallWidth82/5,hallDepth82/5)")
patch("wall(0,-44.8,hallWidth82,.3);wall(0,14.8,hallWidth82,.3)", "wall(0,hallRear82,hallWidth82,.3);wall(0,hallFar82,hallWidth82,.3)")
patch(",-15,.35,60);wall(", ",hallCenter82,.35,hallDepth82);wall(")
patch(",6,hallWidth82/2-2.5", ",hallFront82,hallWidth82/2-2.5")
patch(",-44.49,.14,roofHeight82", ",crossZ82(-44.49),.14,roofHeight82")
patch(",14.55,.14,roofHeight82", ",crossZ82(14.55),.14,roofHeight82")
patch("for(let z=-44;z<15;z+=4)", "for(let z=hallRear82+.8;z<hallFar82;z+=4)")
patch("roof.scale.set(hallWidth82,.15,60);roof.position.set(0,roofHeight82,-15)", "roof.scale.set(hallWidth82,.15,hallDepth82);roof.position.set(0,roofHeight82,hallCenter82)")
patch("roofHeight82-.33,-15,.12,.17,60", "roofHeight82-.33,hallCenter82,.12,.17,hallDepth82")
patch("for(let z of [1,4.8,-41])", "for(const z of [1,4.8,-41].map(crossZ82))")
patch("box(x,2.2,14.28", "box(x,2.2,crossZ82(14.28)")
patch("box(x,2,14.09", "box(x,2,crossZ82(14.09)")
patch("k*.28,14,", "k*.28,crossZ82(14),")
patch(".01,11,.08", ".01,crossZ82(11),.08")
patch(".5,13.66,.16", ".5,crossZ82(13.66),.16")
patch("z:8.25,yaw:Math.PI","z:crossZ82(8.25),yaw:Math.PI")
patch("z:3.95,yaw:0,pitch:-.08,step:0", "z:crossZ82(3.95),yaw:0,pitch:-.08,step:0")
patch("u.z>=6.6?warehouseExit82(p)", "u.z>=crossZ82(6.6)?warehouseExit82(p)")
patch("p.z>6?'Экспедиция'", "p.z>hallFront82?'Экспедиция'")
patch("p.z>5.7){tx=0;tz=p.z>7.2?7:4.7", "p.z>crossZ82(5.7)){tx=0;tz=p.z>crossZ82(7.2)?crossZ82(7):crossZ82(4.7)")
patch("?-42:2", "?crossZ82(-42):crossZ82(2)")
patch("roofHeight82-1.19,z,", "roofHeight82-1.19,crossZ82(z),")
patch("roofHeight82-1.27,z,", "roofHeight82-1.27,crossZ82(z),")
patch('<div id="rail">', '<div id="rail"><button id="openTerminal82" aria-label="Открыть ТСД" aria-keyshortcuts="P" title="Открыть ТСД · P"><i class="terminalIcon82" aria-hidden="true"></i>ТСД</button>')
patch('<dialog id="scanner"></dialog>', '<dialog id="scanner"></dialog>'+Path('terminal82.html').read_text())
patch('</style>',Path('terminal82.css').read_text()+'</style>')
patch('el(\'go\').onclick=()=>dialog.close()',Path('terminal82').read_text()+"\nel('go').onclick=()=>dialog.close()")
patch('if(dialog.open||scanner82.open)return','if(dialog.open||scanner82.open||el(\'terminal82\').open)return')
patch('if(!dialog.open&&!scanner82.open&&!document.hidden)','if(!dialog.open&&!scanner82.open&&!terminal82.open&&!document.hidden)')
patch('driveSound82(dt,dialog.open||scanner82.open||document.hidden)','driveSound82(dt,dialog.open||scanner82.open||terminal82.open||document.hidden)')
patch('for(const popup of [dialog,scanner82])','for(const popup of [dialog,scanner82,el(\'terminal82\')])')
patch("if(e.code==='KeyM')settings()", "if(e.code==='KeyM')settings()\n if(e.code==='KeyP')openTerminal82()")
patch("el('order').textContent='ТСД · Новый заказ'", "el('order').textContent='ТСД · Новый заказ'\n  if(el('terminal82').open)refreshTerminal82()")
patch('const floor=texture(512,512,paintConcrete82)',Path('materials82').read_text()+'\nconst floor=texture(1024,1024,paintConcrete82)')
patch('plane(hallWidth82,hallDepth82,floor,0,0,hallCenter82,0,-Math.PI/2)',"""const floorMesh82=plane(hallWidth82,hallDepth82,floor,0,0,hallCenter82,0,-Math.PI/2)
floorMesh82.material.dispose()
floorMesh82.material=new T.MeshStandardMaterial({map:floor,bumpMap:floor,bumpScale:.018,roughness:.89})
""")
patch("const m=new T.InstancedMesh(cube,material,batch.length)", """const geometry=cube.clone()
 const surfaces=new Float32Array(batch.length)
 geometry.setAttribute('surface82',new T.InstancedBufferAttribute(surfaces,1))
 const m=new T.InstancedMesh(geometry,rackSurface82,batch.length)""")
patch("m.setMatrixAt(i,temp.matrix);m.setColorAt(i,new T.Color(c))","m.setMatrixAt(i,temp.matrix);m.setColorAt(i,new T.Color(c));surfaces[i]=surfaceType82(c)")
patch("new T.MeshLambertMaterial({color:col})", "new T.MeshLambertMaterial({color:col,map:surfaceMaps82[surfaceType82(col)]})")
patch("const stackMaterial82=new T.MeshLambertMaterial()", "const stackMaterial82=new T.MeshLambertMaterial({map:surfaceMaps82[3]})")
patch(";box(a-side*.54,b,c+.18,.012,.043,.15,navy)", "")
Path('world82').write_text(s)
exec(Path('b8.py').read_text().replace("'world'","'world82'").replace("8.0","8.2").replace("8.html","82solo.html").replace("80.html","82.html").replace("?3d'","?3d&v=8216'"))
