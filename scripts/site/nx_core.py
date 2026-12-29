"""Shared shell for the v6 onpointnexus.com site: styles, script, header, footer, helpers."""
import html
import re, json, math

SITE = "https://www.onpointnexus.com"
BOOK = "/book"
GA = "G-N2WCZPCE46"
HS_PORTAL, HS_FORM = "245765410", "a0ee8aab-9c6a-454e-a87d-b0284d2a958d"
ARROW = '<svg class="ar" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CHEV = '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>'
e = html.escape

from nx_play import CSS as PL_CSS, JS as PL_JS
from nx_film import CSS as FM_CSS, JS as FM_JS, loop, loop_btn
from nx_story import CSS as STY_CSS, JS as STY_JS
from nx_point import CSS as PT_CSS, js as pt_js, ask_block, body_img, head_img, widget

CSS = r"""
:root{--ink:#071C24;--body:#3E4E56;--muted:#5B6B73;--line:#E3EAED;--alt:#F4F8F9;--accent:#0B7590;--node:#1ABADC;--thread:#8FD6E6;--amber:#F5A524;--amtxt:#8A5300;--dark:#071C24;
--h:'Plus Jakarta Sans',system-ui,sans-serif;--b:Inter,system-ui,sans-serif;--gx:64px;--max:1280px}
*{box-sizing:border-box}html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:#fff;color:var(--body);font:400 17px/1.65 var(--b);-webkit-font-smoothing:antialiased}
img{max-width:100%;display:block}a{color:inherit}
h1,h2,h3{font-family:var(--h);font-weight:500;letter-spacing:-.035em;color:var(--ink);margin:0}
.h1{font-size:clamp(44px,6.2vw,84px);line-height:1.04}
.h2{font-size:clamp(32px,4vw,52px);line-height:1.1}
.h3{font-size:clamp(24px,2.4vw,30px);line-height:1.2;letter-spacing:-.025em}
p{margin:0}.lead{font-size:clamp(18px,1.6vw,20px);line-height:1.6}
.muted{color:var(--muted)}.small{font-size:14px}
.skip{position:absolute;left:-999px;top:8px;z-index:99;background:var(--ink);color:#fff;padding:10px 16px;border-radius:8px}.skip:focus{left:16px}
:focus-visible{outline:2px solid var(--accent);outline-offset:3px;border-radius:6px}
.wrap{max-width:var(--max);margin:0 auto;padding:0 48px;position:relative}
/* header */
.hd{position:sticky;top:0;z-index:50;background:#fff;border-bottom:1px solid transparent;transition:border-color .3s}
.hd.sc{border-bottom-color:var(--line)}
.hd .wrap{height:76px;display:flex;align-items:center;justify-content:space-between;gap:24px}
.logo img{height:38px;width:auto}
.nav{display:flex;align-items:center;gap:32px;font-size:15px}
.nav a,.nav button{color:var(--body);text-decoration:none;background:none;border:0;font:inherit;cursor:pointer;padding:8px 0;display:inline-flex;align-items:center;gap:6px}
.nav a.btn{background:var(--dark);color:#fff;padding:0 18px}.nav a.btn:hover{background:#12313d;color:#fff}
.nav a:not(.btn):hover,.nav button:hover,.nav a[aria-current=page]{color:var(--ink)}
.nav button[aria-expanded=true] svg{transform:rotate(180deg)}
.mega{position:absolute;left:48px;right:48px;top:72px;background:#fff;border:1px solid var(--line);border-radius:24px;box-shadow:0 30px 80px rgba(7,28,36,.12);padding:20px;display:grid;grid-template-columns:300px 1fr 1fr;gap:12px;opacity:0;visibility:hidden;transform:translateY(-6px);transition:.2s}
.mega.open{opacity:1;visibility:visible;transform:none}
.mega .grp{font-size:13px;color:var(--muted);padding:6px 16px}
.mega a{display:flex;flex-direction:column;gap:2px;padding:12px 16px;border-radius:14px;text-decoration:none}
.mega a:hover,.mega a:focus-visible{background:var(--alt)}
.mega b{font-weight:500;color:var(--ink);font-size:15px}.mega span{font-size:14px;line-height:1.45;color:var(--muted)}
.mega .feat{background:var(--dark);color:#fff;border-radius:18px;padding:22px;justify-content:space-between;gap:16px}
.mega .feat b{color:#fff;font-family:var(--h);font-size:24px;letter-spacing:-.02em}.mega .feat span{color:#A9BEC6}.mega .feat:hover{background:#0d2a35}
.mtoggle{display:none;width:44px;height:44px;border-radius:50%;border:1px solid var(--line);background:#fff;align-items:center;justify-content:center;cursor:pointer}
.mnav{display:none}
.progress{position:absolute;left:0;bottom:-1px;height:2px;width:0;background:var(--node);transition:width .1s linear}
/* buttons */
.btn{display:inline-flex;align-items:center;gap:10px;height:52px;padding:0 24px;border-radius:999px;background:var(--dark);color:#fff;font:500 16px var(--b);text-decoration:none;white-space:nowrap;border:1px solid var(--dark);cursor:pointer;transition:background .2s,transform .2s}
.btn:hover{background:#12313d}.btn:active{transform:scale(.98)}
.btn.sm{height:42px;padding:0 18px;font-size:15px}
.btn.ghost{background:#fff;color:var(--ink);border-color:var(--line)}.btn.ghost:hover{border-color:#B9C8CD}
.btn.light{background:#fff;color:var(--ink);border-color:#fff}
.btn .ar,.tlink .ar{transition:transform .2s}.btn:hover .ar,.tlink:hover .ar{transform:translateX(3px)}
.tlink{display:inline-flex;align-items:center;gap:8px;font-weight:500;color:var(--ink);text-decoration:none;border-bottom:1px solid var(--line);padding-bottom:4px;white-space:nowrap}
.tlink:hover{border-color:var(--ink)}
.row{display:flex;flex-wrap:wrap;align-items:center;gap:14px 28px}
.label{display:inline-flex;align-items:center;gap:8px;font-size:14px;font-weight:500;color:var(--accent)}
.label::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--node)}
.chips{display:flex;flex-wrap:wrap;gap:10px}
.chip{height:38px;padding:0 16px;border-radius:999px;background:var(--alt);display:inline-flex;align-items:center;gap:8px;font-size:15px;color:var(--ink)}
.chip.dot::before{content:"";width:6px;height:6px;border-radius:50%;background:var(--node)}
.chip.out{background:#fff;border:1px solid var(--line)}
/* thread */
.t{position:relative;padding:120px 0}
.t.alt{background:var(--alt)}
.t .wrap{padding-left:160px}
.t-line{position:absolute;top:0;bottom:0;left:calc(max(0px,(100% - var(--max)) / 2) + var(--gx));width:1.5px;background:var(--line);overflow:hidden}
.t-line i{position:absolute;inset:0;background:var(--thread);transform-origin:top;transform:scaleY(var(--fill,0))}
.t-node{position:absolute;left:calc(max(0px,(100% - var(--max)) / 2) + var(--gx) - 7px);top:128px;width:16px;height:16px;border-radius:50%;background:#fff;border:1.5px solid #C9D6DA;display:flex;align-items:center;justify-content:center;transition:border-color .4s;z-index:1}
.t-node::after{content:"";width:6px;height:6px;border-radius:50%;background:#C9D6DA;transition:background .4s,box-shadow .4s}
.t-node.lit{border-color:var(--node)}.t-node.lit::after{background:var(--node);box-shadow:0 0 0 6px rgba(26,186,220,.15)}
.t-branch{position:absolute;left:calc(max(0px,(100% - var(--max)) / 2) + var(--gx));top:135px;height:1.5px;width:76px;background:var(--line);overflow:hidden}
.t-branch i{position:absolute;inset:0;background:var(--thread);transform-origin:left;transform:scaleX(0);transition:transform .6s .1s}
.t-node.lit+.t-branch i{transform:scaleX(1)}
.t-num{position:absolute;left:calc(max(0px,(100% - var(--max)) / 2) + var(--gx) - 40px);top:152px;width:80px;text-align:center;font-size:12px;color:var(--muted)}
.t-head{display:flex;flex-direction:column;gap:16px;max-width:780px}
.t-head .label{margin-bottom:6px}
.stack{display:flex;flex-direction:column;gap:48px}
/* hero */
.hero{position:relative;padding:72px 0 140px;overflow:hidden}
.hero .wrap{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,520px);gap:48px;align-items:center}
.hero .copy{display:flex;flex-direction:column;gap:26px}
.hero.sub{padding:64px 0 100px}
.hero.sub .wrap{grid-template-columns:minmax(0,1fr) minmax(0,500px)}
.connector{position:absolute;left:0;top:0;width:100%;height:100%;pointer-events:none;overflow:visible}
.hv{position:relative;width:100%;aspect-ratio:1}
.hv svg{position:absolute;inset:0;width:100%;height:100%;overflow:visible}
.hv .glow{position:absolute;inset:7%;border-radius:50%;background:radial-gradient(circle,rgba(26,186,220,.11),rgba(26,186,220,0) 66%)}
.hv .tool{position:absolute;transform:translate(-50%,-50%);height:40px;padding:0 15px;border-radius:999px;background:#fff;border:1px solid var(--line);box-shadow:0 8px 24px rgba(7,28,36,.06);display:inline-flex;align-items:center;gap:8px;font-size:14px;color:var(--ink);white-space:nowrap;opacity:.4;filter:grayscale(1);transition:opacity .6s,filter .6s}
.hv .tool::before{content:"";width:8px;height:8px;border-radius:2px;border:1.5px solid var(--muted)}
.hv.on .tool{opacity:1;filter:none}
.hv .ln{stroke-dasharray:var(--len);stroke-dashoffset:var(--len);transition:stroke-dashoffset 1.1s cubic-bezier(.6,0,.2,1)}
.hv.on .ln{stroke-dashoffset:0}
.hv .flow{opacity:0;transition:opacity .4s}.hv.flowing .flow{opacity:1}
.hv .cap{position:absolute;left:50%;top:55%;transform:translateX(-50%);font-size:13px;color:var(--accent);white-space:nowrap}
.hv .toast{position:absolute;padding:10px 14px;border-radius:14px;background:#fff;border:1px solid var(--line);box-shadow:0 14px 40px rgba(7,28,36,.1);display:flex;align-items:center;gap:10px;font-size:14px;color:var(--ink);white-space:nowrap;opacity:0;transform:translateY(8px);transition:.5s}
.hv .toast.show{opacity:1;transform:none}
.hv .toast i{width:8px;height:8px;border-radius:50%;background:var(--node)}.hv .toast i.am{border-radius:0;background:var(--amber);transform:rotate(45deg)}
.core{animation:pulse 2.4s ease-in-out infinite;transform-origin:center;transform-box:fill-box}
.ringc{animation:ring 2.4s ease-out infinite;transform-origin:center;transform-box:fill-box}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.35)}}
@keyframes ring{0%{transform:scale(1);opacity:.55}100%{transform:scale(3.2);opacity:0}}
.hv.call{aspect-ratio:auto;padding:12px 0}
.call-box{position:relative;border-radius:28px;background:#fff;border:1px solid var(--line);box-shadow:0 30px 80px rgba(7,28,36,.10);padding:22px;display:flex;flex-direction:column;gap:18px}
.call-top{display:flex;align-items:center;gap:14px;padding-bottom:16px;border-bottom:1px solid var(--line)}
.call-top .core{flex:none;display:block;width:14px;height:14px;border-radius:50%;background:var(--node)}
.call-top b,.call-ok b{display:block;font-weight:500;font-size:16px;line-height:1.35;color:var(--ink)}.call-top small,.call-ok small{display:block;font-size:13px;line-height:1.4;color:var(--muted)}
.wave{margin-left:auto;display:flex;align-items:center;gap:3px;height:30px}.wave i{width:3px;border-radius:2px;background:var(--node);animation:wv 1.1s ease-in-out infinite alternate}
@keyframes wv{from{transform:scaleY(.35)}to{transform:scaleY(1)}}
.call-log{display:flex;flex-direction:column;gap:10px}
.say{max-width:86%;padding:12px 16px;font-size:15px;line-height:1.45;align-self:flex-end;color:var(--ink);background:var(--alt);border-radius:18px 18px 4px 18px}
.say.ai{align-self:flex-start;background:var(--dark);color:#fff;border-radius:18px 18px 18px 4px}
.call-ok{display:flex;align-items:center;gap:14px;padding:16px;border-radius:18px;border:1px solid #F3D9A8;background:#FFFAF0}
.call-ok .mk{flex:none;margin:0 4px}.call-ok .state{margin-left:auto;display:grid;font-size:13px;text-align:right}
.state em{grid-area:1/1;font-style:normal;transition:opacity .4s}.state .wait{color:var(--amtxt)}.state .done{color:#146B4A;font-weight:500;opacity:0}
.call.approved .wait{opacity:0}.call.approved .done{opacity:1}.call.approved .call-ok{border-color:#BFE3D2;background:#F3FBF7}.call-ok{transition:border-color .4s,background .4s}
.call [data-s]{opacity:0;transform:translateY(8px);transition:opacity .45s,transform .45s,border-color .4s,background .4s}.call [data-s].in{opacity:1;transform:none}
.more{display:flex;flex-direction:column;margin-top:14px}.more a{display:flex;flex-direction:column;gap:2px;padding:18px 0;border-top:1px solid var(--line);text-decoration:none}
.more b{font-weight:500;font-size:19px;color:var(--ink)}.more a:hover b{color:var(--accent)}
.more.wide{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 48px;margin-top:0}
.svc{padding:28px 32px}.svc .tlink{align-self:flex-start;margin-top:auto}.call-log .step{padding:12px 16px}
/* how agents hand work on */
.orc{list-style:none;margin:0;padding:0;display:flex;flex-direction:column}
.orc>li{position:relative;padding-bottom:34px}.orc>li:last-child{padding-bottom:0}
.orc>li:not(:last-child)::after{content:"";position:absolute;left:50%;bottom:6px;height:22px;width:1.5px;background:var(--thread)}
.orc .ph{border:1px solid var(--line);border-radius:24px;background:#fff;padding:22px 24px 24px;display:flex;flex-direction:column;gap:16px}
.orc .pt{display:flex;flex-wrap:wrap;justify-content:space-between;gap:4px 16px;align-items:baseline}
.orc .pt b{font-weight:500;font-size:19px;color:var(--ink)}.orc .pt span{font-size:14px;color:var(--accent)}
.orc .ag{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:12px}
.orc .a{background:var(--alt);border-radius:16px;padding:16px 18px;display:flex;flex-direction:column;gap:6px;font-size:15px;line-height:1.5}
.orc .a b{font-weight:500;color:var(--ink);display:flex;align-items:center;gap:10px}.orc .a b::before{content:"";flex:none;width:9px;height:9px;border-radius:50%;background:var(--node)}
.orc .a small{margin-top:auto;padding-top:8px;font-size:14px;line-height:1.45;color:var(--accent)}
.orc .you{max-width:560px;margin:0 auto;display:grid;grid-template-columns:24px 1fr;gap:14px;align-items:center;padding:16px 22px;border-radius:18px;background:#FFF8EC;border:1px solid #F3D9A6}
.orc .you b{display:block;font-weight:500;font-size:17px;color:var(--ink)}.orc .you small{display:block;font-size:14px;line-height:1.45;color:var(--amtxt)}
.src{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px;align-items:start}
.src dl{margin:0}.src dl>div{padding:16px 0;border-top:1px solid var(--line)}.src dt{font-weight:500;font-size:17px;color:var(--ink)}.src dd{margin:2px 0 0;font-size:15px}
.match{border-radius:24px;background:#fff;border:1px solid var(--line);padding:24px;display:flex;flex-direction:column;gap:14px;box-shadow:0 24px 60px rgba(7,28,36,.07)}
.match .q{display:flex;justify-content:space-between;gap:16px;font-size:14px;color:var(--muted)}.match>b{font-weight:500;font-size:19px;color:var(--ink)}
.match .r{padding:12px 0 0;border-top:1px solid var(--line);font-size:15px}.match .r b{font-weight:500;color:var(--ink)}.match .r span{color:var(--ink)}.match .r>div:first-child{display:flex;justify-content:space-between;gap:16px}.match .r small{display:block;font-size:14px;color:var(--muted)}
.match .bar{height:5px;border-radius:5px;background:var(--line);margin-top:6px;overflow:hidden}.match .bar i{display:block;height:100%;background:var(--node);border-radius:5px}
.match p{padding:14px 16px;border-radius:14px;background:var(--alt);font-size:15px;color:var(--ink)}
@media (max-width:760px){.src{grid-template-columns:minmax(0,1fr);gap:32px}.orc .ph{padding:18px 16px;border-radius:20px}.orc .ag{grid-template-columns:minmax(0,1fr);gap:10px}.orc .you{padding:14px 16px}.match{padding:20px 18px}}
/* home pictures */
.hv.hp{padding:0;position:relative}.hp img{display:block;width:100%;height:auto;border-radius:32px;background:#E6F0F3}
.hp .core{position:absolute;left:49%;bottom:0;width:1px;height:1px}
.hp-chip{position:absolute;display:flex;align-items:center;gap:12px;padding:13px 20px 13px 16px;border-radius:999px;background:rgba(255,255,255,.94);box-shadow:0 14px 40px rgba(7,28,36,.12)}.hp-chip b{font-weight:500;font-size:15px;color:var(--ink);white-space:nowrap}.hp-chip .mk{margin:0;flex:none}
.hp-chip.c0{left:-22px;top:9%}.hp-chip.c1{right:-18px;top:50%}
.hp .call-ok{position:absolute;left:24px;right:24px;bottom:24px;box-shadow:0 14px 40px rgba(7,28,36,.12)}
.svc.pics{padding:0;overflow:hidden;gap:0}.svc.pics .pic{aspect-ratio:16/9;overflow:hidden;background:#E6F0F3}.svc.pics .pic img{display:block;width:100%;height:100%;object-fit:cover;transition:transform .7s}.svc.pics:hover .pic img{transform:scale(1.03)}
.svc.pics .tx{padding:26px 30px 30px;display:flex;flex-direction:column;gap:12px;flex:1 1 auto}.svc.pics .tlink{margin-top:4px}
.duo{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:56px;align-items:center}.duo>img{display:block;width:100%;height:auto;aspect-ratio:3/2;object-fit:cover;border-radius:28px}
.duo .how{grid-template-columns:minmax(0,1fr);gap:0}.duo .how::before{display:none}.duo .how>div{display:grid;grid-template-columns:118px minmax(0,1fr);gap:4px 20px;padding:22px 0;border-top:1px solid var(--line)}.duo .how>div::before{display:none}.duo .how b{font-size:26px;grid-column:1;grid-row:1/3}.duo .how p,.duo .how .gate{grid-column:2;margin:0}
.daypic{display:block;width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:20px;margin-bottom:20px}
.fin .who{display:flex;align-items:center;gap:14px;text-align:left}.fin .who img{width:64px;height:64px;border-radius:50%;object-fit:cover;object-position:50% 12%}.fin .who b{display:block;font-weight:500;color:var(--ink)}.fin .who span{font-size:15px;line-height:1.45}
@media (max-width:1100px){.hp-chip.c0{left:14px}.hp-chip.c1{right:14px}}
@media (max-width:760px){.duo{grid-template-columns:minmax(0,1fr);gap:28px}.hp img{border-radius:24px;aspect-ratio:1/1.06;object-fit:cover}.hp-chip.c0{top:7%}.hp-chip.c1{top:42%}.hp-chip{padding:10px 15px 10px 12px}.hp-chip b{font-size:14px}.hp .call-ok{left:12px;right:12px;bottom:12px;padding:12px 14px}.hp .call-ok .state{margin-left:36px}.svc.pics .tx{padding:20px 22px 24px}}
.counters.three{grid-template-columns:repeat(3,minmax(0,1fr));gap:32px}
@media (max-width:760px){.counters.three{grid-template-columns:minmax(0,1fr);gap:20px}.counters.three .counter{display:flex;align-items:baseline;gap:16px}.counters.three .counter span{margin:0}.counters.three .counter b{min-width:120px}}
@media (max-width:760px){.more.wide{grid-template-columns:minmax(0,1fr)}.call-box{padding:16px;border-radius:22px}.say{font-size:14px;max-width:92%}.wave{display:none}.call-ok{flex-wrap:wrap}.call-ok .state{margin-left:36px;text-align:left}}
/* rail */
.rail{position:fixed;right:22px;top:50%;transform:translateY(-50%);z-index:40;display:flex;flex-direction:column;gap:4px}
.rail::before{content:"";position:absolute;right:13px;top:12px;bottom:12px;width:1px;background:#DCE5E8}
.rail a{position:relative;display:flex;align-items:center;justify-content:flex-end;gap:10px;height:24px;padding-right:10px;text-decoration:none}
.rail a span{font-size:12px;color:var(--accent);opacity:0;transform:translateX(6px);transition:.2s;white-space:nowrap;background:rgba(255,255,255,.9);padding:0 6px;border-radius:6px}
.rail a i{width:7px;height:7px;border-radius:50%;background:#C7D6DB;transition:.25s;flex:none}
.rail a:hover span,.rail a:focus-visible span,.rail a.on span{opacity:1;transform:none}
.rail a.on i{width:11px;height:11px;background:var(--node);box-shadow:0 0 0 4px rgba(26,186,220,.15)}
.rail a.done i{background:var(--thread)}
/* grids & cards */
.g2{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:32px}
.g4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.g5{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:20px}
.card{display:flex;flex-direction:column;gap:18px;padding:32px;border-radius:28px;background:#fff;border:1px solid var(--line);text-decoration:none;transition:border-color .25s,transform .3s,box-shadow .3s}
a.card:hover{border-color:#BFD3D9;transform:translateY(-3px);box-shadow:0 24px 60px -24px rgba(7,28,36,.18)}
.card.tint{background:var(--alt)}
.ill{height:156px;border-radius:18px;background:var(--alt);padding:20px;display:flex;align-items:center;justify-content:center;overflow:hidden}
.card.tint .ill{background:#fff}
.ticks{display:flex;flex-direction:column;gap:8px;margin:0;padding:0;list-style:none}
.ticks li{display:flex;gap:10px;align-items:baseline;font-size:15px;color:var(--ink)}
.ticks li::before{content:"";flex:none;width:5px;height:5px;border-radius:50%;background:var(--node);transform:translateY(-3px)}
.kick{font-size:14px;color:var(--accent)}
.rule{border-top:1px solid var(--line)}
.list-row{display:grid;grid-template-columns:1fr 1fr;gap:48px;padding:26px 0;border-top:1px solid var(--line)}
.list-row b{font-size:19px;font-weight:500;color:var(--ink);line-height:1.4}
.stat{display:flex;flex-direction:column;gap:6px;padding-left:24px;border-left:1px solid var(--line)}
.stat b{font-family:var(--h);font-weight:500;font-size:48px;letter-spacing:-.035em;color:var(--ink);line-height:1.1}
.stat span{font-size:15px;line-height:1.5}
.logos{display:flex;flex-wrap:wrap;gap:12px 40px;padding-top:28px;border-top:1px solid var(--line);font:500 18px var(--h);color:var(--muted)}
/* flow pictures */
.fl-row{display:flex;align-items:center;gap:10px;width:100%}
.fl-box{min-width:0;overflow:hidden;text-overflow:ellipsis;height:40px;padding:0 14px;border-radius:10px;background:#fff;border:1px solid var(--line);display:inline-flex;align-items:center;font-size:13px;color:var(--ink);white-space:nowrap}
.fl-seg{position:relative;flex:1;height:1.5px;background:var(--thread);min-width:24px}
.fl-seg i{position:absolute;top:-3.5px;width:8px;height:8px;border-radius:50%;background:var(--node);animation:flow 2.6s linear infinite}
@keyframes flow{from{left:0}to{left:calc(100% - 8px)}}
.bub{max-width:82%;padding:10px 14px;font-size:13px;line-height:1.45;color:var(--ink);background:#fff;border:1px solid var(--line);border-radius:16px 16px 4px 16px;align-self:flex-end}
.bub.ai{align-self:flex-start;background:var(--dark);color:#fff;border-color:var(--dark);border-radius:16px 16px 16px 4px}
.board{display:flex;gap:8px;width:100%}
.board>div{flex:1;display:flex;flex-direction:column;gap:6px}
.board small{font-size:11px;color:var(--muted)}.board .rvw small{color:var(--amtxt)}
.board span{padding:7px 9px;border-radius:8px;background:#fff;border:1px solid var(--line);font-size:12px;color:var(--ink)}
.board .rvw span{background:#FFF8EC;border-color:#F3D9A6}
.steps{display:flex;flex-direction:column;gap:10px}
.step{display:grid;grid-template-columns:24px 1fr;gap:14px;align-items:center;padding:14px 18px;border-radius:14px;background:#fff;border:1px solid var(--line)}
.step.p{background:#FFF8EC;border-color:#F3D9A6}
.step b{display:block;font-size:15px;font-weight:500;color:var(--ink);line-height:1.4}.step small{font-size:13px;color:var(--muted)}
.mk{display:block;margin:auto;width:10px;height:10px}
.mk.sys{border-radius:2px;border:1.5px solid var(--muted)}.mk.ai{border-radius:50%;background:var(--node)}.mk.p{background:var(--amber);transform:rotate(45deg)}
/* before/after */
.ba{display:grid;grid-template-columns:18px 1fr;gap:12px;padding:14px 0;border-top:1px solid var(--line);font-size:16px;line-height:1.5}
.ba i{margin-top:7px;width:9px;height:9px;border-radius:50%;border:1.5px solid #B5C4CA}
.ba.on{color:var(--ink)}.ba.on i{border:0;background:var(--node)}.ba.on i.p{border-radius:0;background:var(--amber);transform:rotate(45deg)}
/* video */
.video{position:relative;aspect-ratio:16/9;border-radius:28px;overflow:hidden;background:linear-gradient(135deg,#0B2F3C,var(--dark));color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;text-align:center;padding:24px}
.video svg.bgd{position:absolute;inset:0;width:100%;height:100%;opacity:.5}
.video .play{position:relative;width:76px;height:76px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center}
.video b{position:relative;font:500 clamp(22px,2.4vw,30px)/1.25 var(--h);letter-spacing:-.02em}
.video small{position:relative;font-size:14px;color:#A9BEC6}
/* tiles */
.tile{display:flex;flex-direction:column;gap:12px}
.tile .pic{position:relative;aspect-ratio:3/4;border-radius:22px;overflow:hidden;background:var(--alt)}
.tile .pic svg{position:absolute;inset:0;width:100%;height:100%}
.tile b{font-size:18px;font-weight:500;color:var(--ink)}.tile span{font-size:14px;line-height:1.5}
/* how */
.how{position:relative;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:48px}
.how::before{content:"";position:absolute;left:11px;right:0;top:10px;height:1.5px;background:var(--thread)}
.how>div{position:relative;display:flex;flex-direction:column;gap:12px;padding-top:42px}
.how>div::before{content:"";position:absolute;left:0;top:0;width:22px;height:22px;border-radius:50%;background:#fff;border:1.5px solid var(--node)}
.how>div:first-child::before{background:var(--node)}
.how b{font:500 34px/1.1 var(--h);letter-spacing:-.03em;color:var(--ink)}
.gate{display:inline-flex;align-items:center;gap:8px;font-size:14px;color:var(--amtxt)}
.gate::before{content:"";width:8px;height:8px;background:var(--amber);transform:rotate(45deg)}
/* cases */
.case{display:flex;flex-direction:column;gap:12px;text-decoration:none}
.case .pic{aspect-ratio:16/10;border-radius:20px;overflow:hidden;background:var(--alt);position:relative}
.case .pic img{width:100%;height:100%;object-fit:cover;transition:transform .6s}
.case:hover .pic img{transform:scale(1.03)}
.case .num{position:absolute;left:20px;bottom:16px;font:500 44px/1 var(--h);letter-spacing:-.04em;color:var(--ink)}
.case .pic.img .num{color:#fff;text-shadow:0 2px 20px rgba(0,0,0,.35)}
.case small{font-size:13px;color:var(--muted)}.case b{font-size:18px;line-height:1.45;font-weight:500;color:var(--ink)}
/* faq */
details.q{border-top:1px solid var(--line)}
details.q summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:24px;padding:24px 0;font-size:19px;font-weight:500;color:var(--ink)}
details.q summary::-webkit-details-marker{display:none}
details.q summary::after{content:"+";font:400 26px/1 var(--b);color:var(--muted);transition:transform .2s}
details.q[open] summary::after{transform:rotate(45deg)}
details.q p{padding:0 0 24px;max-width:760px}
/* finale */
.fin{position:relative;padding:220px 0 150px;text-align:center}
.fin .wrap{display:flex;flex-direction:column;align-items:center;gap:26px}
.fin svg.sweep{position:absolute;left:0;top:0;width:100%;height:200px;overflow:visible}
.fin .big{font-size:clamp(40px,5.4vw,72px);line-height:1.06}
/* footer */
.ft{border-top:1px solid var(--line);padding:64px 0 40px;font-size:14px;color:var(--muted)}
.ft .cols{display:grid;grid-template-columns:1.4fr 1fr 1fr 1fr;gap:40px}
.ft b{display:block;font-weight:500;color:var(--ink);margin-bottom:12px}
.ft a{display:block;text-decoration:none;padding:4px 0}.ft a:hover{color:var(--ink)}
.ft .base{margin-top:48px;padding-top:24px;border-top:1px solid var(--line);display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}
.ft .base a{display:inline;margin-left:20px}
/* reveal */
.rv{opacity:0;transform:translateY(16px);transition:opacity .7s cubic-bezier(.2,.7,.2,1),transform .7s cubic-bezier(.2,.7,.2,1)}
.rv.in{opacity:1;transform:none}
/* forms & quiz */
.field{display:flex;flex-direction:column;gap:8px}
.field label{font-size:14px;font-weight:500;color:var(--ink)}
.field input{height:52px;border-radius:14px;border:1px solid #CBD7DB;padding:0 16px;font:400 16px var(--b);color:var(--ink)}
.field input:focus{outline:2px solid var(--accent);outline-offset:1px}
.quiz{display:flex;flex-direction:column;gap:12px}
.qrow{padding:22px 24px;border:1px solid var(--line);border-radius:20px;display:flex;flex-direction:column;gap:14px}
.qrow b{font-size:17px;font-weight:500;color:var(--ink)}
.opts{display:flex;flex-wrap:wrap;gap:8px}
.opts label{position:relative}
.opts input{position:absolute;opacity:0;inset:0;cursor:pointer}
.opts span{display:inline-flex;align-items:center;height:42px;padding:0 18px;border-radius:999px;border:1px solid var(--line);font-size:15px;color:var(--ink);cursor:pointer}
.opts input:checked+span{background:var(--dark);border-color:var(--dark);color:#fff}
.opts input:focus-visible+span{outline:2px solid var(--accent);outline-offset:2px}
.result{display:none;padding:36px;border-radius:28px;background:var(--dark);color:#fff;gap:18px;flex-direction:column}
.result.show{display:flex}
.result h3{color:#fff}.result p{color:#C3D3D9}
.meter{height:8px;border-radius:99px;background:rgba(255,255,255,.12);overflow:hidden}.meter i{display:block;height:100%;background:var(--node);width:0;transition:width 1s}
.note{font-size:14px;color:var(--muted)}
.field select{height:52px;width:100%;border-radius:14px;border:1px solid #CBD7DB;padding:0 14px;font:400 16px var(--b);color:var(--ink);background:#fff}
.field select:focus{outline:2px solid var(--accent);outline-offset:1px}
.prep{display:flex;flex-direction:column;gap:22px;padding:28px;border-radius:24px;background:var(--alt)}
.prep>div:first-child{display:flex;flex-direction:column;gap:4px}.prep>div:first-child b{font-weight:500;color:var(--ink);font-size:18px}
.prep-send{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:16px;align-items:end}
@media (max-width:760px){.prep{padding:20px}.prep-send{grid-template-columns:minmax(0,1fr)}.prep-send .btn{justify-content:center}}
.cal{border:1px solid var(--line);border-radius:24px;overflow:hidden;background:#fff}
.cal iframe{display:block;width:100%;height:760px;border:0}
/* filters */
.filters{display:flex;flex-wrap:wrap;gap:8px}
.filters button{height:40px;padding:0 18px;border-radius:999px;border:1px solid var(--line);background:#fff;font:500 14px var(--b);color:var(--body);cursor:pointer}
.filters button[aria-pressed=true]{background:var(--dark);border-color:var(--dark);color:#fff}
[hidden]{display:none!important}

/* dark sections */
.t.dark{background:var(--dark);color:#B9CBD2}
.t.dark h2,.t.dark h3,.t.dark .h3{color:#fff}.t.dark .lead,.t.dark p{color:#B9CBD2}
.t.dark .label{color:#9FDDEB}.t.dark .muted,.t.dark .small.muted{color:#8FA6AF}
.t.dark .t-line{background:rgba(255,255,255,.10)}.t.dark .t-branch{background:rgba(255,255,255,.10)}
.t.dark .t-node{background:var(--dark);border-color:#2C5563}.t.dark .t-node::after{background:#2C5563}
.t.dark .t-node.lit{border-color:var(--node)}.t.dark .t-node.lit::after{background:var(--node)}
.t.dark .t-num{color:#8FA6AF}
.t.dark .ba{border-color:rgba(255,255,255,.1);color:#8FA6AF}.t.dark .ba.on{color:#fff}.t.dark .ba i{border-color:#4A6B76}
.t.dark .tlink{color:#fff;border-color:rgba(255,255,255,.25)}.t.dark .tlink:hover{border-color:#fff}
.t.dark .btn.ghost{background:transparent;color:#fff;border-color:rgba(255,255,255,.3)}
.t.dark .card{background:#0D2C37;border-color:rgba(255,255,255,.1)}.t.dark .card b{color:#fff}
.t.dark .stat{border-color:rgba(255,255,255,.14)}.t.dark .stat b{color:#fff}.t.dark .stat span{color:#B9CBD2}
.t.dark .ticks li{color:#fff}
/* images */
.pimg{display:block;width:100%;height:auto;border-radius:24px;background:var(--alt)}
.t.dark .pimg{background:#0D2C37}
.vid{position:relative;border-radius:28px;overflow:hidden;background:#0D2C37}
.vid img{display:block;width:100%;height:auto}
.vid .ov{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:10px;padding:28px;background:linear-gradient(180deg,rgba(7,28,36,0) 55%,rgba(7,28,36,.85));color:#fff;text-align:center}
.vid .play{position:absolute;left:50%;top:50%;width:84px;height:84px;margin:-42px 0 0 -42px;border-radius:50%;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 12px rgba(255,255,255,.12)}
.vid b{font:500 clamp(20px,2.2vw,28px)/1.25 var(--h);letter-spacing:-.02em}.vid small{font-size:14px;color:#A9BEC6}
/* the travelling point */
.tracer{position:fixed;left:0;top:0;width:14px;height:14px;margin:-7px 0 0 -7px;border-radius:50%;background:var(--node);z-index:30;pointer-events:none;opacity:0;transition:opacity .25s;box-shadow:0 0 0 6px rgba(26,186,220,.16),0 0 26px 6px rgba(26,186,220,.45)}
.tracer.on{opacity:1}
.tracer::after{content:"";position:absolute;inset:-6px;border-radius:50%;border:1.5px solid var(--node);animation:ring 2.2s ease-out infinite}
.t-node.hit{animation:hit .7s ease-out}
@keyframes hit{0%{box-shadow:0 0 0 0 rgba(26,186,220,.55)}100%{box-shadow:0 0 0 22px rgba(26,186,220,0)}}
.connector .lit{stroke:var(--node);stroke-width:2}
/* proof */
.counters{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:36px 32px}
.counter b{display:block;font:500 clamp(48px,5vw,72px)/1 var(--h);letter-spacing:-.045em;color:#fff}
.counter span{display:block;margin-top:10px;font-size:15px;line-height:1.5;color:#B9CBD2}
.counter{padding-top:20px;border-top:1px solid rgba(255,255,255,.14)}
.lb{border-radius:24px;background:#0D2C37;border:1px solid rgba(255,255,255,.10);padding:20px;display:flex;flex-direction:column;gap:14px}
.lb-top{display:flex;justify-content:space-between;align-items:center;font-size:13px;color:#8FA6AF}
.lb-top .live{display:inline-flex;align-items:center;gap:8px;color:#9FDDEB}.lb-top .live::before{content:"";width:7px;height:7px;border-radius:50%;background:var(--node);animation:blinkd 1.6s infinite}
@keyframes blinkd{50%{opacity:.25}}
.lb-cols{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.lb-col{display:flex;flex-direction:column;gap:8px;padding:12px;border-radius:16px;border:1px solid rgba(255,255,255,.08);min-height:212px}
.lb-col small{font-size:12px;color:#9FDDEB}.lb-col.rvw{border-color:rgba(245,165,36,.45)}.lb-col.rvw small{color:var(--amber)}.lb-col.done small{color:#8FA6AF}
.lb-card{padding:10px 12px;border-radius:10px;background:#16404D;font-size:13px;line-height:1.35;color:#fff;animation:enter .5s cubic-bezier(.2,.7,.2,1)}
.lb-col.rvw .lb-card{background:#3A2E12}.lb-col.done .lb-card{background:#0F3340;color:#B9CBD2}
.lb-card em{display:block;font-style:normal;font-size:11px;color:#8FA6AF;margin-top:3px}
@keyframes enter{from{opacity:0;transform:translateY(-8px) scale(.98)}to{opacity:1;transform:none}}
.lb-foot{font-size:14px;line-height:1.5;color:#B9CBD2}.lb-foot b{color:#fff;font-weight:500}
.rail-row{display:flex;justify-content:space-between;align-items:center;gap:16px;flex-wrap:wrap}
.arrows{display:flex;gap:8px}.arrows button{width:44px;height:44px;border-radius:50%;border:1px solid rgba(255,255,255,.25);background:transparent;color:#fff;cursor:pointer;display:flex;align-items:center;justify-content:center}
.arrows button:hover{border-color:#fff}
.cases{display:grid;grid-auto-flow:column;grid-auto-columns:minmax(300px,31%);gap:24px;overflow-x:auto;overflow-y:hidden;padding-top:4px;scroll-snap-type:x mandatory;padding-bottom:12px;scrollbar-width:thin;scrollbar-color:#2C5563 transparent}
.cases>a{scroll-snap-align:start}
.pc{display:flex;flex-direction:column;gap:14px;text-decoration:none;border-radius:24px;padding:14px 14px 22px;background:#0D2C37;border:1px solid rgba(255,255,255,.08);transition:border-color .25s,transform .3s}
.pc:hover{border-color:rgba(159,221,235,.4);transform:translateY(-3px)}
.pc .pic{aspect-ratio:16/10;border-radius:16px;overflow:hidden;background:#16404D}
.pc .pic img{width:100%;height:100%;object-fit:cover;transition:transform .6s}.pc:hover .pic img{transform:scale(1.04)}
.pc .m{display:flex;align-items:baseline;gap:10px;padding:0 6px}.pc .m b{font:500 36px/1 var(--h);letter-spacing:-.04em;color:#fff}.pc .m span{font-size:14px;color:#9FDDEB}
.pc small{padding:0 6px;font-size:13px;color:#8FA6AF}.pc .tt{padding:0 6px;font-size:17px;line-height:1.45;color:#fff;font-weight:500}
.marquee{overflow:hidden;-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);padding-top:28px;border-top:1px solid rgba(255,255,255,.12)}
.marquee .mq{display:flex;gap:64px;width:max-content;animation:mq 36s linear infinite;font:500 20px var(--h);color:#8FA6AF;white-space:nowrap}
.marquee:hover .mq{animation-play-state:paused}
@keyframes mq{to{transform:translateX(-50%)}}
.cases.light .pc{background:#fff;border-color:var(--line)}.cases.light .pc .m b,.cases.light .pc .tt{color:var(--ink)}.cases.light .pc .m span{color:var(--accent)}.cases.light .pc small{color:var(--muted)}.cases.light .pc .pic{background:var(--alt)}
.grid-cases{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:24px}
@media (max-width:960px){.counters{grid-template-columns:repeat(2,minmax(0,1fr))}.cases{grid-auto-columns:minmax(260px,80%)}.grid-cases{grid-template-columns:minmax(0,1fr)}.lb-col{min-height:180px}}
@media (max-width:760px){.lb-cols{grid-template-columns:repeat(3,minmax(0,1fr));gap:6px}.lb{padding:14px}.lb-col{padding:8px}.lb-card{font-size:11.5px;padding:8px}.counter b{font-size:44px}}

/* responsive */
@media (max-width:1100px){.rail{display:none}.g5{grid-template-columns:repeat(3,minmax(0,1fr))}.g4{grid-template-columns:repeat(2,minmax(0,1fr))}.mega{grid-template-columns:1fr 1fr}.mega .feat{grid-column:1/-1}}
@media (max-width:960px){
 .nav{display:none}.mtoggle{display:inline-flex}
 .mnav{display:block;position:fixed;inset:76px 0 0;background:#fff;padding:12px 20px 40px;overflow:auto;opacity:0;visibility:hidden;transform:translateY(-8px);transition:opacity .25s,transform .25s,visibility .25s;z-index:49}
 .mnav.open{opacity:1;visibility:visible;transform:none}
 .mnav .grp{font-size:13px;color:var(--muted);margin:20px 0 4px}
 .mnav a{display:block;padding:12px 0;border-bottom:1px solid var(--line);text-decoration:none;color:var(--ink);font-size:17px}
 .mnav .btn{margin-top:24px;width:100%;justify-content:center;border-bottom:0;color:#fff}
 .hero .wrap,.hero.sub .wrap{grid-template-columns:1fr}
 .hero .vis{max-width:460px;width:100%;margin:0 auto}
 .g3,.g2,.how{grid-template-columns:minmax(0,1fr)}.how::before{display:none}
 .list-row{grid-template-columns:1fr;gap:10px}
 .ft .cols{grid-template-columns:1fr 1fr}
}
@media (max-width:760px){
 :root{--gx:22px}
 body{font-size:16px}
 .wrap{padding:0 20px}.t .wrap{padding-left:52px}
 .t{padding:80px 0}.hero{padding:32px 0 96px}
 .t-branch,.t-num{display:none}.t-node{top:86px}
 .t .t-head{margin-top:0}
 .g4,.g5{grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
 .fl-box{padding:0 9px;font-size:12px;height:34px}.fl-seg{min-width:14px}
 .card{padding:24px;border-radius:22px}
 .stat b{font-size:36px}
 .hv .tool{height:32px;padding:0 10px;font-size:12px}
 .hv .toast{font-size:12px;padding:8px 10px}
 .hv .cap{font-size:11px}
 .fin{padding:170px 0 110px}
 .cal iframe{height:900px}
 .ft .cols{grid-template-columns:1fr}
 .btn{height:50px}
}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.rv{opacity:1;transform:none}html{scroll-behavior:auto}}
"""

JS = r"""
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
function connector(){var svg=document.querySelector('.connector'),core=document.querySelector('.hv .core'),first=document.querySelector('.t .t-line');if(!svg||!core||!first)return;
 var hb=svg.getBoundingClientRect(),c=core.getBoundingClientRect(),l=first.getBoundingClientRect(),v=document.querySelector('.hv').getBoundingClientRect();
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
 fetch('https://api.hsforms.com/submissions/v3/integration/submit/HSP/HSF',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:[{name:'email',value:em},{name:'message',value:'Before the call. Need: '+(g('need')||'-')+' | Team size: '+(g('size')||'-')+' | Start: '+(g('when')||'-')}],context:{pageUri:location.href,pageName:document.title}})})
 .then(function(r){if(!r.ok)throw 0;st.textContent='Thank you, we have your answers. Now pick a time below.';pf.reset();window.gtag&&gtag('event','generate_lead',{form:'book_questions'})})
 .catch(function(){st.textContent='That didn’t go through. You can still pick a time below.'})})}
var lf=document.getElementById('lead');
if(lf){lf.addEventListener('submit',function(ev){ev.preventDefault();var em=lf.querySelector('[name=email]').value.trim(),nm=lf.querySelector('[name=firstname]').value.trim(),st=lf.querySelector('.status');
 if(!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(em)){st.textContent='Please enter a valid email address.';return}
 st.textContent='Sending…';
 fetch('https://api.hsforms.com/submissions/v3/integration/submit/HSP/HSF',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({fields:[{name:'email',value:em},{name:'firstname',value:nm},{name:'message',value:'AI readiness check: '+(qf.getAttribute('data-score')||'?')+'/100. '+[].map.call(qf.querySelectorAll('.qrow'),function(r){var c=r.querySelector('input:checked');return r.querySelector('legend').textContent.trim()+' '+(c?c.nextElementSibling.textContent:'-')}).join(' | ')}],context:{pageUri:location.href,pageName:document.title}})})
 .then(function(r){if(!r.ok)throw 0;st.textContent='Thank you. We’ll email you a short plan with your first step.';lf.reset();window.gtag&&gtag('event','generate_lead',{form:'readiness'})})
 .catch(function(){st.innerHTML='That didn’t go through. Please email <a href="mailto:hello@onpointnexus.com">hello@onpointnexus.com</a>.'})})}
})();
""".replace("HSP", HS_PORTAL).replace("HSF", HS_FORM)

CSS += PL_CSS + FM_CSS + PT_CSS + STY_CSS
JS = JS.rstrip()
assert JS.endswith("})();")
JS = JS[:-5] + PL_JS + FM_JS + STY_JS + "})();\n" + pt_js()

# ------------------------------------------------------------------ data shared by menu, footer, pages
RUN, BUILD = "Run your business on AI", "Build your software with AI"
SVC_MENU = [  # slug, name, short, group
    ("ai-automation", "AI Automation & Workflows", "Routine work that runs itself.", RUN),
    ("ai-agents", "AI Assistants & Agents", "Helpers that answer, book and prepare.", RUN),
    ("ai-integration", "AI Integration", "AI inside the tools you already use.", RUN),
    ("data-dashboards", "Data & Dashboards", "Live numbers, every day.", RUN),
    ("voice-agents", "Healthcare Voice Agents", "Patient calls answered, day and night.", RUN),
    ("agentic-development", "Agentic Development", "Software built faster with AI agents.", BUILD),
    ("agent-bootcamp", "Agent Team Bootcamp", "Set up your own AI agent team.", BUILD),
    ("custom-software", "Custom Software & Mobile Apps", "Web, mobile and SaaS products.", BUILD),
    ("dedicated-engineers", "Dedicated Engineers", "Senior engineers on your team.", BUILD),
]


def header(cur):
    groups = ""
    for g in (BUILD, RUN):
        groups += f'<div><div class="grp">{g}</div>' + "".join(f'<a href="/services/{s}"><b>{n}</b><span>{d}</span></a>' for s, n, d, gg in SVC_MENU if gg == g) + "</div>"
    feat = f'''<a class="feat" href="/work/people-os"><span class="label" style="color:#9FDDEB">See it in practice</span><b>How AI agents built People OS</b><span>Our own HR and payroll product, from requirement to working system.</span><span style="color:#fff;display:inline-flex;gap:8px;align-items:center">Read the case study {ARROW}</span></a>'''
    cur_attr = lambda p: ' aria-current="page"' if cur == p else ""
    mob = f'<div class="grp">{BUILD}</div>' + "".join(f'<a href="/services/{s}">{n}</a>' for s, n, d, g in SVC_MENU if g == BUILD) + f'<div class="grp">{RUN}</div>' + "".join(f'<a href="/services/{s}">{n}</a>' for s, n, d, g in SVC_MENU if g == RUN) + '<div class="grp">Company</div><a href="/scaleos">ScaleOS</a><a href="/work">Work</a><a href="/how-we-work">How we work</a><a href="/about">About</a><a href="/ai-readiness">AI readiness check</a>' + f'<a class="btn" href="{BOOK}" data-ev="cta_book">Book a strategy session {ARROW}</a>'
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="hd"><div class="wrap">
 <a class="logo" href="/" aria-label="OnPoint Nexus home"><img src="/images/brand/logo-horizontal.png" alt="OnPoint Nexus" width="150" height="38"></a>
 <nav class="nav" aria-label="Main">
  <button id="svc-btn" aria-expanded="false" aria-controls="mega">Services {CHEV}</button>
  <a href="/scaleos"{cur_attr("/scaleos")}>ScaleOS</a><a href="/work"{cur_attr("/work")}>Work</a><a href="/how-we-work"{cur_attr("/how-we-work")}>How we work</a><a href="/about"{cur_attr("/about")}>About</a>
  <a class="btn sm" href="{BOOK}" data-ev="cta_book" style="color:#fff">Book a call</a>
 </nav>
 <button class="mtoggle" id="m-btn" aria-expanded="false" aria-controls="mnav" aria-label="Menu"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#071C24" stroke-width="1.6" stroke-linecap="round" aria-hidden="true"><path d="M4 9h16M4 15h16"/></svg></button>
 <div class="mega" id="mega">{feat}{groups}</div>
 <div class="progress" aria-hidden="true"></div>
</div></header>
<nav class="mnav" id="mnav" aria-label="Mobile">{mob}</nav>'''


def footer():
    col = lambda g: "".join(f'<a href="/services/{s}">{n}</a>' for s, n, d, gg in SVC_MENU if gg == g)
    return f'''<div class="ftwrap"><footer class="ft"><div class="wrap">
 <div class="cols">
  <div><img class="mk2" src="/images/brand/wordmark-light.png" alt="OnPoint Nexus" width="168" height="43"><p>We build AI agents and automations that give your team its time back.</p><p style="margin-top:14px">Dallas · Pointe-Claire · Mumbai · Pune · Kolhapur</p><button class="ftbot" type="button" data-point data-js hidden data-ev="point_open">{head_img("sm")}<span><b>Ask Point</b>Quick answers about our work</span></button></div>
  <div><b>Build your software</b>{col(BUILD)}<b style="margin-top:22px">Run your business</b>{col(RUN)}</div>
  <div><b>Company</b><a href="/work">Work</a><a href="/scaleos">ScaleOS</a><a href="/how-we-work">How we work</a><a href="/security">Data &amp; security</a><a href="/products">Products</a><a href="/about">About</a><a href="/careers">Careers</a></div>
  <div><b>Talk to us</b><a href="{BOOK}" data-ev="cta_book">Book a call</a><a href="mailto:hello@onpointnexus.com">hello@onpointnexus.com</a><a href="/ai-readiness">AI readiness check</a><a href="https://www.linkedin.com/company/onpoint-nexus/" target="_blank" rel="noopener">LinkedIn</a><a href="https://www.instagram.com/onpointnexus" target="_blank" rel="noopener">Instagram</a></div>
 </div>
 <div class="base"><span>© <span data-year>2026</span> OnPoint Nexus Pvt. Ltd. · Let's grow together.</span><span><a href="/privacy-policy">Privacy</a><a href="/terms">Terms</a></span></div>
</div></footer></div>
{widget()}'''


def page(path, title, desc, body, cur=None, extra_head=""):
    k = iter(range(1, 99))  # section numbers follow the order on the page, whatever order the sections were made in
    body = re.sub(r'(<span class="t-num"[^>]*>)\d\d', lambda x: f"{x[1]}{next(k):02d}", body)
    url = SITE + (path if path != "/" else "/")
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="OnPoint Nexus">
<meta property="og:url" content="{url}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/images/og/onpoint-og.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&family=Plus+Jakarta+Sans:wght@400;500&display=swap">
<link rel="stylesheet" href="/css/nx.css?v=22">
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag('js',new Date());gtag('config','{GA}');</script>
{extra_head}
</head>
<body>
{header(cur)}
<main id="main">
{body}
</main>
{footer()}
<script src="/js/nx.js?v=22" defer></script>
<script defer src="/_vercel/insights/script.js"></script>
</body>
</html>
'''


# ------------------------------------------------------------------ section helpers
_n = [0]


def tsec(name, inner, rail=None, alt=False, num=True, sid=None, dark=False):
    _n[0] += 1
    n = f'<span class="t-num" aria-hidden="true">{_n[0]:02d}</span>' if num else ""
    attrs = (f' data-rail="{e(rail)}"' if rail else "") + (f' id="{sid}"' if sid else "")
    return f'''<section class="t{" alt" if alt else ""}{" dark" if dark else ""}"{attrs}>
<div class="t-line" aria-hidden="true"><i></i></div><div class="t-node" aria-hidden="true"></div><div class="t-branch" aria-hidden="true"><i></i></div>{n}
<div class="wrap"><div class="stack"><span class="label">{name}</span>{inner}</div></div>
</section>'''


def reset():
    _n[0] = 0


def head(h, sub=None, w=780, tag="h2"):
    return f'<div class="t-head rv" style="max-width:{w}px;margin-top:-28px"><{tag} class="{"h1" if tag == "h1" else "h2"}">{h}</{tag}>' + (f'<p class="lead">{sub}</p>' if sub else "") + "</div>"


def ticks(items):
    return '<ul class="ticks">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def finale(h="Got a question?<br>Let's get to the point.", sub="Ask Point, our AI assistant, or book a call with our founder.", rail="Ask us", who=""):
    return f'''<section class="fin" data-rail="{rail}">
<svg class="sweep" viewBox="0 0 1440 200" preserveAspectRatio="none" aria-hidden="true"><path d="M64 0 C 64 120, 720 40, 720 196" stroke="#8FD6E6" stroke-width="1.5" fill="none" vector-effect="non-scaling-stroke"/></svg>
<div class="wrap"><button class="bot" type="button" data-point data-ev="point_open" aria-label="Ask Point, the OnPoint assistant"><span class="bd">{body_img()}</span><span class="hi">Tap me and ask</span></button>
<h2 class="big rv">{h}</h2><p class="lead rv" style="max-width:580px">{sub}</p>{ask_block()}{who}
<div class="row rv" style="justify-content:center"><a class="btn" href="{BOOK}" data-ev="cta_book">Book a strategy session {ARROW}</a><a class="btn ghost" href="/ai-readiness" data-ev="cta_readiness">Take the 2-minute AI readiness check</a></div></div>
</section>'''


# ------------------------------------------------------------------ pictures
TOOLS = [("Email", -150), ("WhatsApp", -95), ("Calendar", -35), ("Your CRM", 35), ("Spreadsheets", 95), ("Invoices", 150)]


def hero_visual(tools=TOOLS, toasts=None, cap="The point: AI connecting it all"):
    S, C, R = 560, 280, 210
    toasts = toasts or [("12 follow-ups sent", 2, 59, False), ("9 appointments booked", 61, 37, False), ("Invoice batch · approved by you", 25, 93, True)]
    lines, chips = [], ""
    for i, (name, ang) in enumerate(tools):
        a = math.radians(ang - 90)
        x, y = C + R * math.cos(a), C + R * math.sin(a)
        L = round(math.hypot(x - C, y - C))
        lines.append(f'<path class="ln" style="--len:{L};transition-delay:{i*0.18:.2f}s" d="M{C} {C}L{x:.0f} {y:.0f}" stroke="#8FD6E6" stroke-width="1.5" fill="none"/>')
        lines.append(f'<circle class="flow" r="3.5" fill="#1ABADC"><animateMotion dur="{2.6 + (i % 3) * .5}s" repeatCount="indefinite" path="M{x:.0f} {y:.0f}L{C} {C}"/></circle>')
        chips += f'<span class="tool" style="left:{x/S*100:.2f}%;top:{y/S*100:.2f}%;transition-delay:{i*0.18+.4:.2f}s">{e(name)}</span>'
    ts = "".join(f'<div class="toast" style="left:{x}%;top:{y}%"><i class="{"am" if a else ""}"></i>{e(t)}</div>' for t, x, y, a in toasts)
    return f'''<div class="hv" role="img" aria-label="Illustration: one point connects email, WhatsApp, calendar, CRM, spreadsheets and invoices; work flows between them and people approve what matters.">
<div class="glow"></div>
<svg viewBox="0 0 {S} {S}" aria-hidden="true">{"".join(lines)}<circle class="ringc" cx="{C}" cy="{C}" r="12" fill="none" stroke="#1ABADC" stroke-width="1.5"/><circle class="core" cx="{C}" cy="{C}" r="12" fill="#1ABADC"/></svg>
<span class="cap">{e(cap)}</span>{chips}{ts}</div>'''


def call_visual():
    says = [("ai", "Hello, this is the clinic's AI assistant. How can I help?"), ("", "I'd like to see a doctor about my knee. I'm a new patient."),
            ("ai", "I can offer Thursday at 9:30 or Friday at 2:00."), ("", "Thursday, please.")]
    wave = "".join(f'<i style="height:{h}px;animation-delay:{k * .09:.2f}s"></i>' for k, h in enumerate((8, 14, 22, 12, 26, 18, 10, 20, 28, 16, 9, 18, 24, 12)))
    log = "".join(f'<div class="say {k}" data-s="{i}">{e(t)}</div>' for i, (k, t) in enumerate(says))
    return f'''<div class="hv call" role="img" aria-label="Example: a voice agent answers a clinic call after hours, says it is an AI assistant and offers two times. The front desk approves the new patient visit.">
<div class="glow"></div><div class="call-box">
<div class="call-top"><span class="core"></span><div><b>Voice agent on a call</b><small>Example · 7:40 pm, front desk closed</small></div><span class="wave">{wave}</span></div>
<div class="call-log">{log}</div>
<div class="call-ok" data-s="4"><span class="mk p"></span><div><b>New patient visit</b><small>Thursday, 9:30 am</small></div><span class="state"><em class="wait">Waiting for your team</em><em class="done">Approved at 8:05 am</em></span></div>
</div></div>'''


def build_visual():
    rows = [("sys", "Your idea"), ("ai", "Agents plan, build and test")]
    chips = "".join(f'<div class="hp-chip c{i}" data-s="{i}"><span class="mk {k}"></span><b>{e(t)}</b></div>' for i, (k, t) in enumerate(rows))
    return f'''<div class="hv call hp lp"><div role="img" aria-label="Point, the OnPoint robot, waves beside two of its AI agents and a person holding a check mark. Example: your idea goes in, the agents plan, build and test it, and your team approves the release.">{loop("hero", 1240, 1040)}</div><span class="core"></span>{chips}
<div class="call-ok" data-s="2"><span class="mk p"></span><div><b>First release</b><small>Example</small></div><span class="state"><em class="wait">Waiting for your team</em><em class="done">Approved by your team</em></span></div>
{loop_btn()}</div>'''


def ill_flow(a="New enquiry", b="Your CRM", c="Reply sent"):
    return f'<div class="fl-row"><span class="fl-box">{a}</span><span class="fl-seg"><i></i></span><span class="fl-box">{b}</span><span class="fl-seg"><i style="animation-delay:.9s"></i></span><span class="fl-box">{c}</span></div>'


def ill_chat(q="Can I move my appointment to Friday?", a="Done. Friday 10:30 is booked and a confirmation is on its way."):
    return f'<div style="display:flex;flex-direction:column;gap:8px;width:100%"><span class="bub">{q}</span><span class="bub ai">{a}</span></div>'


def ill_hub(names=("Gmail", "Sheets", "Tally", "Zoho", "Slack")):
    s = ""
    for i, n in enumerate(names):
        a = math.radians(-90 + i * 360 / len(names))
        x, y = 150 + 105 * math.cos(a), 70 + 50 * math.sin(a)
        s += f'<line x1="150" y1="70" x2="{x:.0f}" y2="{y:.0f}" stroke="#8FD6E6" stroke-width="1.5"/><rect x="{x-30:.0f}" y="{y-12:.0f}" width="60" height="24" rx="12" fill="#fff" stroke="#E3EAED"/><text x="{x:.0f}" y="{y+4:.0f}" text-anchor="middle" font-family="Inter,sans-serif" font-size="11" fill="#071C24">{n}</text>'
    return f'<svg width="100%" height="140" viewBox="0 0 300 140" aria-hidden="true">{s}<circle cx="150" cy="70" r="9" fill="#1ABADC"/></svg>'


def ill_board():
    col = lambda t, cs, cls="": f'<div class="{cls}"><small>{t}</small>' + "".join(f"<span>{c}</span>" for c in cs) + "</div>"
    return f'<div class="board">{col("Agents building", ["Login screen", "Booking API"])}{col("You review", ["Payments"], "rvw")}{col("Live", ["Dashboard", "Reports"])}</div>'


def ill_bars():
    bars = "".join(f'<rect x="{20 + k*38}" y="{110 - h}" width="22" height="{h}" rx="4" fill="{"#1ABADC" if k == 6 else "#D7E6EA"}"/>' for k, h in enumerate((30, 44, 38, 56, 62, 70, 88)))
    return f'<svg width="100%" height="130" viewBox="0 0 300 130" aria-hidden="true">{bars}<path d="M31 84 L69 70 L107 76 L145 58 L183 52 L221 44 L259 26" stroke="#0B7590" stroke-width="1.5" fill="none"/><circle cx="259" cy="26" r="4" fill="#0B7590"/></svg>'


def ill_code():
    return f'''<div style="width:100%;font:12px/1.7 ui-monospace,Menlo,monospace;color:#3E4E56;background:#fff;border:1px solid var(--line);border-radius:12px;padding:12px 14px">
<div><span style="color:#0B7590">feature</span>/booking-calendar</div><div style="display:flex;gap:8px;align-items:center"><span class="mk ai" style="margin:0;width:8px;height:8px"></span>Tests passed · 48 of 48</div><div style="display:flex;gap:8px;align-items:center"><span class="mk p" style="margin:0;width:8px;height:8px"></span><span style="color:var(--amtxt)">Waiting for your review</span></div></div>'''


def ill_people():
    s = '<circle cx="150" cy="70" r="14" fill="#071C24"/>'
    for k in range(6):
        a = k * math.pi / 3
        x, y = 150 + 92 * math.cos(a), 70 + 48 * math.sin(a)
        s += f'<line x1="150" y1="70" x2="{x:.0f}" y2="{y:.0f}" stroke="#8FD6E6" stroke-width="1.5"/><circle cx="{x:.0f}" cy="{y:.0f}" r="7" fill="#1ABADC"/>'
    return f'<svg width="100%" height="140" viewBox="0 0 300 140" aria-hidden="true">{s}</svg>'


def ill_call():
    bars = "".join(f'<rect x="{k*9}" y="{22-h/2:.0f}" width="4" height="{h}" rx="2" fill="#1ABADC"/>' for k, h in enumerate((10, 18, 30, 22, 38, 26, 14, 32, 40, 24, 16, 28, 36, 20, 12)))
    return f'<div style="display:flex;flex-direction:column;gap:12px;width:100%;max-width:420px"><div style="display:flex;align-items:center;gap:14px"><svg width="136" height="44" viewBox="0 0 136 44" aria-hidden="true">{bars}</svg><span class="small muted">7:40 pm · front desk closed</span></div><span class="bub ai">I can book that for you. Is Thursday at 9:30 good?</span></div>'


ILL = {"call": ill_call, "flow": ill_flow, "chat": ill_chat, "hub": ill_hub, "board": ill_board, "bars": ill_bars, "code": ill_code, "people": ill_people}


def industry_art(seed, color):
    import random
    r = random.Random(seed)
    pts = [(r.randint(20, 280), r.randint(30, 370)) for _ in range(9)]
    hub = (150, 200)
    s = f'<rect width="300" height="400" fill="{color}"/>'
    for x, y in pts:
        s += f'<line x1="{hub[0]}" y1="{hub[1]}" x2="{x}" y2="{y}" stroke="#8FD6E6" stroke-width="1.2"/>'
    for x, y in pts:
        s += f'<circle cx="{x}" cy="{y}" r="6" fill="#fff" stroke="#9FB9C2" stroke-width="1.2"/>'
    s += f'<circle cx="{hub[0]}" cy="{hub[1]}" r="22" fill="rgba(26,186,220,.15)"/><circle cx="{hub[0]}" cy="{hub[1]}" r="10" fill="#1ABADC"/>'
    return f'<svg viewBox="0 0 300 400" preserveAspectRatio="xMidYMid slice" aria-hidden="true">{s}</svg>'
