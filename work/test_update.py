import update as u,tempfile
from pathlib import Path
root=Path(tempfile.mkdtemp())
u.state=root/'state'
u.units=root
u.src=root/'src'
u.site=root/'site'
u.program=root/'program'
u.system=lambda *args:None
new=Path('output/index.html').read_bytes()
u.check(new)
u.fetch=lambda:new
def verify(b):
 assert u.site.read_bytes()==u.public(b) and u.src.read_bytes()==b
u.verify=verify
old=Path('work/71.html').read_bytes(); u.KNOWN=[u.digest(old)]
u.pair(old)
u.action='install'
u.main()
verify(new)
u.action='rollback'
u.main()
verify(old)
def fail(b):
 if b==new:raise ValueError()
u.verify=fail
u.action='update'
try:u.main()
except ValueError:pass
else:raise Exception()
verify(old)
print('rollback OK')
