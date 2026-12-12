#!/usr/bin/python3
"""Склад — обновление двух страниц существующей установки Ubuntu."""
import fcntl, hashlib, os, re, subprocess, sys, tempfile, time
from pathlib import Path
from urllib.request import Request, urlopen

url='https://raw.githubusercontent.com/FreOnesukawav/sklad-game/main/index.html'
src=Path('/opt/sklad/index.html')
site=Path('/var/www/sklad/index.html')
state=Path('/var/lib/sklad-update')
program=Path('/usr/local/sbin/sklad-update')
units=Path('/etc/systemd/system')
def digest(b):
    return hashlib.sha256(b).hexdigest()
def public(b):
    return b.replace(b'<button id=network>',b'<button hidden id=network>')
def write(p,b,mode=0o644):
    with tempfile.NamedTemporaryFile(dir=p.parent,delete=False) as f:
        f.write(b)
        f.flush()
        os.fchmod(f.fileno(),mode)
        os.fsync(f.fileno())
    os.replace(f.name,p)
def check(b):
    if not (50000<len(b)<2000000 and b.startswith(b'<!doctype html>') and b.rstrip().endswith(b'</html>') and b.count(b'<button id=network>')==1 and 'Склад' in b.decode()):
        raise ValueError('Неверный формат игры')
def fetch():
    with urlopen(url,timeout=25) as f:
        b=f.read(2000000)
    check(b)
    return b
def verify(b):
    host=re.search(r'server_name\s+([^;\s]+)',Path('/etc/nginx/conf.d/sklad-ip.conf').read_text())[1]
    for port,expected in [(80,public(b)),(3010,b)]:
        with urlopen(Request(f'http://127.0.0.1:{port}/',headers={'Host':host}),timeout=5) as f:
            if f.read(2000000)!=expected:
                raise ValueError(f'Страница на порту {port} отличается')
def pair(b):
    write(src,b)
    write(site,public(b))
def update(rollback=False):
    marker=state/'current'
    previous=state/'previous'
    old=src.read_bytes()
    if site.read_bytes()!=public(old):
        sys.exit('Копии игры расходятся. Изменений нет.')
    if marker.exists() and marker.read_text()!=digest(old):
        sys.exit('Обнаружена ручная правка. Обновление остановлено.')
    if not marker.exists() and digest(old) not in KNOWN:
        sys.exit('Неизвестная исходная версия. Изменений нет.')
    new=previous.read_bytes() if rollback else fetch()
    if old==new:
        if not marker.exists() or action=='install':
            verify(old)
            write(marker,digest(old).encode())
        print('Игра уже актуальна',digest(old)[:10])
        return
    verify(old)
    backup=state/(str(time.time_ns())+'.html')
    write(backup,old,0o600)
    try:
        pair(new)
        verify(new)
        write(previous,old,0o600)
        write(marker,digest(new).encode())
    except BaseException:
        pair(old)
        verify(old)
        raise
    print('Установлено',digest(new)[:10],'Копия',backup)
    for p in sorted(state.glob('*.html'))[:-10]:
        p.unlink()
def system(*args):
    subprocess.run(['systemctl',*args],check=True)
def main():
    if action not in ('install','update','rollback'):
        sys.exit('install | update | rollback')
    state.mkdir(mode=0o700,exist_ok=True)
    with (state/'lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX)
        if action=='rollback':
            if not (state/'previous').exists():
                sys.exit('Нет предыдущей версии')
            system('disable','--now','sklad-update.timer')
        update(action=='rollback')
        if action!='install':
            return
        write(program,Path(__file__).read_bytes(),0o755)
        write(units/'sklad-update.service',b"""[Unit]
Description=Sklad HTML update
After=network-online.target nginx.service sklad.service
[Service]
Type=oneshot
ExecStart=/usr/bin/python3 -I /usr/local/sbin/sklad-update update
ProtectSystem=strict
ReadWritePaths=/var/lib/sklad-update /opt/sklad /var/www/sklad
PrivateTmp=yes
ProtectHome=yes
NoNewPrivileges=yes
""")
        write(units/'sklad-update.timer',b"""[Unit]
Description=Check Sklad every 5 minutes
[Timer]
OnActiveSec=5min
OnUnitActiveSec=5min
AccuracySec=10s
[Install]
WantedBy=timers.target
""")
        system('daemon-reload')
        system('enable','--now','sklad-update.timer')
        system('is-active','sklad-update.timer')
        print('Автообновление включено')
KNOWN = ['f43df73fdaade3ed27623862db0519ae822816f7c8803abbe712a3ab04f5b301', '2164324ba61a4afb2f3f4110510c78d253d98a9c094360f92af46454566ef680', 'ea78569f29ad8d25e3546165148ffe0c7d78598824462abdd1ac7f6060f90f47', '0842444720c56f991644e4c694241078e3367e8eb0f1e680e97dd0a2b6ca6e66', '4c8c3069ea4a8c1d4d7640605e371ffb45a961d58ed778b42d84414a55860409', '0a224215c3e9393fcc5ffa1b14d33ce53ea7eb6981a804df404ac83af0df83a2', 'ad00627c3bb299b08c4a66c79d2a3b6b2574cdf87453fc2bf0c18b717ad84d43']
if __name__=='__main__':
    action=sys.argv[1] if len(sys.argv)==2 else 'update'
    main()
