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
patch('Склад и техника</h2>','Склад и техника</h2><button id="order">ТСД · Начать отбор</button><p>Возьмите первую рохлю с пустым поддоном. У нужной ячейки оставьте рохлю клавишей F. ТСД откроется при подходе к адресу, а укладка — у поддона.</p>')
patch('function goal(){',Path('pick82').read_text()+'\nfunction goal(){')
patch('const t=tour[player.step]',"""if(picking() && pick.carry){
 const b=fleet.pallets[0]
 return {x:b.x,z:b.z,y:.75,t:{address:'Поддон 1',product:stock[pick.carry].product}}
}
const t=picking()?stock[order82[pick.stack.length]]:tour[player.step]""")
patch("el('step').textContent='ОБХОД", """if(picking()){
 el('step').textContent='ТСД · '+pick.stack.length+' / '+order82.length
 el('target').textContent=g.t.address
 el('sku').textContent=g.t.product
 return
}
el('step').textContent='ОБХОД""")
patch('player.step=(player.step', 'if(picking())return scan82()\n player.step=(player.step')
patch(":'Проверить · E'",":picking()?(pick.carry?'Уложить · E':'ТСД · E'):'Проверить · E'")
patch('if(dialog.open)return','if(dialog.open||scanner82.open)return')
patch('</style>',Path('scanner82.css').read_text()+'</style>')
patch("if(e.code==='KeyM')settings()", """if(e.code==='KeyM')settings()
 if(e.code==='KeyL')lockLook82()""")
patch("screen3.onclick=async e=>{if(e.pointerType==='mouse'&&!document.pointerLockElement)try{await screen3.requestPointerLock()}catch{}}", """async function lockLook82(){
 if(!document.pointerLockElement)try{await screen3.requestPointerLock()}catch{}
}""")
patch("if(document.pointerLockElement===screen3)mouseLook(e.movementX,e.movementY)", "if(document.pointerLockElement===screen3||e.target===screen3)mouseLook(e.movementX,e.movementY)")
patch("if(e.pointerType==='mouse'){if(!document.pointerLockElement)mouseLook(e.movementX,e.movementY);return}", "if(e.pointerType==='mouse')return")
patch('Обзор — мышью без нажатия или пальцем. ', 'На телефоне вращайте камеру пальцем. ')
patch("Щелчок по складу захватывает мышь, Esc освобождает.", "Мышь вращает камеру без нажатия. L захватывает курсор, Esc освобождает.")
patch("el('where').textContent=place\n}", "el('where').textContent=place\n autoPick82()\n}")
patch("if(unit())return\n const g=goal()", """if(unit()){
  if(picking()){
   const g=goal(),d=dist81(p,g)
   const angle=Math.atan2(g.x-p.x,-(g.z-p.z))+p.yaw
   const arrow='↑↗→↘↓↙←↖'[(Math.round(angle*4/Math.PI)%8+8)%8]
   el('where').textContent=g.t.address+' · '+(d<3?'Остановитесь и оставьте рохлю · F':arrow+' '+Math.ceil(d)+' м')
  }
  return
 }
 const g=goal()""")
patch('if(!dialog.open&&!document.hidden)','if(!dialog.open&&!scanner82.open&&!document.hidden)')
patch('Object.assign(fleet,depot());','Object.assign(fleet,depot());weigh82();')
patch('function handle81(){','function handle81(){\n if(pick.carry)return notify81("Сначала уложите коробку")')
Path('world82').write_text(s)
exec(Path('b8.py').read_text().replace("'world'","'world82'").replace("8.0","8.2").replace("8.html","82solo.html").replace("80.html","82.html").replace("?3d'","?3d&v=8202'"))
