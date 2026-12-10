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
 var f=document.querySelector('.fin .sweep path');if(f){var r=f.closest('.fin').getBoundingClientRect();var p=reduce?1:Math.max(0,Math.min(1,(vh-r.top)/(vh*.7)));f.style.strokeDashoffset=(1-p)*f.getTotalLength();var dot=document.querySelector('.fin .sweep .end');dot&&dot.classList.toggle('lit',p>.96)}
}
var q=false;addEventListener('scroll',function(){if(!q){q=true;requestAnimationFrame(function(){tick();q=false})}},{passive:true});
addEventListener('resize',function(){connector();tick()});
var fp=document.querySelector('.fin .sweep path');if(fp){var L=fp.getTotalLength();fp.style.strokeDasharray=L;fp.style.strokeDashoffset=L}
/* hero visual: connect, flow, toasts */
var hv=document.querySelector('.hv');
if(hv){var go=function(){hv.classList.add('on');setTimeout(function(){hv.classList.add('flowing')},reduce?0:1300);
 var ts=hv.querySelectorAll('.toast');if(reduce){ts.forEach(function(t){t.classList.add('show')});return}
 var k=0;function cyc(){ts.forEach(function(t,i){t.classList.toggle('show',i===k%ts.length||i===(k+1)%ts.length&&k>0)});k++}
 setTimeout(function(){cyc();setInterval(cyc,2600)},1900)};
 'IntersectionObserver' in window?new IntersectionObserver(function(es,o){if(es[0].isIntersecting){go();o.disconnect()}}).observe(hv):go()}
/* connector: from the hero point to the thread */
function connector(){var svg=document.querySelector('.connector'),core=document.querySelector('.hv .core'),first=document.querySelector('.t .t-line');if(!svg||!core||!first)return;
 var hb=svg.getBoundingClientRect(),c=core.getBoundingClientRect(),l=first.getBoundingClientRect(),v=document.querySelector('.hv').getBoundingClientRect();
 var x1=c.left+c.width/2-hb.left,y1=v.bottom-hb.top-v.height*.06,x2=l.left-hb.left,y2=hb.height;
 svg.setAttribute('viewBox','0 0 '+hb.width+' '+hb.height);
 svg.querySelector('path').setAttribute('d','M'+x1+' '+y1+' C '+x1+' '+(y1+(y2-y1)*.9)+', '+x2+' '+(y1+(y2-y1)*.1)+', '+x2+' '+y2)}
connector();tick();addEventListener('load',function(){connector();tick()});
/* work filter */
document.querySelectorAll('.filters button').forEach(function(b){b.addEventListener('click',function(){var f=b.getAttribute('data-f');document.querySelectorAll('.filters button').forEach(function(x){x.setAttribute('aria-pressed',x===b)});document.querySelectorAll('[data-cat]').forEach(function(c){c.hidden=!(f==='all'||c.getAttribute('data-cat').indexOf(f)>-1)})})});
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
var lf=document.getElementById('lead');
if(lf){lf.addEventListener('submit',function(ev){ev.preventDefault();var em=lf.querySelector('[name=email]').value.trim(),nm=lf.querySelector('[name=firstname]').value.trim(),st=lf.querySelector('.status');
 if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)){st.textContent='Please enter a valid email address.';return}
 st.textContent='Sending…';
 fetch('https://api.hsforms.com/submissions/v3/integration/submit/245765410/a0ee8aab-9c6a-454e-a87d-b0284d2a958d',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:[{name:'email',value:em},{name:'firstname',value:nm}],context:{pageUri:location.href,pageName:document.title}})})
 .then(function(r){if(!r.ok)throw 0;st.textContent='Thank you. Your plan is on its way to your inbox.';lf.reset();window.gtag&&gtag('event','generate_lead',{form:'readiness'})})
 .catch(function(){st.innerHTML='That didn’t go through. Please email <a href="mailto:hello@onpointnexus.com">hello@onpointnexus.com</a>.'})})}
})();
