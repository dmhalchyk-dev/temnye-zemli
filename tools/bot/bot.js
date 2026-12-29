window.BOT=async function(cls,maxF){window.__bs={st:'start'};
 const tick=()=>new Promise(r=>requestAnimationFrame?setTimeout(r,0):r());
 const $q=s=>document.querySelector(s),clk=async s=>{const e=typeof s==='string'?$q(s):s;if(!e||e.disabled)return false;e.dispatchEvent(new MouseEvent('click',{bubbles:true}));await tick();return true};
 const go=async k=>{if(F)return;await clk(`[data-go=${k}]`)};
 const PLAN={berserk:['str','acc','vit'],rogue:['agi','acc','vit'],guard:['vit','str','acc'],apost:['str','vit','acc']}[cls];
 const TALI={berserk:0,rogue:2,guard:1,apost:1}[cls];
 const R={cls,lv:{},log:[],shards:[],dayFights:0,days:1,deadEnd:null};let tf=0,lastLv=0,pi=0,dunCd=0,step=0;
 const rec=()=>{const k=S.lv;if(!R.lv[k])R.lv[k]={fights:0,wins:0,loss:0,turns:0,cu0:S.cu,earn:0,spend:0,potUsed:0,rest:0,dun:0,dunClear:0,days0:R.days,boss:0,wb:0,ar:0};return R.lv[k]};
 const ITEMS=Object.entries(I);
 const tx=()=>{let t=S.exp;const l0=S.lv;for(let l=1;l<l0;l++){S.lv=l;t+=need()}S.lv=l0;return t};R.xp={};const XP=(k,d)=>{R.xp[k]=(R.xp[k]||0)+d};
 // имитация дней: 30 боёв в день
 const newDay=()=>{R.dayFights=0;R.days++;window.__off=(window.__off||0)+864e5;R.shards.push([R.days,S.lsh||0,S.lv])};
 async function fight(kind,src){const X0=tx();window.__bs={st:'fight',tf,lv:S.lv,e:F&&F.e.n};const r=rec(),cu0=S.cu,p0=S.pot+S.big;let n=0;r.fights++;tf++;R.dayFights++;
  while(F&&!F.end&&n<2000){window.__bs.n=n;window.__bs.busy=busy;if(busy){await tick();continue}
   const bz=F.chg||Z[Math.floor(Math.random()*4)],az=Z[Math.floor(Math.random()*4)];
   await clk(`button[data-b=${bz}]`);await clk(`button[data-a=${az}]`);
   const m=maxHp();if(S.hp<m*.33&&(S.pot||S.big)&&!$q('#pot').disabled)await clk('#pot');
   else if(!(await clk('#ult'))&&!(await clk('#skill')))await clk('#hit');
   n++;await tick()}
  while(F&&!F.end)await tick();
  let gg=0;while(F&&!$q('#done')&&!$q('#dgnext')&&gg++<400)await tick();const w=F&&F.end&&F.end.w;r.turns+=F?F.turn:0;w?r.wins++:r.loss++;r.potUsed+=Math.max(0,p0-(S.pot+S.big));if(kind)r[kind]++;
  XP(src||kind||'hunt',tx()-X0);if(!w)R.log.push(`ур.${S.lv} поражение: ${F.e.n} (${F.e.lv} ур.)${kind?' ['+kind+']':''}`);
  return w}
 async function finish(){if(!F)return;let g=0;while(F&&!$q('#done')&&!$q('#dgnext')&&g++<400)await tick();if($q('#done'))await clk('#done');else if($q('#dgquit')){}}
 async function stats(){if(!S.pts)return;await go('hero');let g=0;while(S.pts&&g++<60){await clk(`[data-up=${PLAN[pi%3]}]`);pi++}}
 async function talents(){if(!TAL.some((t,i)=>S.lv>=t.lv&&!S.tal[i]))return;await go('hero');TAL.forEach(()=>0);for(let i=0;i<TAL.length;i++)if(S.lv>=TAL[i].lv&&!S.tal[i]){const o=(cls==='apost'&&S.lv>=5&&TAL[i].o[3])||TAL[i].o[TALI]||TAL[i].o[0];await clk(`[data-tal="${i}:${o[0]}"]`)}}
 async function quests(){await go('quests');for(const tab of [...document.querySelectorAll('[data-qtab]')].map(b=>b.dataset.qtab).concat([null])){if(tab)await clk(`[data-qtab=${tab}]`);
   let g=0;while(g++<10){const b=[...document.querySelectorAll('button')].find(b=>!b.disabled&&(/Сдать задание|Принять дар|Забрать/.test(b.textContent)||b.dataset.dly!==undefined||b.dataset.dlyb||b.dataset.ach||b.dataset.hq==='acc'));if(!b)break;const X0=tx(),c0=S.cu,x0=S.exp,l0=S.lv,t=b.textContent.trim().slice(0,30)+'|'+JSON.stringify(b.dataset);await clk(b);rec().earn+=Math.max(0,S.cu-c0);XP(b.dataset.dly!==undefined||b.dataset.dlyb?'daily':'quest',tx()-X0);R.qlog=R.qlog||[];R.qlog.push([l0,t,S.lv>l0?'LVUP':S.exp-x0,S.cu-c0])}}}
 const spend=c=>{rec().spend+=c};
 async function shop(){await go('shop');if(!$q('[data-cat]'))return;await clk('[data-scl=all]');
  const reserve=60*3+20*S.lv;
  const BC=cls==='apost'&&S.lv<5?'guard':cls;
  for(const s of ['w','b','h','o','f','a','r']){if(s==='o'&&cls==='berserk')continue;
   const cur=S.eq[s]&&I[S.eq[s]],ct=cur&&cur.c&&cur.c!==BC&&s!=='a'&&s!=='r'?-1:cur&&!cur.L?(cur.t??-1):cur&&cur.L?99:-1;
   const c=ITEMS.filter(([k,i])=>i.s===s&&(i.c===BC||(s==='r'&&!i.c))&&!i.old&&!i.L&&!i.dia&&i.lv<=S.lv&&(i.t??0)>ct&&!S.own.includes(k)&&i.cu<=S.cu-reserve&&!(window.__SV&&(i.t??0)>=6&&i.sv!==window.__SV&&ITEMS.some(([k2,j])=>j.sv===window.__SV&&j.s===s&&j.c===cls))).sort((a,b)=>(b[1].t??0)-(a[1].t??0)||((b[1].sv===window.__SV)-(a[1].sv===window.__SV)))[0];
   if(c){await clk(`[data-cat=${s}]`);const c0=S.cu;if(await clk(`[data-buy=${c[0]}]`)){spend(c0-S.cu);R.log.push(`ур.${S.lv}: куплено ${c[1].n}`)}}}
  // легенды из осколков
  await clk('[data-cat=lg]');for(const b of [...document.querySelectorAll('[data-lcraft]')]){if(!b.disabled){await clk(b);R.log.push(`ур.${S.lv}: выкована легенда (осколки)`)}}
  await clk('[data-cat=p]');let g=0;while(S.pot<6&&S.cu>=60+reserve&&g++<10){const c0=S.cu;await clk('[data-buy=pot]');spend(c0-S.cu)}
  // самоцветы: соединить 3 → 1 и вставить лучшие камни (предпочтение — камень своей характеристики)
  if(window.__NOGEM!==1){await clk('[data-cat=gm]');for(const b of [...document.querySelectorAll('[data-gmj]')]){if(!b.disabled&&S.cu>reserve*3){const c0=S.cu;await clk(b);spend(c0-S.cu)}}
   const pref={berserk:'r',rogue:'e',guard:'s',apost:'t'}[cls],sc=b=>{const g=b.dataset.gmi.split('|')[2];return +g[1]*10+(g[0]===pref?5:0)};
   let gg=0;while(gg++<12){const bs=[...document.querySelectorAll('[data-gmi]')].filter(b=>!b.disabled);if(!bs.length)break;bs.sort((a,b)=>sc(b)-sc(a));await clk(bs[0])}
   R.gemsIn=Object.values(S.sock||{}).flat().filter(Boolean).length}
  // заточка оружия
  if(S.cu>reserve*4){await clk('[data-cat=up]');const b=$q(`[data-forge="${S.eq.w}"]`);if(b&&!b.disabled){const c0=S.cu;await clk(b);spend(c0-S.cu)}}}
 async function heal(){const m=maxHp();if(S.hp>=m*.7)return;if(S.cu>=20*S.lv+60){await go('city');const c0=S.cu;if(await clk('#rest')){rec().rest++;spend(c0-S.cu);return}}
  await go('hero');while(S.hp<m*.6&&S.pot>2)if(!(await clk('[data-drink=pot]')))break}
 const openL=()=>LOC.filter(l=>S.lv>=l.lv);
 async function fightAt(locId,mob,kind){await go('map');await clk(`[data-travel=${locId}]`);if(!(await clk(`[data-mob="${mob}"][data-l="${locId}"]`)))return null;await tick();if(!F)return null;const c0=S.cu,x0=S.exp,l0=S.lv;const w=await fight(kind,kind==='boss'?'boss':'hunt');R.flog=R.flog||[];R.flog.push([l0,mob,S.lv>l0?'LVUP':S.exp-x0]);rec().earn+=Math.max(0,S.cu-c0);await finish();return w}
 function target(){const q=Q[S.q];if(q){const e=EN[q.e],l=openL().find(l=>l.pool.includes(q.e)||l.boss===q.e);if(l&&e.lv<=S.lv+1)return [l.id,q.e,EN[q.e].boss?'boss':null]}
  // охота: самая подходящая по уровню
  let best=null;openL().forEach(l=>[...l.pool].forEach(id=>{const d=Math.abs(EN[id].lv-S.lv)+(EN[id].lv>S.lv?.5:0);if(!best||d<best[0])best=[d,l.id,id]}));
  // босс локации, если по уровню
  const bl=openL().filter(l=>EN[l.boss].lv<=S.lv).pop();if(bl&&Math.random()<.12)return [bl.id,bl.boss,'boss'];
  return [best[1],best[2],null]}
 async function dungeon(){const l=openL().filter(l=>EN[l.boss].lv<=S.lv+1).pop();if(!l||S.hp<maxHp()*.9)return;await go('map');await clk(`[data-travel=${l.id}]`);if(!(await clk(`[data-dun=${l.id}]`)))return;rec().dun++;
  let g=0;while(g++<30){if(F){const c0=S.cu,w=await fight(null,'dungeon');rec().earn+=Math.max(0,S.cu-c0);if(!w){await finish();return}
     if($q('#dgnext')){if(S.hp<maxHp()*.35&&!(S.pot+S.big)){await clk('#dgquit');return}await clk('#dgnext');continue}
     rec().dunClear++;await finish();return}
   if(scr==='dgev'){const X0=tx();const b=[...document.querySelectorAll('[data-dge]')].find(b=>!b.disabled&&b.classList.contains('pri'))||$q('[data-dge]');if(b)await clk(b);XP('dungeon',tx()-X0);if($q('#dgnext'))await clk('#dgnext');continue}
   if($q('#dgnext')){await clk('#dgnext');continue}break}}
 async function weekly(){if(S.lv<5||S.wk===wkey())return;if(S.hp<maxHp()*.95)return;await go('quests');for(const b of document.querySelectorAll('[data-qtab]')){await clk(b);if($q('#wbgo'))break}if(!(await clk('#wbgo')))return;const c0=S.cu;const w=await fight('wb');rec().earn+=Math.max(0,S.cu-c0);if(!w)rec().wbLoss=(rec().wbLoss||0)+1;await finish()}
 async function arena(){await go('city');await clk('[data-go=arena]');if(!(await clk('[data-arena="1"]')))return;await fight('ar');await finish()}
 const t0=window.__realNow();
 while(S.lv<MAXLV&&tf<maxF){
  if(S.lv!==lastLv){if(lastLv)R.lv[lastLv].cuEnd=S.cu;lastLv=S.lv;rec()}
  if(R.dayFights>=30)newDay();window.__bs={st:'loop',tf,lv:S.lv,scr,cu:S.cu,hp:S.hp};
  await stats();await talents();await quests();await shop();await heal();
  if(S.hp<maxHp()*.45&&!S.pot&&S.cu<20*S.lv){R.log.push(`ур.${S.lv}: нет денег на лечение, жду`);S.hp=maxHp();rec().stuck=(rec().stuck||0)+1}
  if(--dunCd<=0&&S.lv>=2){dunCd=12;await dungeon();continue}
  step++;
  if(step%20===7)await weekly();
  if(step%15===3)await arena();
  if(F)await finish();
  const [l,m,k]=target();const w=await fightAt(l,m,k);if(w===null){R.log.push(`не смог начать бой ${m}@${l} scr=${scr} F=${!!F} hp=${S.hp}/${maxHp()} msg=${String(msg).slice(0,80)}`);tf++}
 }
 R.lv[S.lv]=R.lv[S.lv]||{};R.lv[S.lv].cuEnd=S.cu;R.final={lv:S.lv,cu:S.cu,dia:S.dia,lsh:S.lsh||0,gems:S.gem||{},sock:S.sock||{},set:(setInfo(S.eq)||{}).name,setn:(setInfo(S.eq)||{}).n,gl:S.gl||0,eq:Object.values(S.eq).map(k=>k&&I[k].n),stats:pst(),fights:tf,days:R.days,ms:window.__realNow()-t0,q:S.q,hq:S.hq.s};R.shards.push([R.days,S.lsh||0,S.lv]);
 return R}
