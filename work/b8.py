from pathlib import Path
s=Path('71.html').read_text()
w=Path('world').read_text().replace('CATALOG',s[s.index('const row=r'):s.index("$('#catalog').innerHTML")])
Path('8.html').write_text(w.replace('LIBRARY',Path('three.js').read_text()))
import base64,gzip
data=base64.b64encode(gzip.compress(Path('8.html').read_bytes(),mtime=0)).decode()
s=s.replace('<button id=wms>',"<button id=walk8 style='color:#ffc14e'>3D</button><button id=wms>")
s=s.replace('const [play,skip]=start.querySelectorAll',"""const world=document.createElement('button')
 world.textContent='Склад 3D · 8.0'
 world.onclick=walk8
 start.append(world)
 const [play,skip]=start.querySelectorAll""")
s=s.replace(" for(let night of [false,true])button", " for(let night of [false,true])button")
s=s.replace('rush=night&&total%3!==2;exit()})','rush=night&&total%3!==2;exit()})\n button("Склад 3D · свободный обход",walk8)')
s=s.replace('\nstart()\n',"""
function walk8(){location.assign('?3d')}
async function start8(){
 const frame=document.createElement('iframe')
 frame.title='Склад 3D'
 frame.allow='fullscreen'
 frame.style.cssText='position:fixed;inset:0;width:100%;height:100%;border:0'
 try{
 const bytes=Uint8Array.from(atob('DATA'),c=>c.charCodeAt(0))
 const src=await new Response(new Blob([bytes]).stream().pipeThrough(new DecompressionStream('gzip'))).text()
 frame.srcdoc=src;document.querySelector('main').style.display='none';document.body.append(frame);frame.focus()
 document.title='Склад 3D · 8.0'
 }catch{
 document.body.innerHTML='<p>Для 3D нужен современный браузер с поддержкой WebGL и DecompressionStream.</p><a style="color:white" href="./">Открыть 7.1</a>'
 }
}
if(new URLSearchParams(location.search).has('3d'))start8()
else{$('#walk8').onclick=walk8;start()}
""".replace('DATA',data))
Path('80.html').write_text(s)
