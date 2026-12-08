import os,sys
GAME=os.path.abspath(sys.argv[1] if len(sys.argv)>1 else os.path.join(os.path.dirname(__file__),'..','..','index.html'))
from playwright.sync_api import sync_playwright
import json
src=open(GAME).read()
j=src.rfind('\n}\n</script>')
src=src[:j]+"\ntry{window.__TZ={EN,LOC,NPCS,I,ACH,Q,WB,DT,TAL,SETN:typeof SETN!=='undefined'?SETN:null,SETP:typeof SETP!=='undefined'?SETP:null,HQ}}catch(e){window.__TZE=String(e)}"+src[j:]
open('/tmp/_audit_copy.html','w').write(src)
with sync_playwright() as p:
  b=p.chromium.launch();pg=b.new_page(viewport={'width':360,'height':640});errs=[]
  pg.on('pageerror',lambda e:errs.append(str(e)))
  pg.goto('file:///tmp/_audit_copy.html',wait_until='domcontentloaded');pg.wait_for_timeout(500)
  r=pg.evaluate("""()=>{if(window.__TZE)return {err:__TZE};const {EN,LOC,NPCS,I,ACH,Q,WB,TAL,SETN,SETP}=__TZ;const out={};
   const refs=[];LOC.forEach(l=>{l.pool.forEach(e=>{if(!EN[e])refs.push('loc '+l.id+' -> '+e)});if(!EN[l.boss])refs.push('boss '+l.boss)});
   Q.forEach((q,i)=>{if(!EN[q.e])refs.push('Q'+i+' e '+q.e);if(q.it&&!I[q.it])refs.push('Q'+i+' it '+q.it)});
   NPCS.forEach(n=>(n.q||[]).forEach(q=>{if(q.e&&!EN[q.e])refs.push('npc '+n.id+' e '+q.e);if(q.it&&!I[q.it])refs.push('npc '+n.id+' it '+q.it)}));
   (WB||[]).forEach(w=>{if(!EN[w[0]]&&!(w[0] in EN))refs.push('wb '+w[0])});out.refs=refs;
   const spawned=new Set();LOC.forEach(l=>{l.pool.forEach(e=>spawned.add(e));spawned.add(l.boss)});(WB||[]).forEach(w=>spawned.add(w[0]));
   out.orphanEnemies=Object.keys(EN).filter(e=>!spawned.has(e)&&!EN[e].bot);
   const bad=[];for(const [k,i] of Object.entries(I)){for(const [s,v] of Object.entries(i)){if(typeof v==='number'&&(!isFinite(v)||v<0&&!['akr'].includes(s)))bad.push(k+'.'+s+'='+v)}}
   for(const [k,e] of Object.entries(EN)){for(const [s,v] of Object.entries(e)){if(typeof v==='number'&&(!isFinite(v)||v<0))bad.push(k+'.'+s+'='+v)}}out.badNums=bad;
   const lat=[];const chk=(w,t)=>{if(typeof t==='string'&&/[A-Za-z]{3,}/.test(t))lat.push(w+': '+t)};
   Object.entries(I).forEach(([k,i])=>chk(k,i.n));Object.entries(EN).forEach(([k,e])=>chk(k,e.n));LOC.forEach(l=>{chk(l.id,l.n);chk(l.id,l.d)});out.latin=lat;
   out.counts={items:Object.keys(I).length,enemies:Object.keys(EN).length,locations:LOC.length,quests:Q.length,npcs:NPCS.length,ach:ACH.length,talents:TAL.length};
   return out}""")
  # rendered text scan across screens
  pg.fill('#nm','Аудит');pg.click('#start');txt=[]
  for g in ['city','map','quests','bag','shop','hero']:
    pg.click(f'.nav [data-go={g}]');pg.wait_for_timeout(150);t=pg.inner_text('#app');txt.append((g,[w for w in ['undefined','NaN','null','[object','прототип','Мобитв'] if w in t]))
  r['textScan']=txt;r['errs']=errs
  print(json.dumps(r,ensure_ascii=False,indent=0)[:3000])
