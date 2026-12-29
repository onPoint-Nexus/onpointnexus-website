"""Animated scenes: Point and the crew act out a story, one step at a time.
A film is a row of still picture sheets (images/crew/seq), drawn frame by frame on a canvas. No video is used, because phones, apps and low-power modes
can refuse to start one. A film has equal steps (S seconds): the first part of a step acts, the last part (from A) loops quietly until the next step.
Cyan and white are agents. Amber is always a person deciding. With reduced motion a still picture and a Play button show, and nothing moves until it is pressed."""
import html
from nx_play import MK
e = html.escape
S, A = 3.5, 2.25

CSS = r"""
/* scenes */
.fm .pl-st{padding:0;min-height:0;aspect-ratio:8/5;background:#04202B;display:block}.fm .pl-st::before{display:none}
.sq{display:block;position:relative;overflow:hidden}.sq>*{position:absolute;inset:0;width:100%!important;height:100%!important;object-fit:cover;object-position:var(--op,50% 50%);display:block;margin:0;border-radius:0!important}.sq canvas{opacity:0}.sq canvas.on{opacity:1}
.fm .sq{position:absolute;inset:0;--op:50% 42%}
.fm .pl-ex{z-index:2}.fm .pl-b{z-index:2;background:rgba(7,28,36,.55)}
.fm-c{position:absolute;left:22px;bottom:22px;z-index:2;display:grid;align-items:end;justify-items:start;max-width:calc(100% - 44px)}
.fm-c .k{grid-area:1/1;color:#fff;font-size:15px;line-height:1.45;width:max-content;max-width:100%;background:rgba(16,54,68,.94);box-shadow:0 14px 40px rgba(0,0,0,.35);opacity:0;visibility:hidden;transform:translateY(8px);transition:opacity .3s,transform .4s,visibility .3s}
.fm-c .k.p{background:rgba(64,49,17,.96)}.fm-c .k.on{opacity:1;visibility:visible;transform:none;transition-delay:.45s}.fm:not(.run) .fm-c .k:first-child{opacity:1;visibility:visible;transform:none}
.fm-c .k .r{padding-left:14px}
/* the pinned scene on the home page: scrolling moves the work along */
.pin{display:block}.pin .pl-l{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:0 18px;margin-top:22px}
.pin .pl-s{display:block;padding:14px 0 0;border-top-color:rgba(255,255,255,.18)}.pin .pl-s .mk{margin:0 0 10px}.pin .pl-s b{font-size:16px;line-height:1.35}.pin .pl-s small{margin-top:4px;font-size:14.5px}
.pin.run:not(.flat){height:calc(100vh + 270vh)}.pin.run:not(.flat) .pin-s{position:sticky;top:76px;height:calc(100vh - 76px);height:calc(100svh - 76px);display:flex;flex-direction:column;justify-content:center;padding:14px 0}
.pin.run:not(.flat) .pl-st{aspect-ratio:auto;flex:0 1 640px;min-height:260px}.pin.run:not(.flat) .pl-s.now i{animation:none}
/* a loop on its own */
.lp{position:relative}
.lp-b{position:absolute;right:12px;top:12px;z-index:3;width:44px;height:44px;border:0;border-radius:50%;background:rgba(7,28,36,.6);color:#fff;display:grid;place-items:center;cursor:pointer}.lp-b:hover{background:rgba(7,28,36,.85)}.lp-b svg{width:14px;height:14px;fill:currentColor}.lp-b[hidden]{display:none}
/* nothing moves until this is pressed */
.pl .pl-b.big,.lp .lp-b.big{white-space:nowrap;right:auto;left:50%;top:50%;transform:translate(-50%,-50%);width:auto;height:56px;padding:0 26px 0 22px;border-radius:999px;background:#fff;color:var(--ink);display:inline-flex;align-items:center;gap:12px;font:500 17px var(--b);box-shadow:0 14px 40px rgba(0,0,0,.3);z-index:4}.pl-b.big:hover,.lp-b.big:hover{background:#E8F6FA}.pl-b.big svg,.lp-b.big svg{width:16px;height:16px}.lp .lp-b.big.sm{height:48px;padding:0 20px 0 17px;font-size:15px}.svcw.lp .lp-b.big{top:0;margin-top:28.1%}.hv.lp .lp-b.big{top:66%}
.svcw{position:relative;display:flex}.svcw>.try{position:absolute;right:30px;bottom:30px;z-index:2}.svcw .svc.pics .tx .tlink{margin-top:auto}.svcw>.card{flex:1 1 auto;min-width:0}.svcw .pic{background:#04202B!important}.svcw .pic .sq{width:100%;height:100%;--op:50% 38%}
.hv.hp .sq{width:100%;border-radius:32px;aspect-ratio:1240/1040}.hv .lp-b{right:16px;top:16px;background:rgba(7,28,36,.45)}.hv .lp-b svg{position:static;width:14px;height:14px}.hv .lp-b.big svg{width:16px;height:16px}
/* labels sit on the edge of the picture, clear of the characters */
.hp .hp-chip.c0,.hp.p43 .hp-chip.c0{left:22px;top:-20px}.hp .hp-chip.c1,.hp.p43 .hp-chip.c1{right:-18px;top:8%}
/* the crew: tap one to go closer */
.cw{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,360px);gap:44px;align-items:center}
.cw-st{position:relative;border-radius:28px;overflow:hidden;background:#04202B;aspect-ratio:3/2}.cw-st img,.cw-st canvas{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block}.cw-st canvas{opacity:0}.cw-st canvas.on{opacity:1}.cw-st canvas[hidden]{display:none}
.cw-h{position:absolute;transform:translate(-50%,-50%);width:14%;height:44%;border:0;border-radius:22px;background:none;cursor:pointer;padding:0}.cw-h:hover{background:rgba(143,214,230,.10)}.cw-h:focus-visible{outline:3px solid #fff;outline-offset:-3px}
.cw-st.in .cw-h{display:none}.cw-x{position:absolute;left:16px;top:16px;z-index:2;height:44px;padding:0 18px;border:0;border-radius:999px;background:#fff;color:var(--ink);font:500 14px var(--b);cursor:pointer}.cw-x[hidden]{display:none}
.cw-l{list-style:none;margin:0;padding:0}.cw-l button{display:grid;grid-template-columns:18px minmax(0,1fr);gap:0 14px;width:100%;padding:15px 0;border:0;border-top:1px solid var(--line);background:none;text-align:left;font:inherit;cursor:pointer;color:var(--body)}
.cw-l .mk{margin:8px 0 0;justify-self:center}.cw-l b{display:block;font-weight:500;font-size:17px;color:var(--ink)}.cw-l small{display:block;font-size:15px;line-height:1.5}.cw-l button:hover b,.cw-l button[aria-pressed=true] b{color:var(--accent)}.cw-l button[aria-pressed=true]{border-top-color:var(--accent);box-shadow:inset 0 1px var(--accent)}
@media (max-width:1100px){.fm .pl-r{order:-1}.pin.run:not(.flat) .pin-s .pl-l{order:2}.cw{grid-template-columns:minmax(0,1fr);gap:20px}.cw-l{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 24px}}
/* phones: labels sit under the picture, never over a character */
@media (max-width:380px){.svcw:has(>.try) .svc.pics .tx{padding-bottom:70px}.svcw>.try{right:auto!important;left:22px}}@media (max-width:760px){.svcw>.try{right:22px;bottom:24px}.pl.fm .pl-b.big{top:36%}.hv.lp .lp-b.big{top:0;margin-top:51%}.hv.hp{display:flex;flex-direction:column;gap:10px}.hp .hp-chip,.hp .hp-chip.c0,.hp .hp-chip.c1,.hp.p43 .hp-chip.c0,.hp.p43 .hp-chip.c1{position:static;align-self:flex-start;box-shadow:none;background:var(--alt)}.hv.hp .call-ok{position:static;box-shadow:none}.hp.p43 img{aspect-ratio:3/2;object-position:50% 20%}
.fm .pl-ex.wd{display:none}.fm .pl-st,.pin.run:not(.flat) .pl-st{aspect-ratio:1/1;min-height:0;padding:0}.fm .sq{height:72%;bottom:auto;-webkit-mask-image:linear-gradient(#000 80%,transparent);mask-image:linear-gradient(#000 80%,transparent)}.fm-c{left:12px;bottom:12px;max-width:calc(100% - 24px)}
.pin .pl-l{grid-template-columns:minmax(0,1fr)}.pin.run:not(.flat) .pl-l{margin-top:18px;min-height:96px}.pin.run:not(.flat) .pl-l li{grid-area:1/1;opacity:0;visibility:hidden;transition:opacity .3s}.pin.run:not(.flat) .pl-l li.now{opacity:1;visibility:visible}.pin.run:not(.flat) .pl-s{border:0;padding:0}.pin.run:not(.flat) .pl-s i{display:none}.pin.run:not(.flat) .pl-s b{font-size:20px}.pin.run:not(.flat) .pl-s small{font-size:16px}.pin.run:not(.flat) .pl-s .mk{display:none}
.pin.run:not(.flat) .pl-st{flex:0 1 auto;aspect-ratio:1/1;max-height:58vh;min-height:0}.pin.run:not(.flat){height:calc(100vh + 240vh)}
.pin-d{display:flex!important}.cw-st{aspect-ratio:4/3;border-radius:22px}.cw-l{grid-template-columns:minmax(0,1fr)}.hv.hp .sq{border-radius:24px;aspect-ratio:1240/780;--op:50% 30%}}
.pin-d{display:none;gap:6px;margin-top:14px}.pin-d u{flex:1;height:3px;border-radius:3px;background:rgba(255,255,255,.18)}.pin-d u.on{background:var(--node)}.pin:not(.run) .pin-d,.pin.flat .pin-d{display:none!important}
@media (max-height:620px) and (min-width:761px){.pin.run:not(.flat) .pl-s small{display:none}}
"""

JS = r"""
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
/* loops on their own */
document.querySelectorAll('[data-loop]').forEach(function(c){var v=seq(c),b=c.closest('.lp').querySelector('.lp-b'),off=calm,vis=false;
 function look(){b.classList.toggle('big',calm);b.classList.toggle('sm',calm&&c.width<600);b.innerHTML=(off?PLA:PAU)+(calm?'Play':'');b.setAttribute('aria-label',off?'Play the animation':'Pause the animation')}
 function run(){vis&&!off?v.play():v.pause()}
 v.tick=function(){if(v.t>=v.len)v.t-=v.len};b.hidden=false;look();b.addEventListener('click',function(){if(calm)return wake();off=!off;look();run()});waiting.push(function(){off=false;look();run()});
 nearby(c,function(){v.load()});new IntersectionObserver(function(es){vis=es[es.length-1].isIntersecting;run()},{threshold:.35}).observe(c)});
/* the crew: tap one to go closer */
document.querySelectorAll('[data-crew]').forEach(function(c){var stg=c.querySelector('.cw-st'),cv=[].slice.call(c.querySelectorAll('canvas')),vs=cv.map(seq),hs=[].slice.call(c.querySelectorAll('.cw-h')),bs=[].slice.call(c.querySelectorAll('.cw-l button')),x=c.querySelector('.cw-x'),cur=-1,seen=true;
 vs.forEach(function(v){v.tick=function(){if(v.t>=2.625)v.t=1.375}});
 function show(i,from){cur=i;vs.forEach(function(v,j){if(j!==i){v.pause();cv[j].hidden=true}});bs.forEach(function(b,j){b.setAttribute('aria-pressed',j===i)});stg.classList.toggle('in',i>=0);x.hidden=i<0;if(i<0)return;
  var v=vs[i];cv[i].hidden=false;if(calm)v.show(1.4);else{v.t=0;v.play()}
  if(from==='list'&&innerWidth<1101){var r=stg.getBoundingClientRect();if(r.top<76||r.bottom>innerHeight)scrollTo({top:scrollY+r.top-90,behavior:reduce?'auto':'smooth'})}}
 bs.forEach(function(b,i){b.addEventListener('click',function(){show(cur===i?-1:i,'list')})});hs.forEach(function(h,i){h.addEventListener('click',function(){show(i);x.focus({preventScroll:true})})});x.addEventListener('click',function(){var i=cur;show(-1);hs[i]&&hs[i].focus({preventScroll:true})});
 nearby(c,function(){vs.forEach(function(v){v.load()})});new IntersectionObserver(function(es){if(cur<0||calm)return;es[es.length-1].isIntersecting?vs[cur].play():vs[cur].pause()}).observe(stg)});
"""


SEQ = {"s": (480, 300, 28, 4), "film": (800, 500, 14, 2), "crew": (750, 500, 14, 2), "hero": (720, 604, 10, 2)}  # width, height, pictures a sheet, columns; see seq.py


def canvas(name, kind, frames, more=""):
    w, h, p, c = SEQ[kind]
    return f'<canvas data-seq="/images/crew/seq/{name}" data-n="{frames}" data-p="{p}" data-c="{c}" width="{w}" height="{h}" aria-hidden="true"{more}></canvas>'


LAZY = ' loading="lazy"'


def poster(name, w, h, eager=False):
    return f'<img src="{src(name)}" alt="" width="{w}" height="{h}"{LAZY if not eager else ""}>'


def src(n):
    return f"/images/crew/{n}.webp"


def card(kind, t, d="", r=""):
    return f'<div class="k{" p" if kind == "p" else ""}">{MK(kind)}<div><b>{t}</b>{f"<small>{d}</small>" if d else ""}</div>{f"<span class=r>{r}</span>" if r else ""}</div>'


def film(name, steps, cards, label, ex="Example", pin=False, size=(960, 600)):
    """steps: (kind, title, detail), as in play(). cards: one (kind, title, detail, state) for each step."""
    assert len(steps) == len(cards), name
    li = "".join(f'<li><button type="button" class="pl-s">{MK(k)}<span><b>{t}</b><small><span>{d}</span></small></span><i></i></button></li>' for k, t, d in steps)
    ol = f'<ol class="pl-l">{li}</ol>'
    stage = (f'<div class="pl-r pl-st"><div role="img" aria-label="{e(label)}"><span class="sq">{poster(name, *size)}{canvas(name, "film", 56 * len(steps))}</span>'
             f'<div class="fm-c">{"".join(card(*c) for c in cards)}</div></div><span class="pl-ex{"" if ex == "Example" else " wd"}">{ex}</span><button class="pl-b" type="button" hidden></button></div>')
    if pin:
        return f'<div class="pl fm pin" data-film="{name}"><div class="pin-s">{stage}<div class="pin-d" aria-hidden="true">{"<u></u>" * len(steps)}</div>{ol}</div></div>'
    return f'<div class="pl fm rv" data-film="{name}">{ol}{stage}</div>'


def loop(name, w=640, h=400, eager=False):
    """A short loop. Wrap it in .lp, with loop_btn() beside it."""
    kind = "hero" if name == "hero" else "s"
    return f'<span class="sq">{poster(name, w, h, name == "hero")}{canvas(name, kind, 40 if name == "hero" else 336, " data-loop")}</span>'


def loop_btn():
    return '<button class="lp-b" type="button" aria-label="Pause the animation" hidden></button>'


CREW = [  # file, name, line, spot x%, spot y%, kind
    ("point", "Point", "Takes your request and hands out the work.", "ai"),
    ("spec", "Planning agent", "Writes the spec, and your team reviews it.", "ai"),
    ("build", "Builder agents", "Write the code, several at the same time.", "ai"),
    ("test", "Testing agent", "Checks every change before anyone sees it.", "ai"),
    ("ship", "Release agent", "Puts the approved version live.", "ai"),
    ("person", "Your team", "Decides. Nothing goes live without a yes.", "p")]
SPOT = {"point": (42.4, 51), "spec": (16.8, 50), "build": (30, 46), "test": (71, 46), "ship": (83.6, 50), "person": (58.4, 52)}


def crew():
    vids = "".join(canvas("crew_" + f, "crew", 42, " hidden") for f, *_ in CREW)
    hot = "".join(f'<button class="cw-h" type="button" style="left:{SPOT[f][0]}%;top:{SPOT[f][1]}%" aria-label="Go closer: {n}"></button>' for f, n, d, k in CREW)
    li = "".join(f'<li><button type="button" aria-pressed="false">{MK(k)}<span><b>{n}</b><small>{d}</small></span></button></li>' for f, n, d, k in CREW)
    return (f'<div class="cw rv" data-crew><div class="cw-st"><img src="{src("crew")}" alt="Point and the crew: a planning agent, a builder agent, a testing agent and a release agent, with a person from your team in the middle" width="1080" height="720" loading="lazy">{vids}{hot}'
            f'<button class="cw-x" type="button" hidden>See the whole crew</button></div><ul class="cw-l">{li}</ul></div>')


# ---------------------------------------------------------------- what each scene says while it plays
CARDS = {
    "build": [("sys", "“Customers should book online.”", "Your request"), ("ai", "Planning agent", "Spec: 4 screens, 9 rules", "Reviewed"), ("ai", "Three builder agents", "Backend, frontend and mobile"), ("ai", "Testing agent", "Every rule has a test", "Passed"), ("p", "Engineer's review", "Release 1.4", "Approved"), ("ai", "Online booking", "Ready for customers", "Live")],
    "setup": [("sys", "Your repository", "A real project, not an exercise"), ("ai", "Planner, builder, tester, reviewer", "Plugged into your tools, one by one"), ("ai", "Rule 1: no live customer data", "Rule 2: no change without a test"), ("ai", "First feature built", "Together, in a live session", "Tests passed"), ("p", "One change to review", "You learn what to look for", "Your call"), ("ai", "Your playbook", "For the rest of your team", "Saved")],
    "auto": [("sys", "New enquiry", "WhatsApp, 11:42 pm"), ("ai", "CRM record", "Name, need, phone", "Created"), ("ai", "3 free slots", "Tue, Wed, Thu"), ("ai", "Reply drafted", "In your tone"), ("p", "Your approval", "One tap to send", "Approved"), ("ai", "Dashboard", "Every step is there", "Updated")],
    "voice": [("sys", "Incoming call", "7:40 pm, front desk closed"), ("ai", "“Hello, this is the clinic's AI assistant.”", "How can I help?"), ("sys", "“I'd like to see a doctor about my knee.”", "The caller"), ("ai", "Thursday, 9:30", "From your calendar", "Booked"), ("p", "Question about medicine", "Passed to your nurse", "For your staff"), ("ai", "Morning summary", "1 visit booked, 1 question to answer", "Ready")],
    "bid": [("ai", "Intake, reading and research agents", "Every page, every requirement"), ("p", "Do we bid?", "Before anyone spends a day on it", "You decide"), ("ai", "Facts and solution agents", "From your rules and past work"), ("p", "Is this the right offer?", "The agents wait here", "Your expert decides"), ("ai", "Quantities, pricing and risk agents", "Each one checks the one before"), ("ai", "Documents agent", "The pack, in the customer's format"), ("p", "Price and sign-off", "Nothing is sent without this", "You decide"), ("ai", "Memory agent", "A better start for the next bid")],
    "pos": [("sys", "The requirement", "Twelve areas, from leave to exit"), ("p", "216 questions, answered", "Written down for every agent", "By people"), ("ai", "Small pieces, each with a test", "Leave rules, payslip, clock-in, letters, tax form"), ("ai", "Builder and testing agents", "Payroll checked against 50+ worked examples"), ("p", "Release payroll", "An engineer checks and signs", "Approved"), ("ai", "Part of People OS", "531 changes in the first ten days", "Merged")],
}
