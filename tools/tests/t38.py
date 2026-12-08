import os,sys
GAME=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__),'..','..','index.html'))
from playwright.sync_api import sync_playwright
import json
S={'name':'Т','lv':13,'exp':0,'cu':0,'dia':0,'str':20,'agi':8,'acc':10,'vit':30,'pts':0,'hp':900,'eq':{'w':'guardw7','o':'guardo7','h':'guardh7','b':'guardb7','f':'guardf7'},'own':[],'pot':4,'big':1,'q':10,'qc':0,'tal':[],'tut':3,'tutX':1,'opt':{}}
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=3)
    cdp=pg.context.new_cdp_session(pg)
    pg.goto('file://'+GAME,wait_until='domcontentloaded');pg.evaluate("s=>localStorage.setItem('temnye_zemli_v5',s)",json.dumps(S));pg.reload()
    pg.click('.nav [data-go=map]');pg.click('[data-travel=spire]');pg.click('[data-mob=stguard]');pg.wait_for_timeout(1500)
    for rate in [1,4,6]:
        cdp.send('Emulation.setCPUThrottlingRate',{'rate':rate})
        pg.evaluate("()=>{window.__ft=[];let l=performance.now();const f=t=>{window.__ft.push(t-l);l=t;if(window.__ft.length<240)requestAnimationFrame(f)};requestAnimationFrame(f)}")
        pg.click('button[data-a=chest]');pg.click('button[data-b=head]');pg.click('#hit')
        pg.wait_for_timeout(3000*rate)
        ft=pg.evaluate("window.__ft.slice(1)");ft.sort()
        n=len(ft);print(f'замедление x{rate}: кадров {n}, медиана {ft[n//2]:.1f} мс, 95% {ft[int(n*.95)]:.1f} мс, худший {ft[-1]:.1f} мс')
        pg.wait_for_function("()=>document.querySelector('.over')||!document.querySelector('.zb button').disabled",timeout=60000)
    # без контура-фильтра для сравнения
    cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    pg.evaluate("()=>document.querySelectorAll('svg.rig g[filter]').forEach(g=>g.removeAttribute('filter'))")
    pg.evaluate("()=>{window.__ft=[];let l=performance.now();const f=t=>{window.__ft.push(t-l);l=t;if(window.__ft.length<240)requestAnimationFrame(f)};requestAnimationFrame(f)}")
    pg.click('button[data-a=chest]');pg.click('button[data-b=head]');pg.click('#hit');pg.wait_for_timeout(12000)
    ft=pg.evaluate("window.__ft.slice(1)");ft.sort();n=len(ft);print(f'x4 без фильтра контура: медиана {ft[n//2]:.1f} мс, 95% {ft[int(n*.95)]:.1f} мс')
