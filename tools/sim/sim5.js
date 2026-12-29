window.SIM=function(N){
 const Zs=['head','chest','belly','legs'];function build(cls,lv,full){const tmax=Math.max(1,TL.reduce((a,l,t)=>lv>=l?t:a,0)),t=full?tmax:Math.max(1,tmax-1);
  const eq={w:cls+'w'+t,o:cls==='berserk'?null:cls+'o'+t,h:cls+'h'+t,b:cls+'b'+t,f:cls+'f'+t,a:lv>=13?{berserk:'a7b',rogue:'a7r',guard:'a7g',apost:'a7a'}[cls]:lv>=7?{berserk:'a3b',rogue:'a3r',guard:'a3',apost:'a3a'}[cls]:lv>=4?{berserk:'a2',rogue:'aRs',guard:'aGs',apost:'aAs'}[cls]:null};
  const H={lv,scr:{},str:5,agi:5,acc:5,vit:5,eq,tal:[],perm:{},up:{}},fav={berserk:['str','str','vit'],rogue:['agi','agi','acc'],guard:['vit','acc','str'],apost:window.OLDAP?['vit','str','vit']:['str','vit','acc']}[cls];
  for(let i=0;i<3*(lv-1);i++)H[fav[i%3]]++;const s0=S;S=H;let p,fx;try{p=pst(eq);fx=fxSum(eq)}finally{S=s0}return {...p,cls,rg:fx.regen||0}}
 window.BUILD=build;function fight(a,b){let ha=a.hp,hb=b.hp,cda=0,cdb=0,stA=0,stB=0,cuA=0,cuB=0;for(let t=1;t<60;t++){
   const sk=(x,cd)=>x.cls&&cd===0;
   let o={},zs=[pick(Zs)],stun=0;if(sk(a,cda)){cda=CL[a.cls].cd+1;if(a.cls==='berserk'){o.mul=1.8;o.pierce=1}if(a.cls==='rogue'){o.krB=10;zs.push(pick(Zs))}if(a.cls==='guard'){o.mul=1.3;o.pierce=1;stun=1}if(a.cls==='apost'){o.mul=window.OLDAP?1.3:1.5;if(window.OLDAP){o.pen=1e4;cuB=3}}}
   const blkB=pick(Zs);for(const z of zs){const r=strike(a,b,z,blkB,o);if(cuA>0)r.d=Math.max(r.d?1:0,Math.round(r.d*.67));hb-=r.d;if(a.cls==='guard'&&stun&&!r.d)stun=0}if(hb<=0)return [1,ha/a.hp,t];
   if(!stun){let o2={},zs2=[pick(Zs)];if(sk(b,cdb)){cdb=CL[b.cls].cd+1;if(b.cls==='berserk'){o2.mul=1.8;o2.pierce=1}if(b.cls==='rogue'){o2.krB=10;zs2.push(pick(Zs))}if(b.cls==='guard'){o2.mul=1.3;o2.pierce=1}if(b.cls==='apost'){o2.mul=window.OLDAP?1.3:1.5;if(window.OLDAP){o2.pen=1e4;cuA=3}}}
    const blkA=pick(Zs);for(const z of zs2){let dd=strike(b,a,z,blkA,o2).d;if(cuB>0)dd=Math.max(1,Math.round(dd*.67));ha-=dd}if(cuB>0)cuB--}
   if(cuA>0)cuA--;if(cda)cda--;if(cdb)cdb--;if(ha<=0)return [0,0,t];ha=Math.min(a.hp,ha+(a.rg||0)*(t>30?0:t>20?.5:1));hb=Math.min(b.hp,hb+(b.rg||0)*(t>30?0:t>20?.5:1))}return [0,0,60]}
 const out={};const C=['berserk','rogue','guard','apost'];
 for(const lv of (window.LVS||[2,5,8,10])){for(const c of C){const row={};
   for(const r of ['krit','uvor','tank']){let w=0,hp=0,tt=0;for(let i=0;i<N;i++){const a=build(c,lv,1),e={...eStats(lv,r,0),cls:null};const [x,h,t]=fight(a,e);w+=x;hp+=h;tt+=t}row['mob_'+r]=[Math.round(w/N*100),Math.round(hp/N*100),+(tt/N).toFixed(1)]}
   for(const d of C){let w=0;for(let i=0;i<N;i++){const a=build(c,lv,1),b=build(d,lv,1);w+=Math.random()<.5?fight(a,b)[0]:1-fight(b,a)[0]}row['vs_'+d]=Math.round(w/N*100)}
   out[lv+' '+c]=row}}
 return out}
