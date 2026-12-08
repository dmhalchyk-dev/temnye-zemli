import os,sys
GAME=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__),'..','..','index.html'))
from playwright.sync_api import sync_playwright
import json
def fightloop(pg,maxn=60):
    for i in range(maxn):
        if pg.query_selector('#done') or pg.query_selector('#dgnext') or pg.query_selector('#dgquit'): return True
        pg.click('button[data-a=head]'); pg.click('button[data-b=chest]')
        pg.click('#skill' if pg.is_enabled('#skill') else '#hit'); pg.wait_for_timeout(120)
        pg.wait_for_function("()=>document.querySelector('.over')||!document.querySelector('.zb button').disabled",timeout=25000)
    return False
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':390,'height':844})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+GAME,wait_until='domcontentloaded')
    S={'name':'Тест','lv':5,'exp':0,'cu':300000,'dia':2,'str':10,'agi':8,'acc':10,'vit':12,'pts':0,'hp':300,'eq':{'w':'berserkw3','o':None,'h':'berserkh3','b':'berserkb3','f':'f3','a':'a2'},'own':['berserkw3','berserkh3','berserkb3','f3','a2','guardw1'],'pot':10,'big':1,'q':0,'qc':0,'tal':[]}
    pg.evaluate("s=>{localStorage.clear();localStorage.setItem('temnye_zemli_v5',s)}",json.dumps(S)); pg.reload()
    pg.screenshot(path='/tmp/v3_city.png',full_page=True)
    # колесо
    pg.click('#spin'); pg.wait_for_selector('.whpop',timeout=15000); print('wheel:',pg.inner_text('.whpop').replace('\n',' ')); pg.click('#whok')
    # заточка
    pg.click('[data-go=shop]'); pg.click('[data-cat=up]')
    for i in range(6):
        pg.click('[data-forge=berserkw3]'); print(' forge:',pg.inner_text('.msg')[:80])
    pg.screenshot(path='/tmp/v3_forge.png',full_page=True)
    # арена
    pg.click('[data-go=city]'); pg.click('[data-go=arena]'); pg.screenshot(path='/tmp/v3_arena.png',full_page=True)
    pg.click('[data-arena="1"]'); pg.wait_for_timeout(200); pg.locator('#arena').screenshot(path='/tmp/v3_arena_fight.png')
    fightloop(pg); print('arena:',pg.inner_text('.over').replace('\n',' / ')); pg.click('#done')
    print(' after arena scr has rating:', 'Твой рейтинг' in pg.inner_text('body'))
    # подземелье
    pg.click('[data-go=map]'); pg.click('[data-travel=forest]'); pg.click('[data-dun=forest]')
    for f in range(5):
        ok=fightloop(pg); print('floor',f+1,pg.inner_text('.over h2'))
        if pg.query_selector('#dgnext'):
            pg.click('#dgnext')
            if pg.query_selector('[data-dge]'):
                pg.query_selector('[data-dge]:not([disabled])').click(); print('  event:', pg.inner_text('.card.msg')[:60]); pg.click('#dgnext')
        else: print('  ',pg.inner_text('.rew').replace('\n',' / ')); pg.click('#done'); break
    pg.click('[data-go=hero]'); pg.screenshot(path='/tmp/v3_hero.png',full_page=True)
    print(errs)
