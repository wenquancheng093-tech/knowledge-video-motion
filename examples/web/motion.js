// Native browser player for the short scenes in this folder. Times use seconds.
(() => {
  'use strict';
  const items=t=>typeof t==='string'?[...document.querySelectorAll(t)]:
    (Array.isArray(t)||t instanceof NodeList)?Array.from(t):[t];
  const transformKeys=new Set(['x','y','z','yPercent','scale','scaleX','scaleY','rotation','rotationX','rotationY','rotateY','rotate']);
  const controls=new Set(['duration','ease','stagger','onUpdate','repeat','yoyo','immediateRender']);
  const records=new Map();
  const named=(v)=>v==='rotate'?'rotation':v==='rotateY'?'rotationY':v;
  const ease=(s,x)=>{
    if(s==='none')return x;
    if(s==='sine.inOut')return .5-.5*Math.cos(Math.PI*x);
    if(s.startsWith('back')){
      const a=Number(s.split('(')[1]?.split(')')[0]||1.4);
      return 1+(a+1)*(x-1)**3+a*(x-1)**2
    }
    const n=1+(Number(s[5])||1);
    return s.endsWith('.in')?x**n:s.endsWith('.inOut')?(x<.5?.5*(x*2)**n:1-.5*((1-x)*2)**n):1-(1-x)**n
  };
  function entry(el) {
    if(!records.has(el))records.set(el,{style:el instanceof Element,tracks:{},base:{},fixed:{},controls:[],saved:null});
    return records.get(el);
  }
  function move(el,v) {
    const r=entry(el);
    if(!r.style){Object.assign(el,v);return}
    if(Object.keys(v).some(k=>transformKeys.has(k))){
      if(r.saved===null){const a=getComputedStyle(el).transform;r.saved=a==='none'?'':a}
      const {x=0,y=0,z=0,yPercent=0,rotation=0,rotationX=0,rotationY=0,scale=1,scaleX=1,scaleY=1}=v;
      el.style.transform='translate3d('+x+'px,'+y+'px,'+z+'px) translateY('+yPercent+'%) '+r.saved+' rotate('+rotation+'deg) rotateX('+rotationX+'deg) rotateY('+rotationY+'deg) scale('+scale*scaleX+','+scale*scaleY+')';
    }
    for(const [k,value] of Object.entries(v))if(!transformKeys.has(k))el.style[k]=value
  }
  function register(target,a,b,at=0,kind='to'){
    const options=kind==='from'?a:b;
    items(target).forEach((el,i)=>{
      const rec=entry(el);
      const start=+at+i*(options.stagger||0);
      const keys=[...new Set([...Object.keys(a),...Object.keys(b)])].filter(k=>!controls.has(k));
      for(const key of keys){
        const k=named(key);
        const track=rec.tracks[k]??=[];
        const transform=transformKeys.has(k);
        let prev=track.length?track[track.length-1].end:rec.fixed[k]??(!rec.style?el[k]:transform?(k.startsWith('scale')?1:0):getComputedStyle(el)[k]);
        if(k==='background'&&rec.style&&!track.length)prev=getComputedStyle(el).backgroundColor;
        const from=a[key]??prev, end=b[key]??prev;
        if(!track.length)rec.base[k]=kind==='set'||options.immediateRender===false?prev:from;
        const event={start,from,end,len:options.duration??(kind==='set'?0:.5),ease:options.ease||'power1.out',back:options.repeat&&options.yoyo};
        if(!transform&&rec.style&&event.len>0&&k!=='opacity'&&k!=='zIndex'){
          // Let the browser interpolate compound CSS values such as colors and clip paths.
          const anim=el.animate([{[k]:from},{[k]:end}],{duration:1000,fill:'both'});
          anim.pause();event.anim=anim;anim.currentTime=0;
        }
        track.push(event);
      }
      if(options.onUpdate)rec.controls.push(options.onUpdate)
    });
    return api
  }
  const root=()=>document.querySelector('[data-composition-id]');
  let handle=0;
  function seek(t){
    for(const [el,r] of records){
      const v={...r.fixed,...r.base};
      for(const [k,events] of Object.entries(r.tracks)){
        let active=null;
        for(const e of events)if(t>=e.start)active=e;
        if(events.some(e=>e.anim)){
          for(const e of events)if(e.anim)e.anim.effect.target=null;
          if(!active&&events[0].from===r.base[k])active=events[0];
        }
        if(!active)continue;
        const e=active;let p=e.len?Math.min(e.back?2:1,Math.max(0,(t-e.start)/e.len)):1;
        p=ease(e.ease,p<=1?p:2-p);
        if(e.anim){e.anim.effect.target=el;e.anim.currentTime=Math.max(0,Math.min(1000,1000*p));delete v[k]}
        else if(e.len===0)v[k]=e.end;
        else v[k]=Number(e.from)+(Number(e.end)-Number(e.from))*p
      }
      if(Object.keys(r.tracks).length)move(el,v);
      for(const cb of r.controls)cb()
    }
    document.querySelectorAll('[data-track-index][data-start]').forEach(el=>{
      const a=+el.dataset.start;el.style.visibility=t>=a&&t<a+Number(el.dataset.duration)?'visible':'hidden'
    });
    return api
  }
  function play(){
    cancelAnimationFrame(handle);
    const start=performance.now(), duration=Number(root()?.dataset.duration||4.8);
    const frame=now=>{seek(((Math.max(0,now-start))/1000)%duration);handle=requestAnimationFrame(frame)};
    handle=requestAnimationFrame(frame);return api
  }
  const api={fromTo:(t,a,b,p)=>register(t,a,b,p,'both'),to:(t,b,p)=>register(t,{},b,p),from:(t,a,p)=>register(t,a,{},p,'from'),
    set:(t,b,p)=>register(t,{},{...b,duration:0},p,'set'),seek,play,restart:play,
    freeze:t=>{cancelAnimationFrame(handle);seek(t)}};
  window.clipMotion={timeline:()=>api,set:(t,b)=>items(t).forEach(el=>{const r=entry(el);Object.assign(r.fixed,b);move(el,r.fixed)})};
  window.__timelines={};
  window.addEventListener('DOMContentLoaded',()=>{
    const el=root();if(!el)return;
    const {width:w,height:h}=el.dataset;
    if(!el.querySelector(':scope > svg[viewBox]')&&!document.documentElement.style.getPropertyValue('--fit')){
      const fit=()=>Object.assign(el.style,{width:w+'px',height:h+'px',position:'absolute',left:'50%',top:'50%',inset:'50% auto auto 50%',transform:'translate(-50%,-50%) scale('+Math.min(innerWidth/w,innerHeight/h)+')'});
      fit();window.addEventListener('resize',fit)
    }
    document.body.style.overflow='hidden';document.body.style.margin=0;
    api.seek(0);if(!location.search.includes('still')){play();document.onclick=play}else api.freeze(0);
    window.sceneTimeline=api;
  })
})();
