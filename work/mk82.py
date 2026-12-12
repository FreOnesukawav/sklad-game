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
 const layers=!k&&order82.includes(n)?Math.max(2,naturalLayers):naturalLayers,h=''')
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
 el('target').textContent=g?g.t.address:'Заказ сдан'
 el('sku').textContent=g?g.t.product:'Ворота 5'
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
Path('world82').write_text(s)
exec(Path('b8.py').read_text().replace("'world'","'world82'").replace("8.0","8.2").replace("8.html","82solo.html").replace("80.html","82.html").replace("?3d'","?3d&v=8207'"))
