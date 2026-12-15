// Usage: node export.js <id|all|check> <destination> [copy.json]
const fs=require('node:fs'),path=require('node:path'),{pathToFileURL}=require('node:url');
const {spawn,execFileSync}=require('node:child_process'),{once}=require('node:events');
const {chromium}=require('playwright');
const [id='check',dest='rendered',file]=process.argv.slice(2);
const repl=file?JSON.parse(fs.readFileSync(file,'utf8')):{};
const fps=30;
async function main(){
 const browser=await chromium.launch({headless:true,executablePath:process.env.PW_BIN||undefined});
 try{
  const page=await browser.newPage({offline:true});
  let errors=[];page.on('pageerror',e=>errors.push(e.message));
  await page.goto(pathToFileURL(path.join(__dirname,'index.html')).href+'?render');
  const {recipes,seconds}=await page.evaluate(()=>({recipes:motion.recipes,seconds:motion.seconds}));
  if(errors.length)throw Error(errors.join('\n'));
  fs.mkdirSync(dest,{recursive:true});
  const gallery=path.join(dest,'gallery');fs.mkdirSync(gallery,{recursive:true});
  if(id==='check'){
   const jpg=await page.evaluate(()=>{
    const s=document.createElement('canvas');s.width=1280;s.height=7*180;
    const g=s.getContext('2d'),can=document.querySelector('canvas');
    motion.recipes.forEach((r,i)=>{
     for(let j=0;j<2;j++){
      motion.draw(can,r.id,[.48,2.43][j]);g.drawImage(can,320*((i%2)*2+j),180*Math.floor(i/2),320,180)
     }
    });return s.toDataURL('image/jpeg',.94).split(',')[1]
   });
   fs.writeFileSync(path.join(dest,'board.jpg'),Buffer.from(jpg,'base64'));
   await page.locator('nav button').nth(4).click();
   await page.locator('.fields input').first().fill('本月增长');
   await page.locator('#seek').evaluate(el=>{el.value=1.2;el.dispatchEvent(new Event('input'))});
   if((await page.locator('output').innerText())!=='1.20 秒')throw Error('seek');
   await page.click('#reset');await page.click('#next');
   if((await page.locator('h2').innerText())!==recipes[5].name)throw Error('nav');
   if(errors.length)throw Error(errors.join('\n'));
   console.log('preview and controls checked');return
  }
  const selected=recipes.filter(v=>id==='all'||v.id===id);
  if(!selected.length)throw Error('Unknown scene '+id);
  for(let r of selected){
   const copy=repl[r.id]||r.copy;
   if(!Array.isArray(copy)||copy.length!==r.copy.length||copy.some(s=>typeof s!=='string'))throw Error('Invalid copy '+r.id);
   const mp4=path.join(dest,r.id+'-preview.mp4'),gif=path.join(gallery,r.id+'.gif');
   const proc=spawn('ffmpeg',['-n','-v','error','-f','image2pipe','-vcodec','mjpeg','-framerate',String(fps),'-i','-','-an','-c:v','libx264','-threads','4','-preset','fast','-crf','16','-pix_fmt','yuv420p','-movflags','+faststart',mp4],{stdio:['pipe','ignore','inherit']});
   const closed=once(proc,'close');
   try{
    for(let j=0;j<seconds*fps;j+=6){
     const chunk=await page.evaluate(({key,copy,j,fps})=>{
       const can=document.querySelector('canvas'),arr=[];
       for(let k=j;k<Math.min(j+6,motion.seconds*fps);k++){
        motion.draw(can,key,k/fps,copy);arr.push(can.toDataURL('image/jpeg',.96).split(',')[1])
       }return arr
     },{key:r.id,copy,j,fps});
     for(let data of chunk)if(!proc.stdin.write(Buffer.from(data,'base64')))await once(proc.stdin,'drain')
    }
   }finally{proc.stdin.end()}
   if((await closed)[0]!==0)throw Error('ffmpeg '+r.id);
   execFileSync('ffmpeg',['-n','-v','error','-i',mp4,'-vf','fps=12,scale=352:198:flags=lanczos,split[a][b];[a]palettegen[p];[b][p]paletteuse=dither=bayer','-loop','0',gif]);
   console.log(r.id,r.name)
  }
 }finally{await browser.close()}
}
main().catch(e=>{console.error(e);process.exitCode=1})
