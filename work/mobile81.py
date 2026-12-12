from playwright.sync_api import sync_playwright
pw=sync_playwright().start()
b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox','--enable-unsafe-swiftshader'])
p=b.new_page(is_mobile=True,has_touch=True,viewport={'width':740,'height':360})
p.on('pageerror',lambda e:print('ERROR',e.stack))
p.route('http://localhost:3000/**',lambda r:r.fulfill(path='81.html',content_type='text/html'))
p.goto('http://localhost:3000/')
p.locator('#launch62 button').last.tap()
p.frame_locator('iframe').locator('#act').wait_for()
f=p.frames[-1]
f.locator('#menu').tap()
f.locator('#fleet').tap()
f.locator('#ride').tap()
print(f.evaluate('[fleet.driver,unit().z]'))
p.screenshot(path='touch81.jpg')
print(f.evaluate("""()=>{
const sim=(code,n,z=0)=>{keys.add(code);for(let j=0;j<n;j++)drive81(.02,0,z);keys.clear()}
sim('KeyR',25);sim('KeyW',150,-1)
for(let i=0;i<3;i++){sim('KeyT',30);sim('pause',30)}
sim('KeyS',20,1);sim('KeyB',40)
sim('KeyR',370)
sim('KeyW',320,-1);sim('KeyB',30)
save();return [unit(),fleet.pallets[0]]}"""))
p.reload()
p.frame_locator('iframe').locator('#ctrl').wait_for()
print('saved',p.frames[-1].evaluate('[fleet.driver,unit().load,unit().z]'))
