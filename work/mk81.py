from pathlib import Path
s=Path('world').read_text().replace('8.0','8.1')
def r(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b,1)
r('</style>',"""#ride{position:absolute;right:0;bottom:68px;color:#fff;background:#116f73}
#ctrl{position:absolute;right:0;bottom:0;display:flex;gap:5px;pointer-events:auto}
#ctrl button{background:#152b40;color:white;padding:12px;touch-action:none}
#ctrl #brake{background:#a83c2e}#ctrl #up{background:#ffb845;color:#132433}
#ctrl button:active{background:#288982}
#ui.driving #where{bottom:66px}
#ui.driving #ride{bottom:62px}
#ui.driving #job{width:min(290px,48vw)}
@media(max-width:950px),(pointer:coarse){#ctrl button{padding:10px 7px;font-size:13px;min-width:36px}#ui.driving #where{bottom:117px;font-size:11px}#ui.driving #target{font-size:16px}}
@media(max-width:510px){#ctrl{display:grid;grid-template-columns:repeat(3,auto)}#ui.driving #ride{bottom:142px}#ui.driving #where{bottom:202px}#ui.driving #pad{bottom:8px}}
</style>""")
r('<button id="act">',"""<button id="ride">Техника · F</button>
<div id="ctrl" hidden><button id="left">← Q</button><button id="right">R →</button><button id="out">Вылет Y</button><button id="in">Назад H</button><button id="up">↑ T</button><button id="down">↓ G</button><button id="brake">Стоп</button></div>
<button id="act">""")
r('Свободный обход','Склад и техника')
r('Ведите пальцем или мышью по экрану для поворота.', 'Обзор — мышью без нажатия или пальцем. Щелчок по складу захватывает мышь, Esc освобождает.')
r('<button id="go">','''<p>F — найти, взять или оставить технику. W/S — ход, A/D — руль, Q/R — сдвиг. Совместите вилы с пазами и подъезжайте до упора. T — подъём, G — опускание, Y/H — вылет мачты, B — тормоз. На ручной рохле трижды зажмите и отпустите T. Для обзора по ходу нажмите V.</p><button id="fleet">Вернуть технику и поддоны на стоянку</button><button id="go">''')
r('function clear(){keys.clear()',Path('fleet81').read_text()+'''\nfunction clear(){keys.clear();held81.clear();velocity=0;stroke81=lever=0;dirty81=true''')
r("function check(){","function check(){\n if(unit())return")
r("function settings(){clear();","function settings(){document.exitPointerLock?.();clear();")
r("el('home').onclick=()=>{Object.assign", "el('home').onclick=()=>{if(unit())park81();if(unit()){dialog.close();return}fleet.route=-1;Object.assign")
r("keys.add(e.code)", """keys.add(e.code)
 if(e.code==='KeyF')handle81()
 if(e.code==='KeyV'&&unit()){player.yaw=unit().yaw;player.pitch=-.38}
 if(e.code==='Escape')clear()""")
r("screen3.onpointerdown=e=>{look=", """screen3.onclick=async e=>{if(e.pointerType==='mouse'&&!document.pointerLockElement)try{await screen3.requestPointerLock()}catch{}}
function mouseLook(dx,dy){
 if(dialog.open)return
 player.yaw-=dx*.0034
 player.pitch=clamp(player.pitch-dy*.003,-1.15,.86)
}
document.addEventListener('mousemove',e=>{if(document.pointerLockElement===screen3)mouseLook(e.movementX,e.movementY)})
screen3.onpointerdown=e=>{if(e.pointerType==='mouse')return;look=""")
r("if(!look||look[0]!==e.pointerId)return","if(e.pointerType==='mouse'){if(!document.pointerLockElement)mouseLook(e.movementX,e.movementY);return}\n if(!look||look[0]!==e.pointerId)return")
r("p.yaw+=(pressed", "if(!unit())p.yaw+=(pressed")
r("const sn=Math.sin(p.yaw),cs=Math.cos(p.yaw),speed=", "if(unit())drive81(dt,x,z)\n const sn=Math.sin(p.yaw),cs=Math.cos(p.yaw),speed=")
r(" vx+=(", " if(!unit()){\n vx+=(")
r("if(!blocked(p.x+vx*dt,p.z))","if(!walkBlock(p.x+vx*dt,p.z))")
r("if(!blocked(p.x,p.z+vz*dt))", "if(!walkBlock(p.x,p.z+vz*dt))")
r(" const v=Math.hypot(vx,vz)", " }\n render81(dt)\n const v=Math.hypot(vx,vz)")
r("const desired=p.yaw+", "const desired=unit()?unit().yaw:p.yaw+")
r("m.arm.rotation.x=-.52*k;", "m.arm.visible=!unit();m.arm.rotation.x=-.52*k;")
r("const g=goal(),pin=el('marker'),btn=el('act')", """el('ui').classList.toggle('driving',!!unit())
 ui81()
 if(unit())return
 const g=goal(),pin=el('marker'),btn=el('act')""")
r(" el('where').textContent=place", """if(fleet.route>=0){
 const u=fleet.units[fleet.route],a=u.x-p.x,b=u.z-p.z
 const dir=Math.atan2(a*cs-b*sn,-a*sn-b*cs)
 place=types[fleet.route]+' · '+'↑↗→↘↓↙←↖'[(Math.round(dir*4/Math.PI)+8)%8]+' '+Math.ceil(Math.hypot(a,b))+' м'
 const point=new T.Vector3(u.x,1.53,u.z).project(cam)
 pin.hidden=point.z>1||point.z<0||Math.abs(point.x)>.84||Math.abs(point.y)>.8
 pin.style.left=(point.x+1)*50+'%';pin.style.top=(1-point.y)*50+'%';pin.textContent=types[fleet.route]
 }
 el('where').textContent=place""")
r("if(stamp!==prevFrame", "if(dirty81||unit()||stamp!==prevFrame")
r('prevFrame=stamp','dirty81=false;prevFrame=stamp')
r('if(unit())return\n const g=goal()', 'if(unit())return\n const g=goal()')
r("fleet.route=(fleet.route+2)%3","fleet.route=(fleet.route+1)%3")
r("const keys=new Set()", "const keys=new Set()")
r('const h=1.63+back*.31+', '''const boom=p.mode===1&&unit()?Math.max(0,3.55-back):0
 const h=1.63+back*.31+boom*.69+''')
r("cam.rotation.set(p.pitch-back*.06,p.yaw", "cam.rotation.set(clamp(p.pitch-back*.06-boom*.198,-1.47,.85),p.yaw")
r("actor.visible=p.mode===1&&back>.58","actor.visible=p.mode===1&&(back>.58||!!unit())")
r("const desired=unit()?unit().yaw", "const desired=unit()?unit().yaw")
r("if(dirty81||unit()||stamp", "if(dirty81||held81.size||Math.abs(velocity)>.0001||Math.abs(wheelAngle)>.002&&unit()||stroke81>0||stamp")
r("if(e.code==='KeyV'&&unit())", "if(e.code==='KeyV'&&unit())")
r("if(e.code==='KeyF')handle81()", "if(e.code==='KeyF')handle81()")
r("el('ctrl').hidden=!u;", "el('ctrl').hidden=!u;")
r("player.yaw-=dx*.0034", "player.yaw-=dx*.0034")
r("if(dialog.open)return\n if(e.code.startsWith", "if(dialog.open)return\n dirty81=true\n if(e.code.startsWith")
r("if(!u)return\n el('out')","if(!u)return\n el('out')")
Path('world81').write_text(s)
exec(Path('b8.py').read_text().replace("'world'","'world81'").replace("8.0","8.1").replace("8.html","81solo.html").replace("80.html","81.html").replace("?3d'","?3d&v=8101'"))
