"""Warehouse: same-origin web server. Put behind HTTPS for Internet use."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from http.cookies import SimpleCookie
from pathlib import Path
import json,sqlite3,secrets,hashlib,hmac,os,time,re,random,threading
root=Path(__file__).resolve().parent
db=sqlite3.connect(os.getenv('SKLAD_DB','warehouse.db'),check_same_thread=False)
lock=threading.Lock()
db.executescript("""
create table if not exists users(name text primary key,salt blob,digest blob,state text,points integer default 0);
create table if not exists sessions(id text primary key,name text,expires integer);
create table if not exists messages(name text,msg text);
create table if not exists mission(data text);
""")
def job(n):
 return dict(number=n,targets={str(i):3 for i in random.sample(range(160),4)},counts={})
world=json.loads(db.execute('select data from mission').fetchone()[0]) if db.execute('select count(*) from mission').fetchone()[0] else dict(stock=[20]*160,job=job(1))
peers={}
def save():
 db.execute('delete from mission')
 db.execute('insert into mission values(?)',(json.dumps(world),))
def chat(name,msg):
 db.execute('insert into messages values(?,?)',(name,msg[:180]))
 db.execute('delete from messages where rowid not in (select rowid from messages order by rowid desc limit 40)')
def api(p,cookie):
 now=int(time.time())
 op=p['op']
 if op in ('join','login'):
  name=p['name'].strip()
  pw=p['pw']
  if not re.fullmatch(r'[\w-]{2,20}',name) or not 8<=len(pw)<=128:return dict(error='Имя 2–20 знаков, пароль 8–128 знаков')
  row=db.execute('select salt,digest,state from users where name=?',(name,)).fetchone()
  salt=row[0] if row else secrets.token_bytes(16)
  digest=hashlib.scrypt(pw.encode(),salt=salt,n=16384,r=8,p=1)
  if op=='join':
   if row:return dict(error='Имя занято')
   db.execute('insert into users(name,salt,digest) values(?,?,?)',(name,salt,digest))
  elif not row or not hmac.compare_digest(row[1],digest):return dict(error='Проверьте имя и пароль')
  sid=secrets.token_urlsafe(32)
  db.execute('delete from sessions where expires<? or name=?',(now,name))
  db.execute('insert into sessions values(?,?,?)',(sid,name,now+604800))
  return dict(sid=sid,name=name,state=row[2] if row else None)
 row=db.execute('select name from sessions where id=? and expires>?',(cookie,now)).fetchone()
 if not row:return dict(error='Войдите в профиль')
 name=row[0]
 admin=name==os.getenv('SKLAD_ADMIN')
 if op=='logout':
  db.execute('delete from sessions where id=?',(cookie,));peers.pop(name,None);return dict(ok=True)
 if op=='state':return dict(name=name,state=db.execute('select state from users where name=?',(name,)).fetchone()[0])
 if op=='save':
  state=p['state']
  if isinstance(state,str) and len(state)<80000 and len(json.loads(state)['items'])==6:db.execute('update users set state=? where name=?',(state,name))
  return dict(ok=True)
 if op=='chat':chat(name,str(p['msg']))
 if op=='sync':
  peers[name]=[max(0,min(9,int(p['x']))),max(0,min(9,int(p['y']))),now]
 if op=='admin' and admin:
  if p['action']=='restock':world['stock']=[20]*160
  elif p['action']=='clear':db.execute('delete from messages')
  else:world['job']=job(world['job']['number']+1)
  save()
 if op=='pick':
  i=int(p['i']);j=world['job'];k=str(i)
  if not j['targets'].get(k) or j['number']!=p['num']:return dict(error='Эта позиция уже закрыта')
  if peers.get(name,[])[:2]!=[i//16,1+(i%16)//2]:return dict(error='Подойдите к ячейке и дождитесь синхронизации')
  if world['stock'][i]<=0:world['stock'][i]=10
  world['stock'][i]-=1
  j['targets'][k]-=1;j['counts'][name]=j['counts'].get(name,0)+1
  db.execute('update users set points=points+1 where name=?',(name,))
  if not sum(j['targets'].values()):
   chat('WMS','Заказ №%s собран · '%j['number']+', '.join('%s × %s'%v for v in j['counts'].items()))
   world['job']=job(j['number']+1)
  save()
 return dict(**world,name=name,admin=admin,peers={k:v[:2] for k,v in peers.items() if now-v[2]<5 and k!=name},chat=db.execute('select * from messages order by rowid desc limit 12').fetchall(),rank=db.execute('select name,points from users order by points desc limit 15').fetchall())
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  path=self.path.split('?')[0]
  if path not in ('/','/index.html','/sklad.zip'):return self.send_error(404)
  archive=path.endswith('.zip')
  f=root/('sklad.zip' if archive else 'index.html')
  if not f.exists():return self.send_error(404)
  self.reply(f.read_bytes(),'application/zip' if archive else 'text/html; charset=utf-8')
 def reply(self,data,kind,sid=None):
  self.send_response(200);self.send_header('Content-Type',kind);self.send_header('Content-Length',str(len(data)));self.send_header('Cache-Control','no-store')
  if sid:self.send_header('Set-Cookie','sklad_session='+sid+'; HttpOnly; SameSite=Lax; Path=/; Max-Age=604800'+('; Secure' if os.getenv('SKLAD_TLS') else ''))
  self.end_headers();self.wfile.write(data)
 def do_POST(self):
  if self.path!='/api' or self.headers.get_content_type()!='application/json':return self.send_error(400)
  try:
   n=int(self.headers['Content-Length'])
   if not 0<n<120000:return self.send_error(400)
   p=json.loads(self.rfile.read(n))
   cookie=SimpleCookie(self.headers.get('Cookie',''))
   with lock,db:res=api(p,cookie['sklad_session'].value if 'sklad_session' in cookie else '')
  except (KeyError,IndexError,TypeError,ValueError,AttributeError):res=dict(error='Неверные данные')
  sid=res.pop("sid",None);self.reply(json.dumps(res).encode(),"application/json",sid)
if __name__=='__main__':
 ThreadingHTTPServer((os.getenv('BIND','127.0.0.1'),int(os.getenv('PORT','3000'))),Handler).serve_forever()
