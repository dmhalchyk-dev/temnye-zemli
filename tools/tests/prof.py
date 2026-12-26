import sys,json,collections
from playwright.sync_api import sync_playwright
GAME=sys.argv[1]; mode=sys.argv[2] if len(sys.argv)>2 else 'hit'
S={'name':'Т','lv':13,'exp':0,'cu':0,'dia':0,'str':20,'agi':8,'acc':10,'vit':30,'pts':0,'hp':900,'eq':{'w':'guardw7','o':'guardo7','h':'guardh7','b':'guardb7','f':'guardf7'},'own':[],'pot':4,'big':1,'q':10,'qc':0,'tal':[],'tut':3,'tutX':1,'opt':{}}
with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport={'width':390,'height':844},device_scale_factor=3)
    errs=[];pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.goto('file://'+GAME,wait_until='domcontentloaded');pg.evaluate("s=>localStorage.setItem('temnye_zemli_v5',s)",json.dumps(S));pg.reload()
    if (sys.argv[3] if len(sys.argv)>3 else '')!='city': pg.click('.nav [data-go=map]');pg.click('[data-travel='+(sys.argv[3] if len(sys.argv)>3 else 'spire')+']',force=True);pg.click('[data-mob='+(sys.argv[4] if len(sys.argv)>4 else 'stguard')+']');pg.wait_for_timeout(1500)
    if len(sys.argv)>5: pg.evaluate(sys.argv[5])
    cdp=pg.context.new_cdp_session(pg); cdp.send('Emulation.setCPUThrottlingRate',{'rate':4})
    ev=[]
    cdp.on('Tracing.dataCollected',lambda d:ev.extend(d['value']))
    done=[]
    cdp.on('Tracing.tracingComplete',lambda d:done.append(1))
    cdp.send('Tracing.start',{'categories':'devtools.timeline,disabled-by-default-devtools.timeline','transferMode':'ReportEvents'})
    pg.evaluate("()=>{window.__ft=[];let l=performance.now();const f=t=>{window.__ft.push(t-l);l=t;if(window.__ft.length<200)requestAnimationFrame(f)};requestAnimationFrame(f)}")
    if mode=='hit':
        pg.click('button[data-a=chest]');pg.click('button[data-b=head]');pg.click('#hit')
    pg.wait_for_timeout(8000)
    cdp.send('Tracing.end')
    while not done: pg.wait_for_timeout(100)
    ft=pg.evaluate("window.__ft.slice(1)");ft.sort();n=len(ft)
    agg=collections.Counter()
    for e in ev:
        if e.get('ph')=='X' and 'dur' in e: agg[e['name']]+=e['dur']/1000
    tot=sum(agg[k] for k in ['UpdateLayoutTree','Layout','PrePaint','Paint','Layerize','Commit','RasterTask','FunctionCall'])
    print(f'TOTAL {tot:.0f}')
    print(f'frames {n} med {ft[n//2]:.1f} p95 {ft[int(n*.95)]:.1f} worst {ft[-1]:.1f}')
    for k in ['FunctionCall','UpdateLayoutTree','Layout','PrePaint','Paint','PaintImage','Layerize','UpdateLayer','CompositeLayers','RasterTask','Decode Image','ParseHTML','EvaluateScript','HitTest']:
        print(f'  {k}: {agg[k]:.0f} ms')
    print(' top:',[(k,round(v)) for k,v in agg.most_common(12)])
    rt=sorted([e for e in ev if e.get('ph')=='X' and e['name']=='RunTask' and e.get('dur',0)>30000],key=lambda e:-e['dur'])
    for r in rt[:8]:
        t0,t1=r['ts'],r['ts']+r['dur'];kids=collections.Counter()
        for e in ev:
            if e.get('ph')=='X' and e.get('tid')==r.get('tid') and t0<=e['ts']<t1 and e is not r and e['name']!='RunTask':
                kids[e['name']+(':'+e['args']['data'].get('functionName','') if e['name']=='FunctionCall' and 'data' in e.get('args',{}) else '')]+=e['dur']/1000
        print(' LONG',round(r['dur']/1000),[(k,round(v)) for k,v in kids.most_common(6)])
    print(errs)
