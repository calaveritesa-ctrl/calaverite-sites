const {chromium}=require('playwright');const {spawn}=require('child_process');
const [html,dur,out,stills]=process.argv.slice(2);const fps=30;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
await p.goto('file://'+html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
if(stills){for(const t of stills.split(',')){await p.evaluate(t=>render(+t),t);await p.screenshot({path:out.replace('.mp4','')+'-t'+t+'.png'});}await b.close();return;}
const ff=spawn('ffmpeg',['-y','-f','image2pipe','-framerate',''+fps,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-pix_fmt','yuv420p','-b:v','16M','-minrate','16M','-maxrate','16M','-bufsize','16M','-x264-params','nal-hrd=cbr','-movflags','+faststart','-r',''+fps,out],{stdio:['pipe','inherit','inherit']});
const n=Math.round(+dur*fps);for(let i=0;i<n;i++){await p.evaluate(t=>render(t),i/fps);const buf=await p.screenshot({type:'jpeg',quality:95});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();})();
