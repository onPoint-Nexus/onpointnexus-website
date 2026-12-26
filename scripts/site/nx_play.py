"""Stepped diagrams: a list of steps beside a stage that plays them. Text stays real text; every example is marked as one.
A visitor can tap a step or pause. With reduced motion, or no script, the finished picture shows and nothing moves."""
import html, math
e = html.escape
MK = lambda k: f'<span class="mk {k}"></span>'

CSS = r"""
/* stepped diagrams */
.pl{display:grid;grid-template-columns:minmax(0,380px) minmax(0,1fr);gap:48px;align-items:center}
.pl-l{list-style:none;margin:0;padding:0}
.pl-s{position:relative;display:grid;grid-template-columns:18px minmax(0,1fr);gap:0 16px;width:100%;padding:15px 0;border:0;border-top:1px solid rgba(255,255,255,.12);background:none;text-align:left;font:inherit;color:#B9CBD2;cursor:pointer}
.pl-s .mk{margin:8px 0 0;align-self:start;justify-self:center}.pl-s .mk.sys{border-color:#8FA6AF}
.pl-s b{display:block;font-weight:500;font-size:17px;line-height:1.45;color:#fff}.pl-s small{display:block;font-size:15px;line-height:1.5;color:#B9CBD2}
.run .pl-s b{color:#9DB3BC;transition:color .3s}.run .pl-s.now b,.run .pl-s.done b,.run .pl-s:hover b{color:#fff}
.run .pl-s small{display:grid;grid-template-rows:0fr;transition:grid-template-rows .35s}.run .pl-s small>span{overflow:hidden}.run .pl-s.now small{grid-template-rows:1fr}
.pl-s i{position:absolute;left:0;top:-1px;height:2px;width:0;background:var(--node)}.run .pl-s.done i{width:100%;background:rgba(143,214,230,.45)}.run .pl-s.now i{width:100%;animation:plb var(--ms) linear}.run.hold .pl-s.now i{animation-play-state:paused}
@keyframes plb{from{width:0}}
.pl-st{position:relative;border-radius:28px;background:radial-gradient(120% 100% at 80% 0,#123B4A,#0B2733 62%);border:1px solid rgba(255,255,255,.1);min-height:470px;padding:62px 32px 32px;display:flex;align-items:center;justify-content:center;overflow:hidden}
.pl-st::before{content:"";position:absolute;inset:0;background-image:radial-gradient(rgba(143,214,230,.16) 1px,transparent 1.4px);background-size:26px 26px;-webkit-mask-image:linear-gradient(200deg,#000,transparent 60%);mask-image:linear-gradient(200deg,#000,transparent 60%)}
.pl-ex{position:absolute;left:28px;top:22px;font-size:14px;color:#9FDDEB}
.pl-b{position:absolute;right:14px;top:10px;height:44px;padding:0 16px 0 14px;border-radius:999px;border:0;background:none;color:#fff;font:500 14px var(--b);cursor:pointer;display:inline-flex;align-items:center;gap:8px}.pl-b:hover{background:rgba(255,255,255,.08)}
.pl-b svg{width:14px;height:14px;fill:currentColor}
.sc{position:relative;width:100%;max-width:640px;display:flex;flex-direction:column;gap:12px;color:#fff;font-size:15px;line-height:1.45}
.run [data-at]{opacity:0;transform:translateY(10px);transition:opacity .45s,transform .45s,border-color .4s,box-shadow .4s}.run [data-at].on{opacity:1;transform:none}
.pl:not(.run) [data-to]{display:none}
.k{display:flex;align-items:center;gap:12px;padding:13px 16px;border-radius:16px;background:#143B49;border:1px solid rgba(255,255,255,.1);min-width:0}
.k .mk{flex:none;margin:0 2px}.k>div:not(.bar){flex:1 1 auto;min-width:0}.wr .k>div{flex:none}.k b{display:block;font-weight:500}.k small{display:block;font-size:14px;line-height:1.4;color:#A9BEC6}.k .r{margin-left:auto;font-size:14px;color:#9FDDEB;white-space:nowrap}
.k.now{border-color:rgba(26,186,220,.8);box-shadow:0 0 0 4px rgba(26,186,220,.14)}
.k.p{background:#3A2E12;border-color:rgba(245,165,36,.45)}.k.p small,.k.p .r{color:#F2CF93}.k.p.now{border-color:var(--amber);box-shadow:0 0 0 4px rgba(245,165,36,.16)}
.k.ok .r,.ok{color:#8FE3BE}
.sw{display:grid;margin-left:auto;text-align:right;font-size:14px;white-space:nowrap}.sw>*{grid-area:1/1}.sw .w{color:#F2CF93}.sw .d{color:#8FE3BE}
.run .sw [data-to]{transform:none}
.bb{max-width:82%;padding:11px 16px;border-radius:18px 18px 4px 18px;background:#1C4C5C;align-self:flex-end}.bb.ai{align-self:flex-start;background:#E9F7FB;color:var(--ink);border-radius:18px 18px 18px 4px}
.cx{display:flex;flex-wrap:wrap;gap:8px}.cx .mk{flex:none;margin:0}.cx>span{display:inline-flex;align-items:center;gap:8px;padding:6px 13px;border-radius:999px;background:#143B49;border:1px solid rgba(255,255,255,.12);font-size:14px}.cx .sel{background:var(--node);color:var(--ink);border-color:var(--node)}
.wv{display:flex;align-items:center;gap:4px;height:34px;margin-left:auto}.wv i{width:4px;border-radius:3px;background:var(--node);animation:wv 1.1s ease-in-out infinite alternate}.hold .wv i{animation-play-state:paused}
/* snake of cards */
.wr{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:34px 44px}
.wr .k{position:relative;flex-direction:column;align-items:flex-start;gap:8px;padding:16px 18px}.wr .k .mk{margin:2px}
.wr .k:nth-child(3){grid-area:2/2}.wr .k:nth-child(4){grid-area:2/1}.wr .k:nth-child(5){grid-area:3/1}.wr .k:nth-child(6){grid-area:3/2}
.wr .k:not(:first-child)::before{content:"";position:absolute;background:var(--thread)}
.wr .k:nth-child(2)::before,.wr .k:nth-child(6)::before{right:100%;top:50%;width:44px;height:2px;transform-origin:left}.wr .k:nth-child(4)::before{left:100%;top:50%;width:44px;height:2px;transform-origin:right}
.wr .k:nth-child(3)::before,.wr .k:nth-child(5)::before{left:50%;bottom:100%;width:2px;height:34px;transform-origin:top}
.wr .k:not(:first-child)::after{content:"";position:absolute;width:10px;height:10px;border-radius:50%;background:var(--node);opacity:0}
.run .wr .now::before{animation:gr .5s both}@keyframes gr{from{transform:scale(0)}}
.run .wr .now::after{animation:dx .9s .1s both}.wr .k:nth-child(2)::after,.wr .k:nth-child(6)::after{left:-5px;top:calc(50% - 4px);--fx:-44px;--fy:0}.wr .k:nth-child(4)::after{right:-5px;top:calc(50% - 4px);--fx:44px;--fy:0}.wr .k:nth-child(3)::after,.wr .k:nth-child(5)::after{left:calc(50% - 4px);top:-5px;--fx:0;--fy:-34px}
@keyframes dx{0%{opacity:0;transform:translate(var(--fx),var(--fy))}20%{opacity:1}80%{opacity:1}100%{opacity:0;transform:none}}
/* hub */
.hb{position:relative;width:100%;max-width:640px}.hb::before{content:"";display:block;padding-top:66%}.hb svg{position:absolute;inset:0;width:100%;height:100%}
.hb line{stroke:var(--thread);stroke-width:2;vector-effect:non-scaling-stroke;stroke-dasharray:5 7}.hb line.am{stroke:var(--amber)}.run .hb line[data-at]{transform:none}.run .hb line.on{animation:ds 1.6s linear infinite}.run.hold .hb line.on{animation-play-state:paused}@keyframes ds{to{stroke-dashoffset:-24}}
.hb>span{position:absolute;translate:-50% -50%;display:inline-flex;align-items:center;gap:8px;padding:9px 15px;border-radius:999px;background:#143B49;border:1px solid rgba(255,255,255,.14);font-size:15px;white-space:nowrap;color:#fff}.hb>span .mk{margin:0;flex:none}.hb>.hc{background:var(--node);border-color:var(--node);color:var(--ink);font-weight:500;padding:16px 22px;box-shadow:0 0 0 12px rgba(26,186,220,.12)}.hb>.pp{background:#3A2E12;border-color:rgba(245,165,36,.5)}
/* bars, boards, terminal, screen */
.br{display:flex;align-items:flex-end;gap:14px;height:150px;padding:0 4px;border-bottom:1px solid rgba(255,255,255,.16)}.br i{flex:1;height:var(--h);border-radius:8px 8px 0 0;background:#2B6173;transform-origin:bottom}.br i.hi{background:var(--node)}.run .br[data-at] i{transform:scaleY(0);transition:transform .8s cubic-bezier(.2,.7,.2,1)}.run .br.on i{transform:none}
.cl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.cl .k{padding:12px;flex-direction:column;align-items:flex-start;gap:8px;font-size:14px}.cl .bar,.pg .bar{height:6px;border-radius:6px;background:rgba(255,255,255,.14);width:100%;overflow:hidden}.bar i{display:block;height:100%;width:var(--w,100%);border-radius:6px;background:var(--node)}.run [data-at] .bar i{transform:scaleX(0);transform-origin:left;transition:transform 1.1s .2s}.run [data-at].on .bar i{transform:none}
.tm{font:14px/1.6 ui-monospace,SFMono-Regular,Menlo,monospace;background:#071C24;border:1px solid rgba(255,255,255,.12);border-radius:18px;padding:20px;display:flex;flex-direction:column;gap:12px;overflow-wrap:anywhere}.tm span{color:#8FA6AF}.tm .c{color:#9FDDEB}.tm .g{color:#8FE3BE}.tm .a{color:var(--amber)}
.sn{border-radius:20px;background:#fff;color:var(--ink);overflow:hidden;box-shadow:0 24px 60px rgba(0,0,0,.28)}.sn .tb{display:flex;align-items:center;gap:7px;height:38px;padding:0 16px;background:#E9F1F4;font-size:14px;color:var(--muted)}.sn .tb u{width:9px;height:9px;border-radius:50%;background:#C3D2D8}.sn .bd{padding:20px;display:flex;flex-direction:column;gap:14px}
.sn .k{background:var(--alt);border-color:var(--line);color:var(--ink)}.sn .k small{color:var(--muted)}.sn .k .r{color:var(--accent)}.sn .k.p{background:#FFF8EC;border-color:#F3D9A6}.sn .k.p small,.sn .sw .w{color:var(--amtxt)}.sn .sw .d,.sn .k.ok .r{color:#146B4A}.sn .bar{background:#DCE7EB}
.wf{display:grid;grid-template-columns:1.2fr 1fr;gap:12px}.wf>*{min-height:58px;border-radius:14px;border:2px dashed #B8CAD1}.wf>:first-child{grid-row:1/3}.wf .f{border:0;background:linear-gradient(135deg,#1ABADC,#0B7590)}.wf .f2{border:0;background:#CFE8EF}.wf .f3{border:0;background:#071C24}.wf>div{display:grid}.wf>div>*{grid-area:1/1;border-radius:12px}
.pf{position:relative;width:100%;max-width:680px;border-radius:20px;overflow:hidden}.pf>img{display:block;width:100%;height:auto;aspect-ratio:16/10;object-fit:cover}.pf .tag{position:absolute;display:inline-flex;align-items:center;gap:8px;padding:8px 14px;border-radius:999px;background:rgba(7,28,36,.86);font-size:14px;color:#fff}.pf .tag .mk{margin:0}.pf .rng{position:absolute;border:3px solid var(--amber);border-radius:50%}
.av{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}.av .k{flex-direction:column;text-align:center;gap:8px;padding:16px 10px}.av em{width:46px;height:46px;border-radius:50%;background:#2B6173;display:flex;align-items:flex-end;justify-content:center;overflow:hidden;position:relative}.av em::before{content:"";position:absolute;top:9px;width:16px;height:16px;border-radius:50%;background:#CFE8EF}.av em::after{content:"";width:30px;height:15px;border-radius:15px 15px 0 0;background:#CFE8EF}.av .pick em{background:var(--node)}
.mp{position:relative;aspect-ratio:16/9;border-radius:16px;overflow:hidden;background:#DCEBF0;background-image:linear-gradient(#fff 0 0),linear-gradient(#fff 0 0),linear-gradient(#fff 0 0),linear-gradient(#fff 0 0);background-size:100% 8px,100% 6px,8px 100%,6px 100%;background-position:0 34%,0 76%,28% 0,70% 0;background-repeat:no-repeat}.mp i{position:absolute;width:22px;height:22px;border-radius:50% 50% 50% 0;rotate:-45deg;background:var(--accent);box-shadow:0 0 0 4px rgba(255,255,255,.8)}.mp i.h{background:var(--amber)}
.cmp{position:relative;border-radius:24px;overflow:hidden;border:1px solid var(--line);aspect-ratio:16/10;background:#fff}.cmp img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:top}.cmp .old{position:absolute;inset:0;clip-path:inset(0 calc(100% - var(--x,50%)) 0 0)}.cmp::after{content:"";position:absolute;top:0;bottom:0;left:var(--x,50%);width:3px;margin-left:-1.5px;background:var(--node)}.cmp span{position:absolute;top:16px;z-index:1;padding:6px 14px;border-radius:999px;background:var(--dark);color:#fff;font-size:14px}.cmp .l{left:16px}.cmp .rr{right:16px}
.cmpr{width:100%;height:44px;accent-color:var(--accent);margin:6px 0 0}
/* ten agents, three decisions */
.lanes{display:flex;flex-direction:column;gap:10px;width:100%}.ln2{display:grid;grid-template-columns:104px minmax(0,1fr);gap:14px;align-items:center}.ln2>span{font-size:14px;color:#A9BEC6}
/* pictures and tiles on inner pages */
.hv.hp.p43 img{aspect-ratio:4/3;object-fit:cover}
.tl3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:36px 40px}.tl3>div{display:flex;flex-direction:column;gap:8px;padding-top:20px;border-top:1px solid var(--ink)}.tl3.four{grid-template-columns:repeat(4,minmax(0,1fr))}.tl3.two{grid-template-columns:repeat(2,minmax(0,1fr))}.tl3 b{font-weight:500;font-size:19px;line-height:1.35;color:var(--ink)}.t.dark .tl3>div{border-top-color:rgba(255,255,255,.3)}.t.dark .tl3 b{color:#fff}
.pz{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}.pz.two{grid-template-columns:repeat(2,minmax(0,1fr))}
.meta{display:flex;flex-wrap:wrap;gap:8px 28px;font-size:15px}.meta b{font-weight:500;color:var(--ink)}
.hard{display:grid;grid-template-columns:200px minmax(0,1fr);gap:16px 40px;padding:30px 34px;border-radius:24px;background:var(--dark);color:#B9CBD2}.hard b{color:#fff;font:500 24px/1.25 var(--h);letter-spacing:-.02em}
.shot{display:block;width:100%;height:auto;border-radius:24px;border:1px solid var(--line)}
.sn .cx.lt>span{background:var(--alt);border-color:var(--line);color:var(--ink)}.sn .cx.lt .sel{background:var(--accent);border-color:var(--accent);color:#fff}
.hd2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,400px);gap:48px;align-items:center}.hd2 img{border-radius:28px;width:100%;height:auto}
.onc{list-style:none;margin:0;padding:30px 34px;border-radius:24px;background:var(--dark);display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:28px;color:#B9CBD2;font-size:16px}.onc b{display:block;font-weight:500;font-size:18px;color:#fff;margin-bottom:4px}
@media (max-width:960px){.hd2,.onc{grid-template-columns:minmax(0,1fr)}.hd2 img{aspect-ratio:16/10;object-fit:cover}}
.stgl{padding:36px;border-radius:28px;background:var(--dark)}.stgl .sc{max-width:none}
.chip{white-space:nowrap}
.legal{max-width:820px}.legal h2{font-size:26px;line-height:1.3;margin:44px 0 12px;letter-spacing:-.02em}.legal h3{font-size:19px;margin:28px 0 8px;letter-spacing:-.01em}.legal p,.legal ul,.legal ol{margin:0 0 16px}.legal li{margin-bottom:8px}.legal a{color:var(--accent)}.legal table{width:100%;border-collapse:collapse;font-size:15px}.legal td,.legal th{border:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}
.roles{display:flex;flex-direction:column}.roles a{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:6px 32px;align-items:center;padding:26px 0;border-top:1px solid var(--line);text-decoration:none}.roles b{font-weight:500;font-size:21px;line-height:1.35;color:var(--ink)}.roles a:hover b{color:var(--accent)}.roles small{grid-column:1;font-size:15px;color:var(--muted)}.roles .tlink{grid-column:2;grid-row:1/3}
.role-b{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:56px 64px}.resp-bullets{list-style:none;margin:18px 0 0;padding:0}.resp-bullets li{padding:12px 0;border-top:1px solid var(--line);font-size:16px;line-height:1.55}
.apply{display:flex;flex-direction:column;gap:22px}.apply textarea{border-radius:14px;border:1px solid #CBD7DB;padding:14px 16px;font:400 16px/1.5 var(--b);color:var(--ink);resize:vertical}.apply input[type=file]{padding:12px 14px;height:auto}.apply .btn{align-self:flex-start}.apply .field .muted{font-weight:400}.apply textarea:focus{outline:2px solid var(--accent);outline-offset:1px}
@media (max-width:960px){.role-b{grid-template-columns:minmax(0,1fr);gap:40px}}
.price{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
@media (max-width:1100px){.pl{grid-template-columns:minmax(0,1fr);gap:28px}.pl-r{order:-1}.tl3.four{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:960px){.pz,.pz.two,.price{grid-template-columns:minmax(0,1fr)}.tl3{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:760px){.pl-st{min-height:400px;padding:58px 14px 18px;border-radius:22px}.pl-ex{left:18px}.pl-b{right:6px}.sc{font-size:14px}.k{padding:11px 12px;gap:10px}.wr{gap:26px 24px}.wr .k{padding:12px;gap:6px}.wr .k small{font-size:13px}.wr .k:nth-child(2)::before,.wr .k:nth-child(6)::before,.wr .k:nth-child(4)::before{width:24px}.wr .k:nth-child(3)::before,.wr .k:nth-child(5)::before{height:26px}
.hb::before{padding-top:112%}.hb>span{font-size:13px;padding:7px 10px;gap:6px}.hb>.hc{padding:12px 14px}.br{height:120px;gap:8px}.cl{gap:8px}.cl .k{padding:10px;font-size:13px}.tm{font-size:13px;padding:16px 14px}.sn .bd{padding:14px}.tl3,.tl3.two,.tl3.four{grid-template-columns:minmax(0,1fr);gap:22px}.hard{grid-template-columns:minmax(0,1fr);padding:24px 22px}.ln2{grid-template-columns:minmax(0,1fr);gap:6px}.roles a{grid-template-columns:minmax(0,1fr)}.roles .tlink{grid-column:1;grid-row:auto;justify-self:start}.pf .tag{font-size:13px;padding:6px 11px}.pf>img{aspect-ratio:4/3.6}.hv.hp.p43 img{aspect-ratio:1/1.08}.hp.p43 .hp-chip.c0{top:5%}.hp.p43 .hp-chip.c1{top:18%}.k .r,.sw{font-size:13px}.cx>span{font-size:13px}}
"""

JS = r"""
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
"""


def play(steps, stage, label, ex="Example", ms=2600):
    """steps: (kind, title, detail). stage: html whose parts carry data-at. label: what the picture shows, in words."""
    li = "".join(f'<li><button type="button" class="pl-s">{MK(k)}<span><b>{t}</b><small><span>{d}</span></small></span><i></i></button></li>' for k, t, d in steps)
    return (f'<div class="pl rv" data-play data-ms="{ms}"><ol class="pl-l">{li}</ol><div class="pl-r pl-st"><span class="pl-ex">{ex}</span>'
            f'<button class="pl-b" type="button" hidden></button><div role="img" aria-label="{e(label)}" style="width:100%;display:flex;justify-content:center;position:relative">{stage}</div></div></div>')


def sc(*parts):
    return '<div class="sc">' + "".join(parts) + "</div>"


def k(at, kind, t, d="", r="", cls=""):
    return f'<div class="k{" p" if kind == "p" else ""}{" " + cls if cls else ""}" data-at="{at}">{MK(kind)}<div><b>{t}</b>{f"<small>{d}</small>" if d else ""}</div>{f"<span class=r>{r}</span>" if r and not r.startswith("<") else r}</div>'


def sw(at, w="Waiting", d="Approved"):
    """Waiting until step `at`, then approved."""
    return f'<span class="sw"><span class="w" data-at="0" data-to="{at - 1}">{w}</span><span class="d" data-at="{at}">{d}</span></span>'


def bb(at, t, ai=False):
    return f'<div class="bb{" ai" if ai else ""}" data-at="{at}">{t}</div>'


def wave():
    return '<span class="wv">' + "".join(f'<i style="height:{h}px;animation-delay:{i * .09:.2f}s"></i>' for i, h in enumerate((10, 18, 28, 16, 32, 22, 12, 26, 34, 18, 10))) + "</span>"


def chips(at, xs, sel=None, selat=None):
    return f'<div class="cx" data-at="{at}">' + "".join(f"<span{' class=sel' if x == sel else ''}>{x}</span>" for x in xs) + "</div>"


def wire(cards):
    return '<div class="sc wr">' + "".join(k(i, kd, t, d) for i, (kd, t, d) in enumerate(cards)) + "</div>"


def hub(center, nodes, extra=""):
    """nodes: (at, label, x%, y%, kind)"""
    ls = "".join(f'<line data-at="{a}" x1="{x}" y1="{y}" x2="50" y2="50"{" class=am" if kd == "p" else ""}/>' for a, l, x, y, kd in nodes)
    ns = "".join(f'<span data-at="{a}" style="left:{x}%;top:{y}%"{" class=pp" if kd == "p" else ""}>{MK(kd)}{l}</span>' for a, l, x, y, kd in nodes)
    return f'<div class="hb"><svg viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">{ls}</svg>{ns}<span class="hc" style="left:50%;top:50%">{center}</span>{extra}</div>'


def screen(title, *parts):
    return f'<div class="sc"><div class="sn"><div class="tb"><u></u><u></u><u></u>&nbsp;{title}</div><div class="bd">' + "".join(parts) + "</div></div></div>"


def bar(w):
    return f'<div class="bar"><i style="--w:{w}%"></i></div>'
