(function(){
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
var hd=document.querySelector('.hd');
/* mega menu */
var mb=document.getElementById('svc-btn'),mega=document.getElementById('mega'),hov;
function setMega(o){if(!mb)return;mb.setAttribute('aria-expanded',o);mega.classList.toggle('open',o)}
if(mb){
 var hovAt=0;mb.addEventListener('click',function(){if(Date.now()-hovAt<700)return;setMega(mb.getAttribute('aria-expanded')!=='true')});
 [mb,mega].forEach(function(el){el.addEventListener('mouseenter',function(){if(matchMedia('(hover:hover)').matches){clearTimeout(hov);if(mb.getAttribute('aria-expanded')!=='true')hovAt=Date.now();setMega(true)}});el.addEventListener('mouseleave',function(){hov=setTimeout(function(){setMega(false)},180)})});
 document.addEventListener('keydown',function(ev){if(ev.key==='Escape'){setMega(false);mb.focus()}});
 document.addEventListener('click',function(ev){if(!mega.contains(ev.target)&&ev.target!==mb&&!mb.contains(ev.target))setMega(false)});
}
/* mobile menu */
var mt=document.getElementById('m-btn'),mn=document.getElementById('mnav');
if(mt){mt.addEventListener('click',function(){var o=mt.getAttribute('aria-expanded')!=='true';mt.setAttribute('aria-expanded',o);mn.classList.toggle('open',o);document.body.style.overflow=o?'hidden':''})}
/* reveal */
var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{rootMargin:'0px 0px -8% 0px'});
document.querySelectorAll('.rv').forEach(function(el){reduce?el.classList.add('in'):io.observe(el)});
/* thread */
var secs=[].slice.call(document.querySelectorAll('.t'));
var prog=document.querySelector('.progress');
/* rail */
var rail=null,links=[];
var rs=[].slice.call(document.querySelectorAll('[data-rail]'));
if(rs.length>2){rail=document.createElement('nav');rail.className='rail';rail.setAttribute('aria-label','Sections on this page');
 rs.forEach(function(s,i){if(!s.id)s.id='s'+i;var a=document.createElement('a');a.href='#'+s.id;a.innerHTML='<span>'+s.getAttribute('data-rail')+'</span><i></i>';rail.appendChild(a);links.push(a)});
 document.body.appendChild(rail)}
function tick(){
 var vh=innerHeight,y=scrollY;
 hd&&hd.classList.toggle('sc',y>8);
 secs.forEach(function(s){var r=s.getBoundingClientRect();var p=reduce?1:Math.max(0,Math.min(1,(vh*.62-r.top)/r.height));s.style.setProperty('--fill',p.toFixed(3));var n=s.querySelector('.t-node');n&&n.classList.toggle('lit',p>0.001)});
 if(prog){var d=document.documentElement.scrollHeight-vh;prog.style.width=(d>0?Math.min(100,y/d*100):0)+'%'}
 if(links.length){var act=0;rs.forEach(function(s,i){if(s.getBoundingClientRect().top<vh*.45)act=i});links.forEach(function(a,i){a.classList.toggle('on',i===act);a.classList.toggle('done',i<act)})}
 trace();
 var f=document.querySelector('.fin .sweep path');if(f){var r=f.closest('.fin').getBoundingClientRect();var p=reduce?1:Math.max(0,Math.min(1,(vh-r.top)/(vh*.7)));f.style.strokeDashoffset=(1-p)*f.getTotalLength();var dot=document.querySelector('.fin .sweep .end');dot&&dot.classList.toggle('lit',p>.96)}
}
var q=false;addEventListener('scroll',function(){if(!q){q=true;requestAnimationFrame(function(){tick();q=false})}},{passive:true});
addEventListener('resize',function(){connector();tick()});
var fp=document.querySelector('.fin .sweep path');if(fp){var L=fp.getTotalLength();fp.style.strokeDasharray=L;fp.style.strokeDashoffset=L}
/* hero visual: connect, flow, toasts */
var hv=document.querySelector('.hv');
if(hv&&hv.classList.contains('call')){var pts=[].slice.call(hv.querySelectorAll('[data-s]'));
 if(reduce){pts.forEach(function(p){p.classList.add('in')});hv.classList.add('approved')}
 else{pts.forEach(function(p,i){setTimeout(function(){p.classList.add('in')},500+i*1300)});setTimeout(function(){hv.classList.add('approved')},500+pts.length*1300+900)}}
else if(hv){var go=function(){hv.classList.add('on');setTimeout(function(){hv.classList.add('flowing')},reduce?0:1300);
 var ts=hv.querySelectorAll('.toast');if(reduce){ts.forEach(function(t){t.classList.add('show')});return}
 var k=0;function cyc(){ts.forEach(function(t,i){t.classList.toggle('show',i===k%ts.length||i===(k+1)%ts.length&&k>0)});k++}
 setTimeout(function(){cyc();setInterval(cyc,2600)},1900)};
 'IntersectionObserver' in window?new IntersectionObserver(function(es,o){if(es[0].isIntersecting){go();o.disconnect()}}).observe(hv):go()}
/* connector: from the hero point to the thread */
function connector(){var svg=document.querySelector('.connector'),core=document.querySelector('.vis .core'),first=document.querySelector('.t .t-line');if(!svg||!core||!first)return;
 var hb=svg.getBoundingClientRect(),c=core.getBoundingClientRect(),l=first.getBoundingClientRect(),v=document.querySelector('.vis>*').getBoundingClientRect();
 var x1=c.left+c.width/2-hb.left,y1=v.bottom-hb.top-v.height*.06,x2=l.left-hb.left,y2=hb.height;
 svg.setAttribute('viewBox','0 0 '+hb.width+' '+hb.height);
 var d='M'+x1+' '+y1+' C '+x1+' '+(y1+(y2-y1)*.9)+', '+x2+' '+(y1+(y2-y1)*.1)+', '+x2+' '+y2;svg.querySelectorAll('path').forEach(function(p){p.setAttribute('d',d)})}
connector();tick();addEventListener('load',function(){connector();tick()});
/* work filter */
document.querySelectorAll('.filters button').forEach(function(b){b.addEventListener('click',function(){var f=b.getAttribute('data-f');document.querySelectorAll('.filters button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});document.querySelectorAll('[data-cat]').forEach(function(c){c.hidden=!(f==='all'||c.getAttribute('data-cat').indexOf(f)>-1)})})});
/* the travelling point: rides the hero connector, then the thread, then the closing sweep */
var tr=document.createElement('div');tr.className='tracer';tr.setAttribute('aria-hidden','true');document.body.appendChild(tr);setTimeout(tick,0);
function place(x,y,on){tr.style.transform='translate('+x+'px,'+y+'px)';tr.classList.toggle('on',on)}
function trace(){
 if(!tr)return;var vh=innerHeight,Y=vh*.62,conn=document.querySelector('.connector path.dash'),lit=document.querySelector('.connector path.lit'),first=secs[0],last=secs[secs.length-1];
 if(!first){place(0,0,false);return}
 var fr=first.getBoundingClientRect(),lr=last.getBoundingClientRect(),lx=first.querySelector('.t-line').getBoundingClientRect().left+.75;
 if(fr.top>Y){ /* before the thread starts */
  if(conn&&conn.getAttribute('d')){var L=conn.getTotalLength(),start=scrollY+fr.top-Y,p=Math.max(0,Math.min(1,scrollY/Math.max(1,start)));
   lit.style.strokeDasharray=L;lit.style.strokeDashoffset=(1-p)*L;
   var pt=conn.getPointAtLength(p*L),sb=conn.ownerSVGElement.getBoundingClientRect();place(sb.left+pt.x,sb.top+pt.y,p>.015&&!reduce)}
  else place(lx,Y,false);return}
 if(lit){lit.style.strokeDashoffset=0}
 if(lr.bottom>Y){place(lx,Y,!reduce);
  secs.forEach(function(s){var n=s.querySelector('.t-node');if(!n)return;var r=n.getBoundingClientRect(),c=r.top+r.height/2;if(Math.abs(c-Y)<14){if(!n.dataset.hit){n.dataset.hit=1;n.classList.remove('hit');void n.offsetWidth;n.classList.add('hit')}}else if(Math.abs(c-Y)>60)delete n.dataset.hit});return}
 var sw=document.querySelector('.fin .sweep path');
 if(sw){var svg=sw.ownerSVGElement,b=svg.getBoundingClientRect(),L2=sw.getTotalLength(),p2=Math.max(0,Math.min(1,(Y-b.top)/(b.height*.75)));
  var q=sw.getPointAtLength(p2*L2);place(b.left+q.x*b.width/1440,b.top+q.y*b.height/200,p2<.97&&!reduce);return}
 place(lx,Y,false)}
/* count-up numbers */
var cio=new IntersectionObserver(function(es){es.forEach(function(x){if(!x.isIntersecting)return;cio.unobserve(x.target);var el=x.target,to=+el.dataset.count,suf=el.dataset.suffix||'',t0=null;
 if(reduce){el.textContent=to+suf;return}
 function st(ts){if(!t0)t0=ts;var k=Math.min(1,(ts-t0)/1400),v=Math.round(to*(1-Math.pow(1-k,3)));el.textContent=v+suf;if(k<1)requestAnimationFrame(st)}requestAnimationFrame(st)})},{threshold:.6});
document.querySelectorAll('[data-count]').forEach(function(el){el.textContent='0'+(el.dataset.suffix||'');cio.observe(el)});
/* live agent board (illustration) */
document.querySelectorAll('[data-live]').forEach(function(lb){
 var T=['Attendance sync API','Leave rules engine','Payslip PDF export','Holiday calendar','Role permissions','Shift roster screen','Bank file export','Audit log','Onboarding checklist','Tax declaration form','Manager approvals','Mobile check-in'];
 var A=['Backend agent','Backend agent','Backend agent','Frontend agent','Backend agent','Frontend agent','Backend agent','Backend agent','Frontend agent','Frontend agent','Frontend agent','Mobile agent'];
 var cols=[[0,1,2],[3],[4,5]],nx=6,L=lb.querySelectorAll('.lb-list');
 function card(i,c){return '<div class="lb-card">'+(c===2?'✓ ':'')+T[i%T.length]+'<em>'+(c===1?'Waiting for review':c===2?'Approved · merged':A[i%A.length])+'</em></div>'}
 function draw(){L.forEach(function(el,c){el.innerHTML=cols[c].map(function(i){return card(i,c)}).join('')})}
 draw();if(reduce)return;
 var vis=false;new IntersectionObserver(function(es){vis=es[0].isIntersecting}).observe(lb);
 setInterval(function(){if(!vis||document.hidden)return;cols[2].unshift(cols[1].pop());if(cols[2].length>3)cols[2].pop();cols[1].unshift(cols[0].pop());cols[0].unshift(nx++);draw()},2200)});
/* case rails */
document.querySelectorAll('[data-rail-prev],[data-rail-next]').forEach(function(b){b.addEventListener('click',function(){var r=document.getElementById(b.getAttribute('aria-controls'));r.scrollBy({left:(b.hasAttribute('data-rail-next')?1:-1)*r.clientWidth*.8,behavior:reduce?'auto':'smooth'})})});
document.querySelectorAll('[data-year]').forEach(function(y){y.textContent=new Date().getFullYear()});
/* analytics on CTAs */
document.addEventListener('click',function(ev){var a=ev.target.closest('[data-ev]');if(a&&window.gtag)gtag('event',a.getAttribute('data-ev'),{location:location.pathname})});
/* readiness check */
var qf=document.getElementById('quiz');
if(qf){qf.addEventListener('submit',function(ev){ev.preventDefault();var qs=qf.querySelectorAll('.qrow'),s=0,n=0,miss=null;
 qs.forEach(function(r){var c=r.querySelector('input:checked');if(c){s+=+c.value;n++}else if(!miss)miss=r});
 if(miss){miss.scrollIntoView({behavior:'smooth',block:'center'});miss.querySelector('input').focus();return}
 var pct=Math.round(s/(qs.length*2)*100),out=document.getElementById('result');
 var band=pct>=70?['Ready to scale','You already have the habits and data AI needs. The fastest win is connecting your tools and putting agents on your highest-volume task.']:pct>=40?['Ready for a first win','You have clear, repeatable work that AI can take on. Start with one process, prove it, then build from there.']:['Start with the basics','The first step is mapping where time goes and getting key information into one place. That alone saves hours, and sets you up for AI.'];
 out.querySelector('[data-score]').textContent=pct;out.querySelector('[data-band]').textContent=band[0];out.querySelector('[data-text]').textContent=band[1];
 out.classList.add('show');setTimeout(function(){out.querySelector('.meter i').style.width=pct+'%'},60);out.scrollIntoView({behavior:reduce?'auto':'smooth',block:'start'});
 window.gtag&&gtag('event','readiness_complete',{score:pct});qf.setAttribute('data-score',pct)})}
var pf=document.getElementById('prep');
if(pf){pf.addEventListener('submit',function(ev){ev.preventDefault();var g=function(n){return pf.querySelector('[name='+n+']').value.trim()},em=g('email'),st=pf.querySelector('.status');
 if(!g('need')&&!g('size')&&!g('when')){st.textContent='Please answer at least one question, or go straight to the calendar below.';return}
 if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)){st.textContent='Please enter a valid email address.';return}
 st.textContent='Sending…';
 fetch('https://api.hsforms.com/submissions/v3/integration/submit/245765410/a0ee8aab-9c6a-454e-a87d-b0284d2a958d',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:[{name:'email',value:em},{name:'message',value:'Before the call. Need: '+(g('need')||'-')+' | Team size: '+(g('size')||'-')+' | Start: '+(g('when')||'-')}],context:{pageUri:location.href,pageName:document.title}})})
 .then(function(r){if(!r.ok)throw 0;st.textContent='Thank you, we have your answers. Now pick a time below.';pf.reset();window.gtag&&gtag('event','generate_lead',{form:'book_questions'})})
 .catch(function(){st.textContent='That didn’t go through. You can still pick a time below.'})})}
var lf=document.getElementById('lead');
if(lf){lf.addEventListener('submit',function(ev){ev.preventDefault();var em=lf.querySelector('[name=email]').value.trim(),nm=lf.querySelector('[name=firstname]').value.trim(),st=lf.querySelector('.status');
 if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)){st.textContent='Please enter a valid email address.';return}
 st.textContent='Sending…';
 fetch('https://api.hsforms.com/submissions/v3/integration/submit/245765410/a0ee8aab-9c6a-454e-a87d-b0284d2a958d',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:[{name:'email',value:em},{name:'firstname',value:nm},{name:'message',value:'AI readiness check: '+(qf.getAttribute('data-score')||'?')+'/100. '+[].map.call(qf.querySelectorAll('.qrow'),function(r){var c=r.querySelector('input:checked');return r.querySelector('legend').textContent.trim()+' '+(c?c.nextElementSibling.textContent:'-')}).join(' | ')}],context:{pageUri:location.href,pageName:document.title}})})
 .then(function(r){if(!r.ok)throw 0;st.textContent='Thank you. We’ll email you a short plan with your first step.';lf.reset();window.gtag&&gtag('event','generate_lead',{form:'readiness'})})
 .catch(function(){st.innerHTML='That didn’t go through. Please email <a href="mailto:hello@onpointnexus.com">hello@onpointnexus.com</a>.'})})}

/* stepped diagrams: play, pause, or tap a step */
document.querySelectorAll('[data-play]').forEach(function(p){
 var st=[].slice.call(p.querySelectorAll('.pl-s')),at=[].slice.call(p.querySelectorAll('[data-at]')),b=p.querySelector('.pl-b'),n=st.length,k=0,vis=false,held=false,t=null,ms=+p.getAttribute('data-ms')||2600;
 var PA='<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2 1h3.5v12H2zM8.5 1H12v12H8.5z"/></svg>Pause',PL='<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2.5 1l10 6-10 6z"/></svg>Play';
 function mark(i){st.forEach(function(s,j){s.classList.toggle('now',j===i);s.classList.toggle('done',j<i);if(j===i)s.setAttribute('aria-current','step');else s.removeAttribute('aria-current')})}
 function show(i){k=i;mark(i);at.forEach(function(x){var a=+x.getAttribute('data-at'),z=x.getAttribute('data-to');x.classList.toggle('on',a<=i&&(z===null||i<=+z));x.classList.toggle('now',a===i)})}
 function arm(){clearTimeout(t);if(vis&&!held)t=setTimeout(function(){show((k+1)%n);arm()},k===n-1?ms*1.6:ms)}
 function hold(h){held=h;p.classList.toggle('hold',h||!vis);if(b)b.innerHTML=h?PL:PA;arm()}
 /* reduced motion: the finished picture, until someone presses Play */
 var began=false;function start(){began=true;p.classList.add('run');show(0);hold(false)}
 p.style.setProperty('--ms',ms+'ms');if(b){b.hidden=false;b.innerHTML=PL;b.addEventListener('click',function(){began?hold(!held):start()})}
 st.forEach(function(s,i){s.addEventListener('click',function(){if(!began)return mark(i);show(i);hold(true)})});if(!reduce)start();
 new IntersectionObserver(function(es){vis=es[es.length-1].isIntersecting;if(!began)return;p.classList.toggle('hold',held||!vis);arm()},{threshold:.25}).observe(p.querySelector('.pl-r')||p)});
document.querySelectorAll('.cmpr').forEach(function(r){r.addEventListener('input',function(){r.previousElementSibling.style.setProperty('--x',r.value+'%')})});

/* scenes: load when near, act when seen, rest when not */
var PAU='<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2 1h3.5v12H2zM8.5 1H12v12H8.5z"/></svg>',PLA='<svg viewBox="0 0 14 14" aria-hidden="true"><path d="M2.5 1l10 6-10 6z"/></svg>';
/* reduced motion: every scene rests until someone presses Play on one of them */
var calm=reduce,waiting=[];function wake(){if(!calm)return;calm=false;document.documentElement.classList.add('moves');waiting.forEach(function(f){f()})}
function nearby(el,f){new IntersectionObserver(function(es,o){if(es[es.length-1].isIntersecting){f();o.disconnect()}},{rootMargin:'700px 0px'}).observe(el)}
/* a canvas that plays sheets of still pictures at 16 a second. t is the time in seconds; tick is called after every move */
function seq(c){var d=c.dataset,n=+d.n,per=+d.p,cols=+d.c,w=c.width,h=c.height,x=c.getContext('2d'),S={},last=-1,raf=0,prev=0,o={t:0,on:false,len:n/16,tick:null};
 function sheet(i){if(i<0||i*per>=n)return null;if(S[i])return S[i];var s=S[i]={ok:false,no:0},m=s.m=new Image();m.onload=function(){var f=function(){s.ok=true;if(!o.on&&o.want)paint()};m.decode?m.decode().then(f,f):f()};m.onerror=function(){if(s.no++<3)setTimeout(function(){m.src=url(i)+'&r='+s.no},400*s.no)};m.src=url(i);return s}
 function url(i){return d.seq+'-'+(i<10?'0':'')+i+'.webp?v=22'}
 function paint(){var f=Math.max(0,Math.min(n-1,Math.floor(o.t*16+.001))),i=Math.floor(f/per),s=sheet(i);if(!s.ok)return false;if(f!==last){var j=f%per;x.drawImage(s.m,j%cols*w,Math.floor(j/cols)*h,w,h,0,0,w,h);last=f;c.classList.add('on')}
  if(o.on){sheet(i+1)||sheet(0);if(n>4*per)for(var q in S)if(q!=='0'&&Math.abs(q-i)>2)delete S[q]}return true}
 function step(now){if(!o.on)return;var dt=Math.min(.1,Math.max(0,(now-prev)/1000));prev=now;if(paint()){o.t+=dt;if(o.tick)o.tick()}raf=requestAnimationFrame(step)}
 o.load=function(){sheet(Math.floor(o.t*16/per))};o.show=function(t){o.t=t;o.want=true;paint()};
 o.play=function(){if(o.on)return;o.on=true;o.want=false;prev=performance.now();raf=requestAnimationFrame(step)};o.pause=function(){o.on=false;cancelAnimationFrame(raf)};return c._seq=o}
document.querySelectorAll('[data-film]').forEach(function(p){
 var S=3.5,A=2.25,v=seq(p.querySelector('canvas')),st=[].slice.call(p.querySelectorAll('.pl-s')),cs=[].slice.call(p.querySelectorAll('.fm-c .k')),ds=[].slice.call(p.querySelectorAll('.pin-d u')),b=p.querySelector('.pl-b'),n=st.length,pin=p.classList.contains('pin')&&!calm,k=0,vis=false,held=calm,man=false,loops=0;
 function mark(i){k=i;st.forEach(function(s,j){s.classList.toggle('now',j===i);s.classList.toggle('done',j<i);s.parentNode.classList.toggle('now',j===i);if(j===i)s.setAttribute('aria-current','step');else s.removeAttribute('aria-current')});cs.forEach(function(c,j){c.classList.toggle('on',j===i)});ds.forEach(function(d,j){d.classList.toggle('on',j<=i)})}
 function still(i){v.show((i+1)*S-1/16)}
 function go(i,smooth){loops=0;mark(i);if(!(smooth&&v.t>i*S-.5&&v.t<i*S+.3))v.t=i*S;run()}
 function run(){var on=vis&&!held;p.classList.toggle('hold',!on);on?v.play():v.pause()}
 v.tick=function(){if(v.t<(k+1)*S)return;if(!pin&&!man&&loops>=1){if(k===n-1)return go(0);loops=0;mark(k+1)}else{loops++;v.t=k*S+A}};
 function look(){b.classList.toggle('big',held&&calm);b.innerHTML=(held?PLA:PAU)+(held?(calm?'Play the animation':'Play'):'Pause')}
 function hold(h){held=h;look();if(!h&&man&&!pin){man=false;loops=1}run()}
 p.classList.add('run');if(!pin)p.classList.add('flat');p.style.setProperty('--ms',(S+(S-A))+'s');mark(0);b.hidden=false;look();
 b.addEventListener('click',function(){if(calm)return wake();hold(!held)});waiting.push(function(){v.t=k*S;hold(false)});
 nearby(p,function(){v.load()});
 st.forEach(function(s,i){s.addEventListener('click',function(){if(calm){mark(i);still(i);return}if(pin){var r=p.getBoundingClientRect(),run_=r.height-(innerHeight-76);scrollTo({top:scrollY+r.top-76+run_*(i+.5)/n,behavior:'smooth'});return}man=true;held=false;look();go(i)})});
 if(pin){var pend=0,at=function(){pend=0;var r=p.getBoundingClientRect(),run_=r.height-(innerHeight-76),i=Math.max(0,Math.min(n-1,Math.floor((76-r.top)/run_*n)));if(i!==k){if(held){mark(i);still(i)}else go(i,i===k+1)}};addEventListener('scroll',function(){if(!pend)pend=requestAnimationFrame(at)},{passive:true})}
 new IntersectionObserver(function(es){vis=es[es.length-1].isIntersecting;run()},{threshold:.2}).observe(p.querySelector('.pl-r'))});
/* the crew: tap one to go closer */
document.querySelectorAll('[data-crew]').forEach(function(c){var stg=c.querySelector('.cw-st'),cv=[].slice.call(c.querySelectorAll('canvas')),vs=cv.map(seq),hs=[].slice.call(c.querySelectorAll('.cw-h')),bs=[].slice.call(c.querySelectorAll('.cw-l button')),x=c.querySelector('.cw-x'),cur=-1,seen=true;
 vs.forEach(function(v){v.tick=function(){if(v.t>=2.625)v.t=1.375}});
 function show(i,from){cur=i;vs.forEach(function(v,j){if(j!==i){v.pause();cv[j].hidden=true}});bs.forEach(function(b,j){b.setAttribute('aria-pressed',j===i)});stg.classList.toggle('in',i>=0);x.hidden=i<0;if(i<0)return;
  var v=vs[i];cv[i].hidden=false;if(calm)v.show(1.4);else{v.t=0;v.play()}
  if(from==='list'&&innerWidth<1101){var r=stg.getBoundingClientRect();if(r.top<76||r.bottom>innerHeight)scrollTo({top:scrollY+r.top-90,behavior:reduce?'auto':'smooth'})}}
 bs.forEach(function(b,i){b.addEventListener('click',function(){show(cur===i?-1:i,'list')})});hs.forEach(function(h,i){h.addEventListener('click',function(){show(i);x.focus({preventScroll:true})})});x.addEventListener('click',function(){var i=cur;show(-1);hs[i]&&hs[i].focus({preventScroll:true})});
 nearby(c,function(){vs.forEach(function(v){v.load()})});new IntersectionObserver(function(es){if(cur<0||calm)return;es[es.length-1].isIntersecting?vs[cur].play():vs[cur].pause()}).observe(stg)});

/* the story: a clock that can stop, a stage in two shapes, and one function for each scene */
document.querySelectorAll('[data-story]').forEach(function(root){
 var DATA=JSON.parse(root.querySelector('script').textContent),box=root.querySelector('.st-v'),stg=root.querySelector('.stg'),btn=root.querySelector('.st-p'),lis=[].slice.call(root.querySelectorAll('.st-l li')),end=root.querySelector('.st-e'),big=null;
 var steps=[];DATA.forEach(function(s,i){s.t0=0;s.len=0;s.s.forEach(function(x,k){steps.push({c:i,k:k,d:x[0]*1000,w:x[1],at:s.len,n:s.n,lt:s.l});s.len+=x[0]*1000})});
 var tall=false,cur=-1,clock=0,q=[],on=false,vis=false,held=calm,done=false,raf=0,prev=0,sx=null,S={},pt=null,acts=[],mini=root.dataset.mini?root.dataset.mini.split('x').map(Number):null;
 /* clock */
 function later(ms,f){q.push({t:clock+ms,f:f})}
 function every(ms,f){later(ms,function r(){f();later(ms,r)})}
 function tick(now){if(!on)return;var dt=Math.min(60,now-prev);prev=now;adv(dt);raf=requestAnimationFrame(tick)}
 function adv(dt){clock+=dt;acts.forEach(function(a){a.tick(dt)});for(var i=0;i<q.length;i++)if(q[i].t<=clock){var f=q[i].f;q.splice(i--,1);f()}
  var s=steps[cur],c=DATA[s.c];if(!mini)lis.forEach(function(l,j){l.lastChild.lastChild.style.width=(j<s.c||done?100:j>s.c?0:Math.min(100,(s.at+clock)/c.len*100))+'%'});
  if(clock>=s.d&&!done){if(cur===steps.length-1){if(end)finish();else go(0)}else go(cur+1)}}
 function run(){var w=vis&&!held&&!done;root.classList.toggle('hold',!w);if(w===on)return;on=w;if(on){prev=performance.now();raf=requestAnimationFrame(tick)}else cancelAnimationFrame(raf)}
 function finish(){done=true;look();run()}
 /* helpers */
 function mk(c,p,h){var n=document.createElement('div');n.className=c;if(h)n.innerHTML=h;(p||sx).appendChild(n);return n}
 function tf(n,x,y,r,s){n.style.transform='translate('+x+'px,'+y+'px) rotate('+(r||0)+'deg) scale('+(s===undefined?1:s)+')'}
 function snap(n,f){n.style.transition='none';f();void n.offsetWidth;n.style.transition=''}
 function v(a,b){return tall?b:a}
 var sd=7;function rnd(){return(sd=sd*16807%2147483647)/2147483647}
 function count(n,to,ms,lin){var t0=clock;(function f(){var k=Math.min(1,(clock-t0)/ms);n.textContent=Math.round(to*(lin?k:1-Math.pow(1-k,3)));if(k<1)later(40,f)})()}
 /* a puppet: Point turns his head, blinks and waves; the person lifts the check; agents blink */
 function actor(kind,o){var n=mk('sp '+(kind==='point'?'':kind==='man'?'man':'ag '+kind),(o&&o.p)||sx,'<div class="b"><div class="n">'+(kind==='point'?'<u class="pb"></u><u class="pa"></u><u class="ph"></u>':'<u></u>')+'</div></div>'),
   u=n.querySelectorAll('u'),a={n:n,yaw:0,to:0,arm:0,up:0,wave:false,w:0,bl:900+Math.random()*2500,shut:false},last='';
  function lid(){if(a.shut)return 2;return a.bl>0?0:a.bl>-60?1:a.bl>-140?2:1}
  a.tick=function(dt){a.bl-=dt;if(a.bl<-200)a.bl=2200+Math.random()*2600;a.yaw+=(a.to-a.yaw)*Math.min(1,dt*.009);var g=a.up*7-a.arm,st=dt/(kind==='man'?55:42);a.arm+=Math.abs(g)<=st?g:g>0?st:-st;
   var k,L=lid();if(kind==='point'){var f=Math.round(a.arm);if(a.wave&&a.arm===7){a.w+=dt;f=[7,10,11,10,7,9,8,9][Math.floor(a.w/70)%8]}else a.w=0;k=Math.round(5+a.yaw/5)+'.'+L+'.'+f;if(k===last)return;u[2].style.backgroundPosition=Math.max(0,Math.min(10,Math.round(5+a.yaw/5)))*10+'% '+L*50+'%';u[1].style.backgroundPosition=f*100/11+'% 0'}
   else if(kind==='man'){f=Math.round(a.arm);if(L===2)f=f===0?8:f===7?9:f;k=f;if(k===last)return;u[0].style.backgroundPosition=f*100/9+'% 0'}
   else{k=L===2?1:0;if(k===last)return;u[0].style.backgroundPosition=k*100+'% 0'}last=k};
  a.at=function(x,y,s){tf(n,x,y,0,s)};a.look=function(d){a.to=d};a.hop=function(){n.classList.remove('hop');void n.offsetWidth;n.classList.add('hop')};
  if(o)snap(n,function(){a.at(o.x,o.y,o.s)});a.tick(0);acts.push(a);return a}
 function point(o){if(!o){if(pt)pt.n.style.opacity=0;return}if(!pt||pt.n.parentNode!==(o.p||sx))pt=actor('point',o);
  var c=o.c||'';pt.n.className='sp '+c;pt.n.style.opacity=1;pt.at(o.x,o.y,o.s);pt.shut=c==='zz';pt.wave=pt.up=0;if(o.wave){pt.up=1;pt.wave=true}pt.look(o.look?o.look[0]*3:0)}
 function hop(){pt.hop()}
 function say(t,x,y){var o=sx.querySelector('.sy');if(o)o.remove();if(t){o=mk('sy',sx,t);o.style.left=x+'px';o.style.bottom=y+'px'}}
 var EV='<svg viewBox="0 0 28 22"><rect x="1.5" y="1.5" width="25" height="19" rx="4" fill="#E9F6FA" stroke="#0B7590" stroke-width="2"/><path d="M3 4l11 8 11-8" fill="none" stroke="#0B7590" stroke-width="2"/></svg>';
 var MAN='<svg viewBox="0 0 21 30" fill="currentColor"><circle cx="10.5" cy="7" r="6"/><path d="M1 30V23a9.500 8 0 0 1 19 0v7z"/></svg>';
 var LAN=['Orders','Customers','Bookings','HR','Finance'],MAIL=[['New order',0],['Unhappy customer',1],['Can we meet?',2],['Leave request',3],['Invoice 2291',4],['Price question',0],['Move my visit',2],['Where is it?',1],['Job application',3],['Payment advice',4],['Order change',0],['Tuesday, 4 pm?',2]];
 var SIX=[27,68,121,183,226,279],ROLES=[['AI','understands','<svg viewBox="0 0 100 100"><path d="M20 24h44l16 16v40H20z" fill="#E3F3F8"/><path d="M32 46h30M32 58h36M32 70h20" stroke="#0B7590" stroke-width="5" stroke-linecap="round"/><circle cx="70" cy="66" r="16" fill="#fff" stroke="#1ABADC" stroke-width="6"/><path d="M82 78l10 10" stroke="#1ABADC" stroke-width="7" stroke-linecap="round"/></svg>'],['Workflow','carries it','<svg viewBox="0 0 100 100"><path d="M16 76h30a14 14 0 0 0 14-14V38a14 14 0 0 1 14-14h10" fill="none" stroke="#8FD6E6" stroke-width="8" stroke-linecap="round" stroke-dasharray="1 15"/><circle cx="16" cy="76" r="10" fill="#0B7590"/><circle cx="60" cy="50" r="10" fill="#1ABADC"/><circle cx="86" cy="24" r="10" fill="#0B7590"/></svg>'],['Agent','does the work',''],['Person','decides','<svg viewBox="0 0 100 100"><path d="M50 8l42 42-42 42L8 50z" fill="#F5A524"/><path d="M33 51l12 12 23-25" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>']];
 var FLOW=[['Connect','M9 15l6-6M8 9l-3 3a4.200 4.200 0 006 6l3-3M16 15l3-3a4.200 4.200 0 00-6-6l-3 3'],['Understand','M2 12s4-7 10-7 10 7 10 7-4 7-10 7S2 12 2 12zM12 15a3 3 0 100-6 3 3 0 000 6'],['Check the rules','M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6zM8.500 12l2.500 2.500L16 9.500'],['You approve','M12 11a4 4 0 100-8 4 4 0 000 8zM4 21c0-5 4-7 8-7s8 2 8 7'],['Act','M13 2L4 14h7l-1 8 9-12h-7z']];
 /* scenes: a = build once, b = what happens on step k; f is true when it follows the step before */
 var SC={
 hello:{b:function(k){if(!k){mk('bk d').style.setProperty('--l','86%');S.w=mk('sx-w',sx,'<img src="'+root.dataset.word+'" alt="" style="width:100%">')}
   S.w.classList.toggle('v',k>0);point({x:v(658,308),y:v(376,420),s:v(1.5,1.6),c:k?'':'zz',wave:k});if(k){hop();later(300,function(){say('Hi, I’m Point.',v(1000,520),v(440,730))})}}},
 team:{b:function(k){var K=['point','spec','build','test','man'],X=v([200,520,805,1090,1392],[290,150,450,750,600]),Y=v([752,752,752,752,752],[968,500,500,500,968]);
   if(!S.a){mk('bk d').style.setProperty('--l',v('95%','95%'));S.a=K.map(function(n,i){var W=n==='point'?284:n==='man'?214:199,H=n==='point'?338:n==='man'?263:280,s=n==='point'?v(1.3,1.05):n==='man'?v(1.5,1.2):v(1.38,.98);
     var a=actor(n==='point'?'point':n,{x:X[i]-W/2-(n==='man'?-14:0),y:Y[i]-H,s:s});a.nm=mk('nm'+(n==='man'?' am':''),sx,['Point','Plans','Does it','Checks it','Your team'][i]);a.nm.style.left=X[i]+'px';a.nm.style.top=Y[i]+v(22,12)+'px';return a});S.j=mk('jc');S.t=mk('tg',sx,'Approved');S.t.style.left=v('1235px','450px');S.t.style.top=v('212px','566px')}
   var A=S.a;function on(i){A.forEach(function(a,j){a.n.classList.toggle('dim',j!==i&&!(i===4&&j===0));a.nm.classList.toggle('v',j===i)});if(i<4||!A[0].look)A[0].look(v([0,12,18,22,25],[0,-12,12,25,14])[i])}
   function card(i,quick){var f=function(){tf(S.j,X[i]-52,Y[i]-v(575,i===0?440:i===4?405:380),v([-4,3,-3,4,0],[-4,3,-3,4,0])[i],1.1)};quick?snap(S.j,f):f()}
   S.t.classList.remove('v');A[4].up=0;S.j.classList.remove('am');
   if(!k){on(0);card(0,true);S.j.style.opacity=1;A[0].up=1;later(1000,function(){A[0].up=0});[1,2,3].forEach(function(i){later(i*1150,function(){card(i);later(350,function(){on(i);A[i].hop()})})});later(4600,function(){card(4);S.j.classList.add('am')})}
   else{card(4);S.j.classList.add('am');S.j.style.opacity=1;on(4);later(350,function(){A[4].up=1});later(900,function(){S.t.classList.add('v');S.j.style.opacity=0;A[4].hop();A[0].up=1;A[0].wave=true})}}},
 open:{b:function(k){if(!S.a){mk('bk').style.setProperty('--l','90%');var L=[['spec',84,430,1.08],['ship',975,430,1.08],['point',318,352,1.72],['man',735,540,1.5]];S.a=L.map(function(l){return actor(l[0],{x:l[1],y:l[2],s:l[3]})});S.a[0].n.style.zIndex=S.a[1].n.style.zIndex=5;S.j=mk('jc');S.t=mk('tg',sx,'Your team approves');S.t.style.left='690px';S.t.style.top='220px'}
   var P=S.a[2],M=S.a[3],j=S.j;S.t.classList.remove('v');M.up=0;j.classList.remove('am');P.up=0;P.wave=false;
   if(!k){j.style.opacity=0;P.look(0);later(250,function(){P.up=1;P.wave=true;P.hop()});later(2500,function(){P.wave=false;P.up=0})}
   if(k===1){P.look(-22);snap(j,function(){tf(j,132,290,-6,.5)});later(150,function(){j.style.opacity=1;tf(j,132,272,-6,1.3);S.a[0].hop()});later(1300,function(){tf(j,300,120,3,1.3);P.look(-8)});later(2300,function(){tf(j,1010,272,5,1.3);P.look(22);later(500,S.a[1].hop)})}
   if(k===2){P.look(14);j.style.opacity=1;j.classList.add('am');tf(j,812,370,0,1.2);later(500,function(){M.up=1});later(950,function(){j.style.opacity=0;S.t.classList.add('v');M.hop();P.hop()})}}},
 steps:{b:function(k){var U=108,X0=318,B=770,sx0=function(i){return X0+(1.25+i*2.35)*U},top=function(i){return B-(.35+(i+1)*.978-.04)*U};
   if(!S.a){S.a=1;mk('bk').style.setProperty('--l','91%');var im=mk('srs',sx,'<img src="/images/pup/stairs.webp" alt="" style="width:100%;display:block">');im.style.cssText='left:'+X0+'px;top:'+(B-4.15*U)+'px;width:'+7.2*U+'px';
     S.l=['Audit','Build','Evolve'].map(function(t,i){var n=mk('sl',sx,t);n.style.cssText='left:'+(sx0(i)-120)+'px;width:240px;top:'+(top(i)+70)+'px';return n});S.p=actor('point',{x:0,y:0,s:.84});S.m=actor('man',{x:66,y:B-263-22,s:1.3});S.t=mk('tg');S.t.style.left='48px';S.t.style.top='330px'}
   var P=S.p,i=Math.min(k,2);function to(i){P.at(sx0(i)-150,top(i)-314,.84)}S.l.forEach(function(n,j){n.classList.toggle('v',j===i)});S.t.classList.remove('v');S.m.up=0;P.up=0;P.wave=false;
   if(k<3){if(!k)snap(P.n,function(){to(0)});else{to(i);P.hop()}P.look(k?10:0);later(1000,function(){P.look(-22)});later(1300,function(){S.m.up=1});later(1650,function(){S.t.textContent=['Plan approved','Result approved','Next job approved'][k];S.t.classList.add('v');S.m.hop()})}
   else{P.look(0);P.up=1;P.wave=true;P.hop()}}},
 inbox:{b:function(k){if(!S.L){S.L=LAN.map(function(n,i){var d=mk('la',sx,'<b>'+n+'</b><u>0</u><s></s>');d.style.left=v(1030,50)+'px';d.style.top=v(165+i*136,640+i*88)+'px';return d});S.E=MAIL.map(function(m){var n=mk('en',sx,EV+m[0]);n.L=m[1];return n});S.cd=mk('cd',sx,'<span class="cp">Waiting for your team</span><h4>Unhappy customer.<br>A reply is ready.</h4><i style="width:94%"></i><i style="width:82%"></i><i style="width:58%"></i><em>Approve</em>')}
   var N=[0,0,0,0,0],E=S.E,L=S.L;sd=5;
   function pile(i){return[v(110+(i%2)*262,56+(i%2)*402)+rnd()*v(20,14),v(185+(i/2|0)*98,180+(i/2|0)*74)+rnd()*10,rnd()*v(12,6)-v(6,3)]}
   function home(i,quiet){var j=E[i].L,n=MAIL.filter(function(m){return m[1]===j}).length;N[j]++;L[j].children[1].textContent=N[j];L[j].children[2].style.width=N[j]/n*430+'px';if(!quiet){L[j].classList.add('hit');later(260,function(){L[j].classList.remove('hit')})}}
   L.forEach(function(l){l.children[1].textContent=0;l.children[2].style.width=0;l.classList.toggle('v',k>0);l.classList.toggle('dim',k===2)});S.cd.className='cd'+(k===2?' v':'');S.cd.firstChild.textContent='Waiting for your team';
   if(!k){E.forEach(function(n,i){var p=pile(i);n.classList.remove('am');snap(n,function(){n.style.opacity=0;tf(n,p[0],-160,p[2]*4)});later(200+(E.length-i)*150,function(){n.style.opacity=1;tf(n,p[0],p[1],p[2])})});point({x:v(690,310),y:v(470,700),s:v(.95,1.05),look:v([-7,-2],[0,-6])})}
   if(k===1){var iv=(steps[cur].d-1700)/12;point({x:v(690,570),y:v(470,700),s:.95,c:'bz',look:[-5,-3]});E.forEach(function(n,i){var p=pile(i);n.style.opacity=1;tf(n,p[0],p[1],p[2]);later(400+i*iv,function(){tf(n,v(700,480),v(420,600),0,.95);if(i===1)n.classList.add('am')});later(980+i*iv,function(){tf(n,v(1100,130),v(190+n.L*136,650+n.L*88),0,.4);n.style.opacity=0;home(i)})});later(12*iv+1000,function(){point({x:v(690,570),y:v(470,700),s:.95})})}
   say('');if(k>1){E.forEach(function(n,i){n.style.opacity=0;home(i,true)});point({x:v(200,570),y:v(430,700),s:v(1.2,.95),look:v([7,0],[-5,-5])})}
   if(k===3){var n=E[1];S.cd.classList.add('v','ok');S.cd.firstChild.textContent='Approved by your team';snap(n,function(){tf(n,v(760,250),420,0,1)});later(1300,function(){S.cd.classList.remove('v');n.classList.remove('am');n.style.opacity=1;tf(n,v(760,250),420,0,1.4)});later(2000,function(){tf(n,v(1700,1000),60,-12,1.4);hop();say('Sent.',v(470,590),v(380,440))})}}},
 pay:{b:function(k){var C=25,gx=v(36,32),gy=v(50,44),ox=v(80,52),oy=v(180,190);if(!S.P){S.P=[];for(var i=0;i<300;i++){var n=mk('pp',sx,MAN);n.style.left=ox+i%C*gx+'px';n.style.top=oy+(i/C|0)*gy+'px';S.P.push(n)}S.scn=mk('scn');S.scn.style.cssText='left:'+(ox-20)+'px;top:'+(oy-14)+'px;height:'+(12*gy+20)+'px';S.X=['Overtime missing','Bank account changed','New joiner','Leave doesn’t match','Loan instalment','Leaving this month'].map(function(t,i){var n=mk('sixx',sx,t);n.style.cssText='left:'+v(1070,50+i%2*410)+'px;top:'+v(172+i*96,720+(i/2|0)*92)+'px;width:'+v(450,390)+'px;transition-delay:'+i*.1+'s';return n});S.n=mk('cn',sx,'<span>0</span><small>checked</small>');S.n.style.cssText='left:'+v(80,50)+'px;bottom:'+v(34,26)+'px';S.sl=[];for(i=0;i<30;i++)S.sl.push(mk('slp'))}
   var num=S.n.firstChild,sm=S.n.lastChild,P=S.P;S.X.forEach(function(n){n.classList.toggle('v',k>1);n.classList.toggle('ok',k===3)});S.scn.style.opacity=0;
   P.forEach(function(n,i){var a=SIX.indexOf(i)>=0;n.className='pp'+(k<2?'':a?' a':' c');n.style.opacity=k===2&&!a?.35:1});var hm={x:v(1130,540),y:v(430,700),s:v(1.25,1.05),look:[-7,-3]};
   if(!k){num.textContent=0;sm.textContent='checked';P.forEach(function(n,i){n.style.opacity=0;later(100+i*4,function(){n.style.opacity=1})});point(hm)}
   if(k===1){hm.c='bz';point(hm);snap(S.scn,function(){S.scn.style.transform='none'});later(200,function(){S.scn.style.opacity=1;S.scn.style.transform='translateX('+(C*gx+20)+'px)';count(num,300,3600,true)});P.forEach(function(n,i){later(250+(i%C+.6)/C*3600,function(){n.classList.add(SIX.indexOf(i)>=0?'a':'c')})});later(3900,function(){S.scn.style.opacity=0;hm.c='';point(hm)})}
   if(k===2){num.textContent=294;sm.textContent='correct';point(null)}
   if(k===3){num.textContent=300;sm.textContent='payslips sent';point(null);later(400,function(){P.forEach(function(n){n.className='pp g'})});S.sl.forEach(function(n,i){var x=ox+(i*9+3)%C*gx,y=oy+((i*9+3)/C|0)*gy;snap(n,function(){n.style.opacity=0;tf(n,x,y,0,.4)});later(900+i*80,function(){n.style.opacity=1;tf(n,x,y,0,.8);later(450,function(){tf(n,x+220,-220,14,1.4);n.style.opacity=0})})})}}},
 talk:{b:function(k){if(!S.h){S.h=mk('hf l');S.r=mk('hf r');S.B=[];for(var i=0;i<v(7,9);i++){var n=mk('bu'+(i%2?' u':''),S.h);n.style.cssText='width:'+[330,250,390,200,350,280,310,240,360][i]+'px;'+(i%2?'right':'left')+':44px;top:'+(40+i*80)+'px';S.B.push(n)}S.J=['Reads the request','Checks your system','Prepares the answer','Asks a person','Sends it and records it'].map(function(t,i){var n=mk('jb'+(i===3?' am':''),S.r,t);n.style.top=v(44+i*108,60+i*138)+'px';return n})}
   S.r.style.opacity=k;S.r.style.transform=k?'none':'translateX(120px)';S.h.style.opacity=k?v(.4,0):1;S.h.style.transform=k||tall?'none':'translateX(380px)';
   function chat(){S.B.forEach(function(n){n.classList.remove('v')});S.B.forEach(function(n,i){later(200+i*430,function(){n.classList.add('v')})})}chat();every(4800,chat);S.J.forEach(function(n,i){n.classList.remove('v');if(k)later(800+i*850,function(){n.classList.add('v')})})}},
 hub:{b:function(k){var D=[['Enquiries',v(290,195),v(300,270)],['Invoices',v(290,140),v(480,490)],['Reports',v(290,140),v(660,740)],['Bookings',v(560,240),v(790,960)],['Payroll',v(1040,660),v(790,960)],['Support',v(1310,760),v(660,740)],['Purchasing',v(1310,760),v(480,490)],['Hiring',v(1310,705),v(300,270)]],cx=v(800,450),cy=v(480,620);
   if(!S.N){S.W=document.createElementNS('http://www.w3.org/2000/svg','svg');S.W.setAttribute('class','w');S.W.setAttribute('viewBox',tall?'0 0 900 1100':'0 0 1600 900');sx.appendChild(S.W);S.W.innerHTML=D.map(function(d){return'<line x1="'+cx+'" y1="'+cy+'" x2="'+d[1]+'" y2="'+d[2]+'"/>'}).join('');S.N=D.map(function(d){var n=mk('nd',sx,d[0]);n.style.left=d[1]+'px';n.style.top=d[2]+'px';return n});var c=mk('co',sx,'<b>ScaleOS</b>');c.style.left=cx+'px';c.style.top=cy+'px'}
   var have=[0,1,2][k],to=[1,2,8][k];S.N.forEach(function(n,i){function f(){n.classList.add('v');S.W.children[i].classList.add('v')}if(i<have)f();else{n.classList.remove('v');S.W.children[i].classList.remove('v');if(i<to)later(500+(i-have)*380,f)}});point({x:cx-148,y:cy-266,s:.62,look:[[-7,-3],[-7,0],[0,0]][k]})}},
 roles:{b:function(k){var P=v([[80,235],[457,235],[833,235],[1210,235]],[[50,190],[470,190],[50,620],[470,620]]);if(!S.R){S.R=ROLES.map(function(r,i){var n=mk('rl'+(i===3?' p':''),sx,(i===2?'<img src="'+root.dataset.still+'" alt="">':r[2])+'<b>'+r[0]+'</b><span>'+r[1]+'</span>');n.style.left=P[i][0]+'px';n.style.top=P[i][1]+'px';return n});S.t=mk('tk',sx,EV)}
   var R=S.R,t=S.t;R.forEach(function(n,i){n.classList.toggle('v',i<=k);n.classList.toggle('hit',i===k)});t.style.opacity=0;if(k===4){var lap=function(){snap(t,function(){t.style.opacity=0;tf(t,P[0][0]-60,P[0][1]+v(440,345))});P.forEach(function(p,i){later(200+i*1300,function(){t.style.opacity=1;tf(t,p[0]+v(95,130),p[1]+v(440,345));R.forEach(function(n,j){n.classList.toggle('hit',i===j)})})})};lap()}}},
 flow:{b:function(){if(!S.F){var l=mk('fln');l.style.cssText=v('left:210px;width:1180px;top:458px;height:5px','left:153px;width:5px;top:230px;height:690px');S.F=FLOW.map(function(f,i){var n=mk('fk'+(i===3?' h':''),sx,'<svg viewBox="0 0 24 24"><path d="'+f[1]+'"/></svg><b>'+f[0]+'</b>');n.style.left=v(210+i*295,155)+'px';n.style.top=v(460,250+i*172)+'px';return n})}S.F.forEach(function(n,i){n.classList.remove('v');later(600+i*1100,function(){n.classList.add('v')})})}},
 ask:{b:function(){mk('bk d').style.setProperty('--l','90%');point({x:v(210,308),y:v(416,660),s:v(1.75,1.5),look:v([4,0],[0,0]),wave:1});later(300,hop);later(2200,function(){hop();pt.wave=false;pt.up=0})}}};
 SC.sort=SC.inbox;
 /* moving on */
 function go(i,jump){var s=steps[i],d=DATA[s.c],fresh=!sx||cur<0||steps[cur].c!==s.c||jump&&s.k===0;cur=i;clock=0;q=[];done=false;
  if(fresh){acts=[];S={};pt=null;if(sx){var o=sx;o.classList.add('bye');setTimeout(function(){o.remove()},520)}sx=mk('sx'+(s.lt?' lt':''),stg)}
  if(fresh&&s.k)for(var j=0;j<s.k;j++){SC[s.n].b(j,true);q=[]}
  SC[s.n].b(s.k);var c=sx.querySelector('.sx-c');if(c)c.remove();if(s.w){var am=s.w[0]==='*';mk('sx-c'+(am?' am':'')+(s.lt?' lt':'')+'',sx,am?s.w.slice(1,-1):s.w)}
  if(!mini)lis.forEach(function(l,j){l.classList.toggle('on',j===s.c);if(j===s.c)l.firstChild.setAttribute('aria-current','step');else l.firstChild.removeAttribute('aria-current')});if(end)end.hidden=s.n!=='ask';look()}
 function fit(){var t=!mini&&innerWidth<=760;if(t!==tall||cur<0){tall=t;root.classList.toggle('tall',t);if(cur>=0){var i=cur;while(steps[i].k)i--;if(sx)sx.remove();sx=null;go(i)}}stg.style.transform='scale('+box.clientWidth/(mini?mini[0]:tall?900:1600)+')'}
 function look(){btn.innerHTML=(held||done?PLA:PAU)+(mini?'':done?'Again':held?'Play':'Pause');btn.setAttribute('aria-label',mini?(held?'Play the animation':'Pause the animation'):done?'Watch it again':held?'Play the story':'Pause the story')}
 function start(){held=false;if(big){big.remove();big=null}look();run()}
 root.classList.add('run');root.querySelector('.st-b').hidden=false;fit();go(0);
 if(calm){big=document.createElement('button');big.type='button';big.className='btn light st-go';big.textContent=mini?'Play':'Play the story';box.appendChild(big);big.addEventListener('click',wake)}
 waiting.push(start);btn.addEventListener('click',function(){if(calm)return wake();if(done){go(0);held=false;look();run();return}held=!held;look();run()});
 if(!mini)lis.forEach(function(l,j){l.firstChild.addEventListener('click',function(){if(calm)wake();var i=0;while(steps[i].c!==j)i++;held=false;if(big){big.remove();big=null}go(i,true);look();run()})});
 addEventListener('resize',fit);
 new IntersectionObserver(function(es){vis=es[es.length-1].isIntersecting;run()},{threshold:.3}).observe(box);
 nearby(root,function(){if(/"(team|open)"/.test(root.querySelector('script').textContent))['planner','builder','tester','release','person'].forEach(function(n){new Image().src='/images/pup/'+n+'.webp'})});
 root._story={go:go,adv:function(ms){for(var t=0;t<ms;t+=20)adv(20)},n:steps,cur:function(){return cur}}});

document.querySelectorAll('[data-desk]').forEach(function(d){var D=JSON.parse(d.querySelector('script').textContent),bs=[].slice.call(d.querySelectorAll('.dk-t button')),l=d.querySelector('.dk-l'),p=d.querySelector('.dk-p');
 bs.forEach(function(b,i){b.addEventListener('click',function(){bs.forEach(function(x,j){x.setAttribute('aria-pressed',j===i)});D[i].forEach(function(t,j){l.children[j].lastChild.textContent=t});l.classList.remove('go');p.classList.remove('hop');void l.offsetWidth;l.classList.add('go');p.classList.add('hop')})})});
})();

/* Point, the assistant: prepared answers only, no network calls */
(function(){
var KB=[{"id": "services", "k": [[2, "\\bservices?\\b"], [2, "what (do|can) (you|onpoint|u)\\b.*\\b(do|offer|build|make|help|automate)"], [1, "\\boffer\\b|\\bhelp me\\b"]], "a": "We build software with AI agents, set up agent teams, automate workflows, and create AI assistants and voice agents. We do this for any industry, and we start by learning how your work is done.", "l": [["All our services", "/services"]], "n": ["What can you automate?", "What have you built?", "How does a project start?"]}, {"id": "dev", "k": [[3, "agentic dev"], [2, "\\b(build|develop|make|create)\\b.*\\b(software|platform|saas|product|system|website)\\b"], [2, "\\bsoftware\\b|\\bsaas\\b|\\bmvp\\b"], [1, "\\bcoding\\b|\\bdevelopment\\b"]], "a": "Our engineers lead a team of AI agents that plan, write, test and review code, for any field or idea. An engineer approves every release. We build our own platforms this way.", "l": [["Agentic Development", "/services/agentic-development"]], "n": ["Do we own the code?", "What does it cost?", "What have you built?"]}, {"id": "setup", "k": [[3, "agentic setup|boot ?camp|cohort"], [3, "\\b(own|my|our)\\b.*\\bagent team\\b"], [2, "\\b(train|teach|set ?up)\\b.*\\b(team|agents?|developers?)\\b"]], "a": "In the Agent Team Bootcamp you set up an AI agent team in your own repository, with the rules, tests and guardrails we use ourselves. Cohorts are small, so book a call and we'll tell you the next dates.", "l": [["Agent Team Bootcamp", "/services/agent-bootcamp"], ["Book a call", "/book"]], "n": ["What is agentic development?", "What does it cost?"]}, {"id": "auto", "k": [[3, "automat|workflow"], [2, "\\b(follow.?ups?|reminders?|data entry|paperwork|invoices?|enquir|inquir|leads?|repetitive|routine)\\b"]], "a": "Any workflow, in any industry. If your team can show us how the work is done, we can train AI agents on it and build the workflow around your tools. Many teams start with enquiries, quotes or reports, but yours can be something else entirely.", "l": [["AI Automation & Workflows", "/services/ai-automation"]], "n": ["Do you work in my industry?", "Which task should we start with?", "Is our data safe?"]}, {"id": "first", "k": [[4, "\\b(which|what)\\b.*\\b(first|start with)\\b"], [3, "where (do|should) (we|i) (start|begin)"]], "a": "Start with work that happens often, follows the same steps and takes real time. We list those tasks with you and pick the one with the biggest payoff.", "l": [["Take the AI readiness check", "/ai-readiness"], ["Book a call", "/book"]], "n": ["How does a project start?", "What does it cost?"]}, {"id": "voice", "k": [[3, "\\bvoice\\b|\\bphone\\b|\\bcalls\\b|receptionist|front desk"], [2, "\\b(clinic|patient|healthcare|doctor|dental|hospital)s?\\b"], [1, "answer.*\\bcall"]], "a": "A voice agent answers when your front desk is busy or closed, books and moves visits, and says that it's AI. Healthcare is our focus, where clinical questions always go to your staff, and we can train one for any business that takes calls.", "l": [["Healthcare Voice Agents", "/services/voice-agents"]], "n": ["Can I hear a voice agent?", "What about HIPAA?", "What does it cost?"]}, {"id": "hear", "k": [[5, "\\b(hear|listen|demo|sample|try)\\b.*\\b(it|voice|agent|call|bot)\\b"], [4, "\\bdemo\\b"], [6, "talk to (it|a voice|the voice|your (voice|ai)|an ai)\\b"]], "a": "Yes, you can talk to one now. Our live demo takes about two minutes. It asks for your name and phone number, and sends you a code first.", "l": [["Try the live demo", "https://ai.onpointnexus.com/"], ["Book a call", "/book"]], "n": ["How do voice agents work?", "What about HIPAA?"]}, {"id": "assist", "k": [[3, "\\bassistants?\\b|chat ?bots?"], [2, "\\bwhatsapp\\b|customer (support|service|questions)"]], "a": "We build assistants that answer questions, book appointments, prepare documents and follow up. They use only your approved information and hand over to a person when unsure.", "l": [["AI Assistants & Agents", "/services/ai-agents"]], "n": ["Which tools do you work with?", "Is our data safe?"]}, {"id": "tools", "k": [[3, "integrat|\\bconnect\\b"], [3, "\\btools?\\b|\\bcrm\\b|\\bzoho\\b|\\btally\\b|quickbooks|gmail|google workspace|microsoft|office 365|\\bslack\\b|hubspot|salesforce"], [3, "replace.*(software|tools?|systems?)"]], "a": "We work with the tools you already use, such as Google Workspace, Microsoft 365, WhatsApp, your CRM, Zoho, Tally and QuickBooks. If yours isn't here, we'll look at how to connect it. You don't need to replace your software.", "l": [["AI Integration", "/services/ai-integration"]], "n": ["What can you automate?", "Is our data safe?"]}, {"id": "dash", "k": [[3, "dash ?boards?|analytics|\\breports?\\b|\\breporting\\b|\\bkpis?\\b"]], "a": "We bring the numbers from your tools into one dashboard that updates itself, with AI summaries of what changed and what needs attention.", "l": [["Data & Dashboards", "/services/data-dashboards"]], "n": ["What can you automate?", "What does it cost?"]}, {"id": "apps", "k": [[3, "\\bapps?\\b|\\bmobile\\b|\\bios\\b|android|web platform"], [2, "\\bcustom\\b"], [4, "take over|existing app"]], "a": "We design and build web platforms, SaaS products and mobile apps. We can also take over an existing app: we review the code first, then improve it step by step.", "l": [["Custom Software & Mobile Apps", "/services/custom-software"]], "n": ["Do we own the code?", "What does it cost?"]}, {"id": "own", "k": [[5, "\\bown\\b.*\\bcode\\b|\\bcode\\b.*\\bown|\\bip\\b|intellectual property|source code"]], "a": "Yes. You own everything we build for you, and we hand over the code and documentation.", "l": [["Custom Software & Mobile Apps", "/services/custom-software"]], "n": ["What does it cost?", "How does a project start?"]}, {"id": "staff", "k": [[3, "\\b(dedicated|hire|outsourc\\w*|staff aug\\w*)\\b"], [2, "\\b(engineers?|developers?)\\b"], [3, "time ?zones?"]], "a": "Our engineers can join your team, work in your tools and overlap with your working day. You interview and choose who joins.", "l": [["Dedicated Engineers", "/services/dedicated-engineers"]], "n": ["What does it cost?", "How does a project start?"]}, {"id": "price", "k": [[5, "\\b(price|prices|pricing|cost|costs|charge|charges|fee|fees|rate|rates|budget|quote|expensive|cheap|how much)\\b"]], "a": "It depends on what we build. After a strategy session we send a written proposal with a fixed scope, so you know the cost before anything starts.", "l": [["Book a strategy session", "/book"]], "n": ["How does a project start?", "What happens on the call?"]}, {"id": "how", "k": [[4, "how (does|do|would|will|can) (a |the |it|this|we|you|your|our|my)?.*\\b(project|process|start|begin|work together)\\b|how (does|do) (it|this|you) work"], [3, "\\bprocess\\b|\\bsteps?\\b|get(ting)? started"]], "a": "Three steps. Audit: we find the first thing to fix. Build: we run one real piece of work through AI. Evolve: we add the next one. You approve each step before we move on.", "l": [["How we work", "/how-we-work"], ["Book a call", "/book"]], "n": ["What happens on the call?", "What does it cost?"]}, {"id": "call", "k": [[4, "\\b(book|schedule|arrange)\\b.*\\b(call|meeting|session|time)\\b"], [4, "strategy session|happens? (on|in) (the|a) call"], [3, "\\b(talk|speak|meet|meeting)\\b"], [2, "\\bbook\\b|\\bcalendar\\b"]], "a": "It's 30 minutes with our founder. We look at the task that costs you the most time. If it's a fit, we send a written proposal with scope and cost.", "l": [["Pick a time", "/book"]], "n": ["What does it cost?", "How does a project start?"]}, {"id": "safe", "k": [[4, "\\b(safe|safety|secure|security|privacy|private|gdpr|dpdp|confidential)\\b"], [2, "\\bdata\\b"], [2, "\\blogs?\\b"]], "a": "Before we build, we agree with you in writing what data the AI may use, where it runs, what is logged and which rules apply, such as HIPAA, GDPR or India's DPDP Act.", "l": [["Data & security", "/security"]], "n": ["Will our data train AI models?", "Can it run on our own servers?"]}, {"id": "hipaa", "k": [[6, "hipaa"]], "a": "Before any patient information is used, we agree with you in writing which rules apply, which tools may handle it and what is recorded.", "l": [["Data & security", "/security"]], "n": ["How do voice agents work?", "Will our data train AI models?"]}, {"id": "train", "k": [[6, "\\btrain\\w*\\b.*\\b(ai|models?|data)\\b.*|\\bdata\\b.*\\btrain"]], "a": "We choose AI services and settings with you, and use the options that keep your data out of model training where the provider offers them.", "l": [["Data & security", "/security"]], "n": ["Can it run on our own servers?", "Who approves what the AI does?"]}, {"id": "where", "k": [[5, "\\b(own|private|on.?prem\\w*|our|my)\\b.*\\b(servers?|cloud|network|hardware)\\b"], [3, "\\baws\\b|\\bazure\\b|google cloud|\\bhosting\\b|\\bhosted\\b"]], "a": "Yes. It can run in your own AWS, Google Cloud or Azure account, or on your own servers. Where needed, we use private AI models that never leave your network.", "l": [["How we work", "/how-we-work"]], "n": ["Is our data safe?", "What does it cost?"]}, {"id": "approve", "k": [[5, "\\b(approve|approves|approval|in control|in charge|mistakes?|goes wrong|go wrong|wrong)\\b"]], "a": "A person on your team approves anything that involves money, records, customers or releases. We set up logs, so you can see what happened and when.", "l": [["How we work", "/how-we-work"]], "n": ["Is our data safe?", "Will AI replace my people?"]}, {"id": "replace", "k": [[5, "replace.*(people|staff|team|jobs?|employees|humans?|us|me)\\b|\\b(lose|losing)\\b.*\\bjobs?\\b"]], "a": "No. AI takes the repetitive work, and a person approves anything important.", "l": [["How we work", "/how-we-work"]], "n": ["Who approves what the AI does?", "What can you automate?"]}, {"id": "work", "k": [[3, "case stud|portfolio|\\bexamples?\\b|\\bprojects\\b|\\bclients?\\b|\\bcustomers\\b.*\\bhave you|references?"], [4, "\\bhave you (built|made|done)|you('ve| have) built|past work|your work"], [2, "\\bexperience\\b"]], "a": "We've shipped more than 130 systems since 2021. Two recent ones: People OS, our own HR and payroll product built with AI agents, and a working prototype that takes a bid from tender to ready to approve. They're examples, not limits.", "l": [["See our work", "/work"]], "n": ["Do you work in my industry?", "Tell me about People OS", "Tell me about bid automation"]}, {"id": "pos", "k": [[6, "people ?os"], [4, "\\bhr\\b|\\bhrms\\b|payroll"]], "a": "People OS is our own HR and payroll product for companies in India. A team of AI agents, led by our engineers, took it from a written requirement to a working system.", "l": [["Read the case study", "/work/people-os"]], "n": ["Tell me about bid automation", "What is agentic development?"]}, {"id": "bid", "k": [[6, "\\bbids?\\b|\\btenders?\\b|\\brfqs?\\b|\\brfps?\\b"]], "a": "It's a working prototype. Ten AI agents do the reading, research and paperwork for a bid, and three decisions stay with your people. The same way of working can be shaped to other work.", "l": [["Read the case study", "/work/bid-process-automation"]], "n": ["Tell me about People OS", "What does it cost?"]}, {"id": "products", "k": [[5, "\\bproducts?\\b"], [6, "dine ?point|pulse ?work|\\bpulse\\b|ad ?point"]], "a": "Our own products are People OS for HR and payroll, DinePoint, an AI menu for restaurants, and PulseWork OS, one workspace for a team's day. AdPoint, for advertising, is on its way.", "l": [["See our products", "/products"]], "n": ["Tell me about People OS", "What have you built?"]}, {"id": "exp", "k": [[9, "\\b(have|had|did) you (ever )?(work\\w*|built|done|made|help\\w*)\\b.*\\b(in|for|with|a|an)\\b|\\b(experience|expertise|expert|experts|specialis\\w*|specializ\\w*)\\b.*\\b(in|with)\\b"]], "a": "Our Work page shows what we've built so far. If your field isn't there, that's no limit: we learn how your work is done, train AI agents on it and build what you need.", "l": [["See our work", "/work"], ["Tell us about your work", "/book"]], "n": ["What can you automate?", "How does a project start?", "What does it cost?"]}, {"id": "industry", "k": [[4, "\\b(industry|industries|domains?|sectors?|niche|vertical|line of (work|business))\\b"], [4, "\\b(work|working) (in|for)\\b"], [4, "\\b(i|we) (run|own|manage|make|sell|am a|are a)\\b|\\bi'm a\\b|\\bwe're a\\b"], [1, "\\b(my|our|any|every|other) (kind of |type of )?(business|company|firm|field|shop|store|factory)\\b"], [2, "\\b(logistics|transport|shipping|retail|e-?commerce|legal|law|lawyers?|accounting|accountants?|finance|banking|insurance|construction|builders?|architects?|education|schools?|colleges?|coaching|hospitality|hotels?|resorts?|restaurants?|farming|farms?|agriculture|travel|tourism|energy|solar|textiles?|garments?|fashion|pharma|pharmacy|ngo|non-?profits?|government|automotive|media|advertising|marketing|salons?|gyms?|fitness|shops?|stores?|factory|factories|manufacturing|warehouses?|real estate|property|telecom|mining|jewell?ery|bakery|food|events?|recruitment|sports|gaming|music)\\b"]], "a": "Yes. We build AI agents and automated workflows for any industry. We start by learning how your work is done, then train the agents on it. Our case studies are examples, not limits, and if your field is new to us, we'll tell you.", "l": [["Tell us about your work", "/book"]], "n": ["What can you automate?", "How does a project start?", "What does it cost?"]}, {"id": "scale", "k": [[6, "scale ?os"]], "a": "ScaleOS is how we put AI to work across a business: your tools connected, routine work automated, live numbers for leaders and assistants for every team. You start with the part that matters most.", "l": [["ScaleOS", "/scaleos"]], "n": ["What can you automate?", "What does it cost?"]}, {"id": "where_are", "k": [[4, "\\b(where|which (city|country))\\b.*\\b(you|based|located|office|onpoint)\\b"], [4, "\\boffices?\\b|\\blocation\\b|\\baddress\\b"]], "a": "We have offices in Dallas, Pointe-Claire, Mumbai, Pune and Kolhapur.", "l": [["About us", "/about"]], "n": ["Who runs OnPoint?", "How do I contact you?"]}, {"id": "who", "k": [[4, "\\bfounder\\b|\\bceo\\b|\\bvikas\\b|who (runs|owns|started|leads|is behind)"], [5, "how many (people|employees|engineers)|about (you|onpoint|the company)|who are you\\b.*(company|onpoint)|how big|\\bteam size\\b"]], "a": "Vikas Sawant founded OnPoint Nexus in 2021, after building software for years himself. The team is 35+ engineers, designers and AI specialists.", "l": [["About us", "/about"], ["Book a call with our founder", "/book"]], "n": ["Where are your offices?", "What have you built?"]}, {"id": "contact", "k": [[5, "\\b(contact|email|e-mail|reach|mail)\\b"], [4, "(human|person|someone|real)\\b.*\\b(talk|speak|chat)|(talk|speak|chat)\\b.*\\b(human|person|someone)"]], "a": "You can email hello@onpointnexus.com, or pick a time for a call with our founder.", "l": [["Pick a time", "/book"], ["Email us", "mailto:hello@onpointnexus.com"]], "n": ["What happens on the call?", "Where are your offices?"]}, {"id": "jobs", "k": [[6, "\\bwork (for|at) you\\b"], [5, "\\b(career|careers|vacanc\\w*|internship|hiring|job openings?|apply)\\b"], [3, "\\bjobs?\\b"]], "a": "Our open roles are on the careers page.", "l": [["Careers", "/careers"]], "n": ["Who runs OnPoint?"]}, {"id": "ready", "k": [[5, "\\bready\\b|readiness|\\bquiz\\b"]], "a": "Take the AI readiness check. It's eight quick questions, about two minutes, and you'll get a score and a suggested first step.", "l": [["Start the check", "/ai-readiness"]], "n": ["Which task should we start with?", "How does a project start?"]}, {"id": "bot", "k": [[6, "\\bare you (a |an )?(real|human|person|robot|bot|ai|machine)|who (is|are) (point|you)\\b|what are you\\b|chatgpt|your name"]], "a": "I'm Point, OnPoint's AI assistant. I'm not a person. I answer from prepared text taken from this site, and I can point you to a real person.", "l": [["Book a call", "/book"]], "n": ["What can you automate?", "Who runs OnPoint?"]}, {"id": "hi", "k": [[1, "^\\s*(hi|hello|hey|namaste|good (morning|afternoon|evening))\\b"]], "a": "Hello! What would you like to know?", "l": [], "n": ["What can you automate?", "How does a project start?", "What does it cost?"]}, {"id": "thanks", "k": [[3, "\\b(thanks|thank you|thank u|great|perfect)\\b"]], "a": "You're welcome. If you'd like to go further, a call with our founder is the best next step.", "l": [["Pick a time", "/book"]], "n": []}, {"id": "unknown", "k": [[9, "how (long|soon|fast|quickly)|\\btimeline\\b|\\bdeadline\\b|\\bdiscounts?\\b|\\brefunds?\\b|\\bguarantees?\\b|\\bemergency\\b|free trial"]], "a": "I don't have an answer to that, and I'd rather not guess. Our team can answer it on a call or by email.", "l": [["Pick a time", "/book"], ["Email us", "mailto:hello@onpointnexus.com"]], "n": ["What does it cost?", "How does a project start?"]}],MISS={"a": "I don't have a prepared answer for that. If it's something you'd like built or automated, we'd like to hear about it: we take on work in any industry, and we start by learning how yours works.", "l": [["Pick a time", "/book"], ["Email us", "mailto:hello@onpointnexus.com"]], "n": ["What can you automate?", "Do you work in my industry?", "What does it cost?"]},START=["What can you automate?", "Do you work in my industry?", "What have you built?", "Is our data safe?", "What does it cost?"];
var btn=document.getElementById('pt-btn'),box=document.getElementById('pt');if(!btn||!box)return;
var log=box.querySelector('.pt-log'),form=box.querySelector('.pt-form'),inp=form.querySelector('input'),back=null,begun=false,busy=0;
var calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
btn.hidden=false;document.querySelectorAll('[data-js]').forEach(function(x){x.hidden=false});
KB.forEach(function(e){e.k=e.k.map(function(p){return[p[0],new RegExp(p[1],'i')]})});
function find(q){var best=null,top=0;KB.forEach(function(e){var s=0;e.k.forEach(function(p){if(p[1].test(q))s+=p[0]});if(s>top){top=s;best=e}});return best&&best.a?best:MISS}
function el(t,c,x){var n=document.createElement(t);if(c)n.className=c;if(x)n.textContent=x;return n}
function end(){log.scrollTop=log.scrollHeight}
function chips(list){log.querySelectorAll('.qs').forEach(function(x){x.remove()});if(!list.length)return;var d=el('div','qs');list.forEach(function(q){var b=el('button','',q);b.type='button';b.setAttribute('data-q',q);d.appendChild(b)});log.appendChild(d)}
function say(e){log.appendChild(el('p','a',e.a));if(e.l.length){var g=el('div','go');e.l.forEach(function(l){var a=el('a','',l[0]);a.href=l[1];if(/^http/.test(l[1])){a.target='_blank';a.rel='noopener'}g.appendChild(a)});log.appendChild(g)}chips(e.n);end()}
function ask(q){q=(q||'').trim();if(!q)return;open();chips([]);log.appendChild(el('p','u',q));
 var w=el('p','a wait');w.setAttribute('aria-hidden','true');w.innerHTML='<i></i><i></i><i></i>';log.appendChild(w);end();busy++;box.classList.add('busy');
 setTimeout(function(){w.remove();if(!--busy)box.classList.remove('busy');say(find(q))},calm?0:650)}
function open(from){if(!box.hidden)return;back=from||document.activeElement;box.hidden=false;btn.setAttribute('aria-expanded','true');btn.classList.add('away');
 if(!begun){begun=true;log.appendChild(el('p','a',"Hi, I'm Point, OnPoint's AI assistant. What would you like to know?"));chips(START)}
 inp.focus({preventScroll:true})}
function shut(){if(box.hidden)return;box.hidden=true;btn.setAttribute('aria-expanded','false');dodge();if(back&&back.focus&&document.contains(back)&&back!==document.body)back.focus({preventScroll:true})}
btn.addEventListener('click',function(){open(btn)});
box.querySelector('.pt-x').addEventListener('click',shut);
document.addEventListener('keydown',function(ev){if(ev.key==='Escape'&&!box.hidden){ev.stopImmediatePropagation();shut()}},true);
form.addEventListener('submit',function(ev){ev.preventDefault();ask(inp.value);inp.value=''});
document.querySelectorAll('[data-ask]').forEach(function(f){f.addEventListener('submit',function(ev){ev.preventDefault();var i=f.querySelector('input');if(!i.value.trim()){i.focus();return}back=i;ask(i.value);i.value=''})});
document.addEventListener('click',function(ev){var t=ev.target.closest('[data-q],[data-point]');if(!t)return;if(t.hasAttribute('data-q')){ask(t.getAttribute('data-q'));inp.focus({preventScroll:true})}else open(t)});
/* the floating button steps aside when it would cover a button, a field or the calendar, or when Point is already on screen */
var avoid=[].slice.call(document.querySelectorAll('main a.btn,main .tlink,main button,main input,main select,main textarea,main summary,main iframe,.ft a,.ft button')),fin=document.querySelector('.fin');
function dodge(){if(!box.hidden)return;if(document.activeElement===btn){btn.classList.remove('away');return}
 var h=innerHeight,w=innerWidth,bw=btn.offsetWidth||64,bh=btn.offsetHeight||64,r={l:w-bw-30,t:h-bh-30},hide=false;
 if(fin){var f=fin.getBoundingClientRect();hide=f.top<h*.75&&f.bottom>h*.3}
 for(var i=0;!hide&&i<avoid.length;i++){var b=avoid[i].getBoundingClientRect();if(b.width&&b.right>r.l&&b.bottom>r.t&&b.top<h)hide=true}
 btn.classList.toggle('away',hide)}
var due=false;function soon(){if(!due){due=true;requestAnimationFrame(function(){due=false;dodge()})}}
addEventListener('scroll',soon,{passive:true});addEventListener('resize',soon);addEventListener('load',soon);btn.addEventListener('blur',soon);dodge();
/* eyes follow the pointer */
if(!calm&&matchMedia('(hover:hover)').matches){var eyes=[].slice.call(document.querySelectorAll('.eyes')),mx=0,my=0,mv=false;
 document.addEventListener('mousemove',function(ev){mx=ev.clientX;my=ev.clientY;if(mv)return;mv=true;requestAnimationFrame(function(){mv=false;eyes.forEach(function(x){var b=x.parentNode.getBoundingClientRect();if(!b.width||b.bottom<0||b.top>innerHeight)return;var dx=mx-(b.left+b.width/2),dy=my-(b.top+b.height*.4),d=Math.hypot(dx,dy)||1,k=Math.min(1,d/220)*b.width*.045;x.style.setProperty('--px',(dx/d*k).toFixed(1)+'px');x.style.setProperty('--py',(dy/d*k*.6).toFixed(1)+'px')})})},{passive:true})}
})();
