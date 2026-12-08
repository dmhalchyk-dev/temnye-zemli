import os,sys
GAME=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__),'..','..','index.html'))
from playwright.sync_api import sync_playwright
import json
VP=[('small',360,640),('phone',390,844),('land',844,390)]
S={'name':'Тестер','lv':9,'exp':100,'cu':300000,'dia':3,'str':12,'agi':8,'acc':10,'vit':15,'pts':2,'hp':200,'eq':{'w':'guardw5','o':'guardo5','h':'guardh5','b':'guardb5','f':'guardf5','a':'a3'},'own':['guardw5','guardo5','guardh5','guardb5','guardf5','a3','roguew4','berserkh3'],'pot':4,'big':1,'q':5,'qc':2,'tal':[],'tut':3,'tutX':1,'opt':{}}
with sync_playwright() as p:
    b=p.chromium.launch(); res=[]
    for name,w,h in VP:
        pg=b.new_page(viewport={'width':w,'height':h}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        pg.goto('file://'+GAME,wait_until='domcontentloaded'); pg.evaluate("s=>localStorage.setItem('temnye_zemli_v5',s)",json.dumps(S)); pg.reload(); pg.wait_for_timeout(300)
        for scr in ['city','map','quests','bag','shop','hero','arena']:
            sel=f'.nav [data-go={scr}]' if pg.query_selector(f'.nav [data-go={scr}]') else f'[data-go={scr}]'
            if not pg.query_selector(sel): pg.click('.nav [data-go=city]')
            pg.click(sel); pg.wait_for_timeout(250)
            ov=pg.evaluate("()=>{const d=document.documentElement;const bad=[...document.querySelectorAll('.wrap *')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&(r.right>innerWidth+1)}).slice(0,3).map(e=>e.className||e.tagName);return {hscroll:d.scrollWidth>d.clientWidth,bad}}")
            pg.screenshot(path=f'/tmp/pt_{name}_{scr}.png')
            res.append((name,scr,ov))
        # бой
        pg.click('.nav [data-go=map]'); pg.click('[data-travel=forest]',force=True); pg.click('[data-mob=wolf]'); pg.wait_for_timeout(1200)
        ov=pg.evaluate("()=>{const d=document.documentElement;return {hscroll:d.scrollWidth>d.clientWidth,hit_visible:(()=>{const r=document.querySelector('#hit').getBoundingClientRect();return r.bottom<=innerHeight})(),zones_visible:(()=>{const r=document.querySelector('.zb').getBoundingClientRect();return r.top<innerHeight})()}}")
        pg.screenshot(path=f'/tmp/pt_{name}_fight.png'); res.append((name,'fight',ov))
        res.append((name,'errors',errs)); pg.close()
    for r in res: print(*r)
