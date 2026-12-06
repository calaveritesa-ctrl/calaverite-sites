const Q=[
 ["كم ساعة يوميًا تقضيها في متابعة التفاصيل؟",[["أقل من ساعة",0],["1–2 ساعة",4],["3–4 ساعات",7],["أكثر من 4 ساعات",10]],"time"],
 ["هل تعرف وضع مبيعاتك ومصاريفك اليوم دون أن تسأل أحدًا؟",[["نعم",0],["تقريبًا",5],["لا",10]],"visibility"],
 ["هل تتأخر أو تضيع إيميلات أو طلبات عملاء؟",[["أبدًا",0],["أحيانًا",5],["كثيرًا",10]],"inbox"],
 ["متى تُسجَّل الحركات المالية عندكم؟",[["يوميًا",0],["أسبوعيًا",4],["شهريًا",8],["عند الحاجة فقط",10]],"finance"],
 ["كم موظفًا يقضي أغلب يومه في أعمال تتكرر؟",[["لا أحد",0],["1–2",5],["3 فأكثر",10]],"repeat"],
 ["هل تتوقف قرارات أو أعمال إذا غاب شخص واحد؟",[["لا",0],["أحيانًا",5],["نعم",10]],"keyperson"],
 ["بكم نظام وملف تُدار الشركة؟ (بريد، جداول، محاسبة، متجر، واتساب)",[["1–2",2],["3–5",6],["أكثر من 5",10]],"systems"],
 ["هل تكتشف أخطاء أو تناقضًا في الأرقام والمستندات متأخرًا؟",[["نادرًا",0],["أحيانًا",5],["كثيرًا",10]],"errors"],
 ["ما خطتك خلال 12 شهرًا؟",[["استقرار",2],["نمو متوسط",6],["توسع سريع",10]],"growth"],
 ["أين منشأتك اليوم؟",[["لم أؤسسها بعد أو قيد التأسيس",0],["قائمة، حتى 15 موظفًا",1],["قائمة، 16–50 موظفًا",2]],"size"]];
const FIX={time:["وقتك يضيع في المتابعة","نعيد وقتك للقرارات"],visibility:["لا ترى وضع منشأتك لحظيًا","تعرف وضعك كل يوم"],inbox:["طلبات وإيميلات تضيع","لا طلب يضيع بعد اليوم"],finance:["الحسابات متأخرة","حسابات واضحة أولًا بأول"],repeat:["فريقك مشغول بالمتكرر","فريقك يتفرغ للمهم"],keyperson:["منشأتك متوقفة على أشخاص","عمل يمشي حتى في غيابهم"],systems:["عملك موزع على أدوات متفرقة","صورة واحدة لكل شيء"],errors:["أخطاء تُكتشف متأخرًا","أخطاء أقل وثقة أكبر"],growth:["النمو سيضاعف الضغط","نمو بتكلفة أقل"]};
const SIZES=[["باقة التأسيس",16000,""],["منشأة صغيرة",24000,""],["منشأة ناشئة",55000,""]];
let i=0,ans=[];const el=document.getElementById('quiz');const f=n=>n.toLocaleString('en-US');
function render(){if(i>=Q.length)return result();const [t,o]=Q[i];
 el.innerHTML='<div class="prog">'+Q.map((_,k)=>'<i class="'+(k<=i?'on':'')+'"></i>').join('')+'</div><div class="q"><div class="qn">السؤال '+(i+1)+' من '+Q.length+'</div><h3>'+t+'</h3><div class="opts">'+o.map((x,k)=>'<button class="opt" data-k="'+k+'">'+x[0]+'</button>').join('')+'</div>'+(i?'<button class="back" id="back">→ السؤال السابق</button>':'')+'</div>';
 el.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{ans[i]=+b.dataset.k;i++;render()});
 const bk=document.getElementById('back');if(bk)bk.onclick=()=>{i--;render()};}
function result(){let raw=0,pts=[];for(let k=0;k<9;k++){const v=Q[k][1][ans[k]][1];raw+=v;pts.push([v,Q[k][2]])}
 const s=Math.round(raw/90*100);const lvl=s<35?"منظمة وجاهزة للتحوّل":s<65?"تحتاج ترتيبًا":"تحت ضغط التفاصيل";
 const msg=s<35?"التحوّل يسرّع نموك ويحافظ على النظام الذي بنيته.":s<65?"وقت ثمين يضيع في أعمال يمكن أن تُدار عنك.":"الأولوية تخفيف العبء عن الإدارة قبل أي توسع.";
 const top=pts.filter(p=>p[0]>0).sort((a,b)=>b[0]-a[0]).slice(0,3);
 const hrs=[0,1.5,3.5,5][ans[0]],st=[0,1.5,3][ans[4]],sv=hrs*5*.5+st*4,lo=Math.max(2,Math.round(sv*.7)),hi=Math.max(4,Math.round(sv*1.2));
 const sz=SIZES[ans[9]];const C=2*Math.PI*62,off=C*(1-s/100);
 const body=encodeURIComponent('درجة الضغط التشغيلي: '+s+'/100 ('+lvl+')\nحجم الشركة: '+sz[0]+'\nأهم المشكلات: '+top.map(p=>FIX[p[1]][0]).join('، ')+'\n\nالاسم:\nالشركة:\nوسيلة التواصل:');
 el.innerHTML='<div class="res"><div class="res-top"><svg class="ring" viewBox="0 0 150 150"><circle cx="75" cy="75" r="62" fill="none" stroke="#e5e5ea" stroke-width="12"/><circle cx="75" cy="75" r="62" fill="none" stroke="#1d1d1f" stroke-width="12" stroke-linecap="round" stroke-dasharray="'+C+'" stroke-dashoffset="'+off+'" transform="rotate(-90 75 75)"/><text x="75" y="82" text-anchor="middle" font-size="36" font-weight="700" fill="#1d1d1f">'+s+'</text><text x="75" y="104" text-anchor="middle" font-size="11" fill="#6e6e73">من 100</text></svg><div><div class="qn">درجة الضغط التشغيلي</div><div class="lvl">'+lvl+'</div><p>'+msg+'</p></div></div>'
 +(top.length?'<h4>أكثر 3 أماكن يضيع فيها وقتك</h4><div class="drains">'+top.map((p,k)=>'<div class="drain"><i>'+(k+1)+'</i><div><b>'+FIX[p[1]][0]+'</b><span>'+FIX[p[1]][1]+'</span></div></div>').join('')+'</div>':'')
 +'<div class="minis"><div class="mini"><span>وقت يمكن توفيره أسبوعيًا (تقديري)</span><b>'+lo+'–'+hi+' ساعة</b></div><div class="mini"><span>الباقة المناسبة لك</span><b>'+sz[0]+' · '+sz[2]+f(sz[1])+' ريال</b></div></div>'
 +'<div class="btn-row"><a class="btn btn--dark" href="mailto:consulting@calaverite.sa?subject='+encodeURIComponent('طلب تشخيص — التحوّل التشغيلي')+'&body='+body+'">اطلب التشخيص الكامل — 4,900 ريال</a><button class="btn btn--line" id="again">أعد الاختبار</button></div>'
 +'<p class="note">النتيجة تقديرية لأغراض التوعية، والتقييم الدقيق يتم في التشخيص. لا تُحفظ إجاباتك ولا تُرسل إلا إذا أرسلتها بنفسك.</p></div>';
 document.getElementById('again').onclick=()=>{i=0;ans=[];render()};}
render();
