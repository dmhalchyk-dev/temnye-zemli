import json,sys,re,os
D=os.path.dirname(os.path.abspath(__file__))
from playwright.sync_api import sync_playwright
src=open(sys.argv[4] if len(sys.argv)>4 else os.path.join(D,'..','..','index.html')).read()
pre=open(os.path.join(D,'pre.js')).read();bot=open(os.path.join(D,'bot.js')).read()
i=src.rfind('<script>');src=src[:i+8]+(f"window.__SV={json.dumps(os.environ.get('TZ_SV'))};" if os.environ.get('TZ_SV') else '')+pre+src[i+8:]
j=src.rfind('\n}\n</script>');src=src[:j]+'\n'+bot+src[j:]
open(f"/tmp/tz_bot_game_{sys.argv[1]}_{os.environ.get('TZ_SV','base')}.html",'w').write(src)
cls=sys.argv[1];maxF=int(sys.argv[2]) if len(sys.argv)>2 else 3000
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844});errs=[]
  pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
  pg.goto(f"file:///tmp/tz_bot_game_{sys.argv[1]}_{os.environ.get('TZ_SV','base')}.html",wait_until='domcontentloaded');pg.fill('#nm','Бот');pg.click('#start');pg.wait_for_timeout(300)
  # стартовое оружие класса: через интерфейс сумки/героя
  pg.evaluate(f"()=>{{const b=document.querySelector('[data-eq={'guard' if cls=='apost' else cls}w0]');if(b)b.click()}}")
  pg.evaluate("()=>{const b=document.querySelector('#tutx');if(b)b.click()}")
  pg.evaluate(f"()=>{{const b=document.querySelector('[data-go=hero]');b&&b.click();const e=document.querySelector('[data-eq={'guard' if cls=='apost' else cls}w0]');e&&e.click();BOT('{cls}',{maxF}).then(r=>window.__R=r,e=>window.__R={{err:String(e.stack)}})}}")
  import time;t=time.time();last=None
  while True:
    time.sleep(3);R=pg.evaluate("window.__R||null")
    if R:r=R;break
    bs=pg.evaluate("window.__bs");print(round(time.time()-t),bs,flush=True)
    if time.time()-t>int(sys.argv[3] if len(sys.argv)>3 else 900):r={'err':'timeout','bs':bs};break
  r['errs']=errs
  json.dump(r,open(f"/tmp/tz_bot_{cls}{('_'+os.environ['TZ_SV']) if os.environ.get('TZ_SV') else ''}.json",'w'),ensure_ascii=False)
  print(cls,'done',r.get('final',r.get('err')),len(errs),errs[:3])
