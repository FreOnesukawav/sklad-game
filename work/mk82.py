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
patch('function goal(){',Path('pick82').read_text()+'\nfunction goal(){')
patch('const t=tour[player.step]',"""if(picking() && pick.carry){
 const b=fleet.pallets[0]
 return {x:b.x,z:b.z,y:.75,t:{address:'Поддон 1',product:stock[pick.carry].product}}
}
const t=picking()?stock[order82[pick.stack.length]]:null""")
start=s.index('function job(){')
end=s.index('const dialog=',start)
s=s[:start]+"""function job(){
 const g=goal()
 el('step').textContent='ТСД · '+pick.stack.length+' / '+order82.length
 el('target').textContent=g?g.t.address:'Заказ собран'
 el('sku').textContent=g?g.t.product:'Поддон можно перевозить'
}
function check(){
 if(unit()||el('act').disabled)return
 if(picking())scan82()
 else finish82()
}
"""+s[end:]
patch(":'Проверить · E'",":(pick.carry!==null?'Уложить · E':'ТСД · E')")
patch("btn.textContent='Новый обход'","btn.textContent='Итоги заказа'")
patch('if(dialog.open)return','if(dialog.open||scanner82.open)return')
patch('</style>',Path('scanner82.css').read_text()+'</style>')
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
 if(u.load>=0){u.load=-1;notify81('Поддон на полу · сдайте назад')}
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
 place=distance<3?'Остановитесь и оставьте рохлю · F':g.t.address+' · '+arrow+' '+(via||Math.ceil(distance)+' м')
 }else place+='  ·  '+arrow+' '+(via||Math.ceil(distance)+' м')""")
patch("el('where').textContent=place\n}", "el('where').textContent=place\n if(!unit())autoPick82()\n}")
patch('if(!dialog.open&&!document.hidden)','if(!dialog.open&&!scanner82.open&&!document.hidden)')
patch('Object.assign(fleet,depot());','Object.assign(fleet,depot());weigh82();')
patch('function handle81(){','function handle81(){\n if(pick.carry)return notify81("Сначала уложите коробку")')
Path('world82').write_text(s)
exec(Path('b8.py').read_text().replace("'world'","'world82'").replace("8.0","8.2").replace("8.html","82solo.html").replace("80.html","82.html").replace("?3d'","?3d&v=8204'"))
