"""Point tells the story: short moving scenes with a few words on each, in the style of the ScaleOS presentation.
Everything is drawn by the page itself (no video file), so nothing can refuse to start. One stage has two shapes: wide for computers, tall for phones.
Cyan is an agent, amber is a person deciding. Every number and message in a scene is an example, and the page says so."""
import html, json
e = html.escape

# scene: name in the chapter list, light or dark, then (seconds, words on screen). "" means no words. *x* is said by a person.
SCENES = {
    "hello": ("Hello", 0, [(1.4, ""), (2.6, "")]),
    "sort": ("Your inbox", 1, [(3.0, "One inbox. Everything mixed."), (4.8, "Point reads. Point sorts.")]),
    "team": ("The team", 0, [(5.4, "The agents do the work."), (3.4, "*Your team decides.*")]),
    "open": ("Point and the team", 1, [(3.6, ""), (3.8, ""), (4.0, "")]),
    "steps": ("Three steps", 1, [(3.4, ""), (3.4, ""), (3.4, ""), (2.6, "")]),
    "inbox": ("Your inbox", 1, [(4.2, "One inbox. Everything mixed."), (7.4, "Point reads. Point sorts."), (3.8, "The urgent one comes to a person."), (4.4, "You approve. It goes.")]),
    "pay": ("Salary day", 1, [(3.2, "Salary day. 300 people."), (5.0, "Point checks every one."), (4.2, "A few need a person."), (5.0, "You approve. Everyone gets a payslip.")]),
    "talk": ("Not a chatbot", 0, [(4.4, "A chatbot talks."), (6.4, "An agent finishes the job.")]),
    "roles": ("Who does what", 1, [(2.4, "AI understands."), (2.4, "A workflow carries it."), (2.4, "An agent does the work."), (2.8, "*A person decides.*"), (6.4, "Four roles. One job done.")]),
    "flow": ("Every job", 0, [(7.2, "Every job runs the same way.")]),
    "hub": ("Step by step", 0, [(2.8, "Start with one job."), (2.8, "Then the next."), (5.2, "Then your whole company.")]),
    "ask": ("Your turn", 0, [(4.2, "")]),
}

CSS = r"""
/* the story: Point and a few words */
.st{display:flex;flex-direction:column;gap:18px}
.st-v{position:relative;width:100%;aspect-ratio:16/9;border-radius:28px;overflow:hidden;background:#04161D;border:1px solid rgba(255,255,255,.1);cursor:default}
.t:not(.dark) .st-v{border-color:var(--line)}
.st-po{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}.st.run .st-po{display:none}
.stg{position:absolute;left:0;top:0;width:1600px;height:900px;transform-origin:0 0;color:#fff;font:400 24px/1.4 var(--b);-webkit-user-select:none;user-select:none;--ez:cubic-bezier(.2,.8,.2,1)}
.st.tall .st-v{aspect-ratio:9/11;border-radius:22px}.st.tall .stg{width:900px;height:1100px}
.stg *{box-sizing:border-box}.stg p,.stg b{margin:0}
.sx{position:absolute;inset:0;background:#071C24;animation:sxin .6s both}.sx.lt{background:var(--alt);color:var(--ink)}.sx.bye{animation:none;opacity:0;transition:opacity .5s}@keyframes sxin{from{opacity:0}}
.st.hold .stg *{animation-play-state:paused!important}
.sx-c{position:absolute;left:80px;right:80px;top:52px;font:500 64px/1.12 var(--h);letter-spacing:-.035em;color:#fff;z-index:9;animation:sxup .6s var(--ez) both}.sx-c.lt{color:var(--ink)}.sx-c.am{color:#F5A524}.sx-c.lt.am{color:#8A5300}@keyframes sxup{from{opacity:0;transform:translateY(24px)}}
.sx-c.low{top:auto;bottom:58px;font-size:74px;text-shadow:0 2px 30px rgba(4,20,27,.8)}.tall .sx-c{left:50px;right:50px;top:44px;font-size:54px}.tall .sx-c.low{top:auto;bottom:60px;font-size:72px}
/* the puppets: sharp cut-out pictures, moved by script. Sizes follow the drawings: 89 dots for each unit */
.sp{position:absolute;left:0;top:0;width:284px;height:338px;transform-origin:50% 93%;transition:transform 1s cubic-bezier(.5,0,.15,1),opacity .5s;z-index:7}
.sp .b,.sp .n{position:absolute;inset:0}.sp .b{animation:spb 3.6s ease-in-out infinite}.sp .n{transform-origin:55% 90%;transition:transform .5s var(--ez)}
.sp u{position:absolute;display:block;background-repeat:no-repeat}
.sp .pb{left:9.375%;top:57.9%;width:90.625%;height:42.1%;background-image:url(/images/pup/point-body.webp);background-size:100% 100%}
.sp .pa{left:1.5625%;top:47.37%;width:42.1875%;height:43.42%;background-image:url(/images/pup/point-arm.webp);background-size:1200% 100%}
.sp .ph{left:15.625%;top:0;width:78.125%;height:67.105%;background-image:url(/images/pup/point-head.webp);background-size:1100% 300%;background-position:50% 0}
.sp.man{width:214px;height:263px}.sp.man .b{animation:none}.sp.man u{inset:0;background-image:url(/images/pup/person.webp);background-size:1000% 100%}
.sp.ag{width:199px;height:280px}.sp.ag u{inset:0;background-size:200% 100%}.sp.ag .b{animation-duration:4.1s}.sp.spec u{background-image:url(/images/pup/planner.webp)}.sp.build u{background-image:url(/images/pup/builder.webp)}.sp.test u{background-image:url(/images/pup/tester.webp)}.sp.ship u{background-image:url(/images/pup/release.webp)}
.sp::before{content:"";position:absolute;left:18%;right:14%;bottom:-12px;height:24px;border-radius:50%;background:radial-gradient(closest-side,rgba(0,0,0,.5),transparent)}.sp.man::before{left:8%;right:20%;bottom:0}.sp.ag::before{left:16%;right:16%;bottom:-8px}.lt .sp::before{background:radial-gradient(closest-side,rgba(7,28,36,.24),transparent)}
.sp.zz .n{transform:rotate(-5deg)}.sp.hop .n{animation:sph .7s var(--ez)}.sp.bz .n{animation:spz .5s ease-in-out infinite alternate}.sp.dim{opacity:.55}
@keyframes spb{50%{transform:translateY(-10px)}}@keyframes sph{0%{transform:scale(1.06,.9)}35%{transform:translateY(-54px) scale(.97,1.05)}75%{transform:scale(1.05,.93)}}@keyframes spz{from{transform:rotate(-3deg)}to{transform:rotate(3deg)}}
/* backdrops */
.bk{position:absolute;inset:0;background:linear-gradient(#DCE8EB,#E9F1F3 46%,#F4F8F9 46.2%,#EEF5F6)}.bk.d{background:radial-gradient(60% 34% at 72% 96%,rgba(26,140,170,.55),transparent),radial-gradient(46% 26% at 22% 92%,rgba(26,120,150,.35),transparent),linear-gradient(#06161D,#082029 57%,#04131A 57.2%,#0A2A36)}
.bk::after{content:"";position:absolute;left:0;right:0;top:var(--l,82%);height:5px;background:#5FD3EC;box-shadow:0 0 26px 2px rgba(26,186,220,.55)}
.st.mini .st-v{border-radius:32px;border:0;background:#E9F1F3}.st.mini .st-p{width:44px;min-width:0;height:44px;padding:0;border-radius:50%;background:rgba(7,28,36,.5);color:#fff}.st.mini .st-b{position:absolute;right:16px;top:16px;z-index:13;display:block;width:44px;height:44px}.st.mini .core{position:absolute;left:49%;bottom:0;width:1px;height:1px}.st.mini .st-b[hidden]{display:none}.st.mini{position:relative;display:block}.st.mini .st-p svg{width:14px;height:14px}
.tg{position:absolute;z-index:9;display:flex;align-items:center;gap:16px;padding:18px 30px;border-radius:99px;background:#fff;color:var(--ink);font:500 34px/1.2 var(--h);letter-spacing:-.02em;white-space:nowrap;box-shadow:0 24px 60px -20px rgba(7,28,36,.45);opacity:0;transform:translateY(20px) scale(.85);transition:opacity .35s,transform .5s cubic-bezier(.3,1.5,.5,1)}.tg.v{opacity:1;transform:none}.tg::before{content:"";width:18px;height:18px;background:var(--amber);transform:rotate(45deg)}
.jc{position:absolute;left:0;top:0;width:104px;height:78px;border-radius:14px;background:#fff;border:3px solid var(--node);z-index:9;opacity:0;box-shadow:0 20px 40px -14px rgba(7,28,36,.4);transition:transform .8s cubic-bezier(.45,-.1,.3,1.1),opacity .3s,border-color .3s}.jc::before{content:"";position:absolute;left:14px;right:34px;top:17px;height:9px;border-radius:9px;background:#0B7590;box-shadow:0 17px #C9E3EB,0 34px #C9E3EB}.jc.am{border-color:var(--amber)}
.nm{position:absolute;z-index:8;width:280px;margin-left:-140px;text-align:center;font:500 34px/1.2 var(--h);letter-spacing:-.025em;color:#8AA3AD;transition:color .3s}.nm.v{color:#fff}.nm.am.v{color:var(--amber)}
.srs{position:absolute;display:block}.sl{position:absolute;text-align:center;font:500 36px/1 var(--h);letter-spacing:-.03em;color:#6E8791;transition:color .3s;z-index:3}.sl.v{color:var(--ink)}
.sy{position:absolute;z-index:8;background:#fff;color:var(--ink);font:500 38px/1.25 var(--h);letter-spacing:-.02em;padding:22px 32px;border-radius:30px 30px 30px 6px;white-space:nowrap;animation:syp .45s cubic-bezier(.3,1.5,.5,1) both;transform-origin:0 100%;box-shadow:0 26px 70px -24px rgba(7,28,36,.55)}@keyframes syp{from{opacity:0;transform:scale(.6)}}
.sx-w{position:absolute;left:50%;top:74px;width:330px;transform:translateX(-50%);opacity:0;transition:opacity .8s}.sx-w.v{opacity:1}
.sx-l{position:absolute;left:50%;top:640px;width:1100px;height:340px;margin-left:-550px;background:radial-gradient(closest-side,rgba(26,186,220,.4),transparent);opacity:.3;transition:opacity 1.2s}.sx-l.v{opacity:1}
/* inbox */
.en{position:absolute;left:0;top:0;width:246px;height:62px;border-radius:16px;background:#fff;border:1.5px solid var(--line);box-shadow:0 14px 30px -16px rgba(7,28,36,.4);display:flex;align-items:center;gap:14px;padding:0 16px;font-size:20px;font-weight:500;color:var(--ink);white-space:nowrap;opacity:0;transition:transform .75s cubic-bezier(.45,0,.2,1.05),opacity .35s,background .3s,border-color .3s}.en svg{flex:none;width:28px}.en.am{background:#FFF6E4;border-color:var(--amber);color:#8A5300}
.tall .en{width:370px;font-size:28px}
.la{position:absolute;width:490px;height:124px;border-radius:26px;background:#fff;border:1.5px solid var(--line);opacity:0;transform:translateX(80px);transition:transform .7s var(--ez),opacity .5s,box-shadow .25s,border-color .25s}.la.v{opacity:1;transform:none}.la.dim{opacity:.18}.la.hit{border-color:var(--node);box-shadow:0 0 0 6px rgba(26,186,220,.16)}
.la b{position:absolute;left:28px;top:24px;font:500 32px var(--h);letter-spacing:-.03em;color:var(--ink)}.la u{position:absolute;right:28px;top:14px;text-decoration:none;font:500 62px/1.4 var(--h);color:var(--accent)}.la s{position:absolute;left:28px;bottom:20px;height:10px;width:0;border-radius:9px;background:var(--node);transition:width .4s}
.tall .la{width:480px;height:82px}.tall .la b{top:20px}.tall .la u{top:8px;font-size:46px}.tall .la s{display:none}
.cd{position:absolute;left:560px;top:200px;width:640px;padding:36px 40px;background:#fff;border-radius:34px;border:1.5px solid var(--line);box-shadow:0 60px 130px -40px rgba(7,28,36,.5);opacity:0;transform:translateY(60px) scale(.92);transition:opacity .45s,transform .7s cubic-bezier(.3,1.25,.5,1);z-index:10}.cd.v{opacity:1;transform:none}.tall .cd{left:60px;top:210px;width:780px}
.cd h4{margin:18px 0 16px;font:500 38px/1.2 var(--h);letter-spacing:-.03em;color:var(--ink)}.cd i{display:block;height:14px;border-radius:9px;background:#DCE7EB;margin:13px 0}.cd em{display:inline-block;margin-top:18px;background:var(--ink);color:#fff;border-radius:99px;padding:14px 40px;font:500 28px var(--b);transition:background .3s,transform .2s}.cd.ok em{background:#146B4A;transform:scale(1.05)}
.cp{display:inline-flex;align-items:center;gap:12px;border-radius:99px;padding:9px 22px;font-size:22px;font-weight:500;background:#FFF6E4;color:#8A5300}.cp::before{content:"";width:12px;height:12px;background:var(--amber);transform:rotate(45deg)}.ok .cp{background:#E3F6EC;color:#146B4A}.ok .cp::before{border-radius:50%;background:#1E9A69}
/* salary day */
.pp{position:absolute;width:24px;height:34px;color:#C3D0D5;transition:color .25s,transform .9s cubic-bezier(.4,0,.2,1.1),opacity .6s}.pp svg{display:block;width:100%;height:100%}.pp.c{color:var(--node)}.pp.a{color:var(--amber);transform:scale(1.7);z-index:3}.pp.g{color:#1E9A69}
.scn{position:absolute;width:6px;border-radius:9px;background:var(--node);box-shadow:0 0 60px 24px rgba(26,186,220,.35);opacity:0;transition:transform 3.6s linear,opacity .3s}
.sixx{position:absolute;height:80px;border-radius:22px;background:#FFF6E4;border:1.5px solid #F6D79A;color:#8A5300;font:500 28px/77px var(--h);letter-spacing:-.02em;padding:0 26px;white-space:nowrap;opacity:0;transform:translateX(-70px) scale(.8);transition:opacity .4s,transform .7s cubic-bezier(.3,1.25,.5,1),background .4s,border-color .4s,color .4s}.sixx.v{opacity:1;transform:none}.sixx.ok{background:#E3F6EC;border-color:#9FD9BC;color:#146B4A}
.cn{position:absolute;font:500 60px/1.1 var(--h);letter-spacing:-.04em;color:var(--ink)}.cn small{font:400 28px var(--b);letter-spacing:0;color:var(--muted);margin-left:14px}
.slp{position:absolute;left:0;top:0;width:62px;height:78px;border-radius:7px;background:#fff;border:1.5px solid #BFD8E0;box-shadow:0 5px 12px rgba(0,0,0,.18);opacity:0;z-index:4;transition:transform 1.1s cubic-bezier(.4,0,.5,1),opacity .9s}.slp::before{content:"";position:absolute;left:10px;right:10px;top:13px;height:5px;background:#9fc6d2;box-shadow:0 12px #d5e2e6,0 24px #d5e2e6,0 36px #d5e2e6}
/* talk */
.hf{position:absolute;top:180px;width:700px;height:620px;border-radius:36px;overflow:hidden;transition:opacity .6s,transform .9s var(--ez)}.hf.l{left:70px;background:#0D2C37}.hf.r{right:70px;background:#fff}.tall .hf{left:50px;right:50px;top:170px;width:auto;height:800px}
.bu{position:absolute;height:60px;border-radius:26px;background:#1d4553;opacity:0}.bu.u{background:#2c6475}.bu.v{animation:syp .4s cubic-bezier(.3,1.4,.5,1) both;opacity:1}
.jb{position:absolute;left:44px;right:44px;height:84px;border-radius:20px;background:var(--alt);font-size:30px;font-weight:500;line-height:84px;padding-left:92px;color:var(--ink);opacity:.35;transition:opacity .4s,background .4s}.jb.v{opacity:1;background:#E9F6FA}.jb::before{content:"";position:absolute;left:30px;top:24px;width:36px;height:36px;border-radius:50%;border:3px solid #B9CBD2;transition:.3s}.jb.v::before{background:var(--node);border-color:var(--node)}.jb.v::after{content:"";position:absolute;left:43px;top:31px;width:10px;height:17px;border:solid #fff;border-width:0 4px 4px 0;transform:rotate(42deg)}.jb.am.v{background:#FFF6E4}.jb.am.v::before{background:var(--amber);border-color:var(--amber)}
/* hub */
.sx>svg.w{position:absolute;inset:0;width:100%;height:100%}.sx line{stroke:rgba(143,214,230,.16);stroke-width:4;transition:stroke .6s}.sx line.v{stroke:var(--thread);stroke-dasharray:10 14;animation:sdd 1s linear infinite}@keyframes sdd{to{stroke-dashoffset:-24}}
.nd{position:absolute;width:236px;height:104px;margin:-52px 0 0 -118px;border-radius:30px;background:#0D2C37;border:2px solid rgba(143,214,230,.18);display:flex;align-items:center;justify-content:center;font:500 31px var(--h);letter-spacing:-.025em;color:#8AA3AD;transition:.6s cubic-bezier(.3,1.4,.5,1)}.nd.v{background:var(--node);color:var(--ink);border-color:var(--node);box-shadow:0 0 70px -6px rgba(26,186,220,.6);transform:scale(1.06)}
.co{position:absolute;width:340px;height:340px;margin:-170px 0 0 -170px;border-radius:50%;background:radial-gradient(#0f3a48,#0a2833);border:3px solid var(--node);box-shadow:0 0 120px -10px rgba(26,186,220,.55)}.co b{position:absolute;left:0;right:0;bottom:26px;text-align:center;font:500 42px var(--h);letter-spacing:-.04em;z-index:9}
/* who does what, every job */
.rl{position:absolute;width:310px;height:410px;border-radius:36px;background:#fff;border:1.5px solid var(--line);text-align:center;opacity:0;transform:translateY(80px);transition:opacity .5s,transform .8s var(--ez),box-shadow .4s,border-color .4s}.rl.v{opacity:1;transform:none}.rl.hit{border-color:var(--node);box-shadow:0 0 0 10px rgba(26,186,220,.15)}.rl.p.hit{border-color:var(--amber);box-shadow:0 0 0 10px rgba(245,165,36,.18)}
.rl svg,.rl img{display:block;width:170px;height:170px;margin:38px auto 0;object-fit:contain}.rl b{display:block;font:500 42px/1.3 var(--h);letter-spacing:-.035em;margin-top:14px;color:var(--ink)}.rl span{font-size:28px;color:var(--muted)}.tall .rl{width:380px;height:390px}
.tk{position:absolute;left:0;top:0;width:120px;height:84px;border-radius:16px;background:#fff;border:3px solid var(--node);display:grid;place-items:center;opacity:0;box-shadow:0 20px 40px -14px rgba(7,28,36,.35);transition:transform .8s cubic-bezier(.5,0,.2,1),opacity .4s;z-index:9}.tk svg{width:56px}
.fk{position:absolute;width:180px;height:180px;margin:-90px 0 0 -90px;border-radius:50%;background:#0D2C37;border:4px solid rgba(143,214,230,.25);display:flex;align-items:center;justify-content:center;transition:.5s cubic-bezier(.3,1.4,.5,1)}.fk svg{width:86px;height:86px;fill:none;stroke:#8AA3AD;stroke-width:1.7;stroke-linecap:round;stroke-linejoin:round;transition:.4s}.fk b{position:absolute;top:200px;left:-60px;width:300px;text-align:center;font:500 36px var(--h);letter-spacing:-.03em;color:#8AA3AD;transition:.4s}
.fk.v{background:var(--node);border-color:var(--node);transform:scale(1.08);box-shadow:0 0 80px -8px rgba(26,186,220,.7)}.fk.v svg{stroke:var(--ink)}.fk.v b{color:#fff}.fk.h.v{background:var(--amber);border-color:var(--amber);box-shadow:0 0 80px -8px rgba(245,165,36,.7)}.fk.h.v b{color:var(--amber)}
.tall .fk{width:136px;height:136px;margin:-68px 0 0 -68px}.tall .fk svg{width:66px;height:66px}.tall .fk b{left:170px;top:36px;width:480px;text-align:left;font-size:46px}
.fln{position:absolute;background:rgba(143,214,230,.25)}
/* controls */
.st-x{font-size:14.5px;color:#9DB3BC}.t:not(.dark) .st-x{color:var(--muted)}
.st .st-go{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);z-index:13;box-shadow:0 14px 40px rgba(0,0,0,.35)}
.st-e{position:absolute;z-index:13;left:45%;right:6%;top:50%;transform:translateY(-50%);display:flex;flex-direction:column;align-items:flex-start;gap:24px;animation:sxup .7s .5s var(--ez) both}.st-e p{font:500 clamp(28px,4.4vw,60px)/1.08 var(--h);letter-spacing:-.035em;color:#fff}.tall .st-e{left:24px;right:24px;top:26px;transform:none;gap:16px}
.st-b{display:grid;grid-template-columns:auto minmax(0,1fr);gap:20px;align-items:center}
.st-p{height:48px;min-width:112px;padding:0 20px 0 17px;border:0;border-radius:999px;background:#fff;color:var(--ink);font:500 15px var(--b);display:inline-flex;align-items:center;justify-content:center;gap:10px;cursor:pointer}.st-p svg{width:14px;height:14px;fill:currentColor}.t:not(.dark) .st-p{background:var(--dark);color:#fff}
.st-l{display:flex;gap:10px;list-style:none;margin:0;padding:0}.st-l li{flex:1 1 0;min-width:0}.st-l button{position:relative;display:block;width:100%;min-height:44px;padding:14px 0 0;border:0;background:none;text-align:left;font:500 14.5px/1.3 var(--b);color:#9DB3BC;cursor:pointer;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.st-l button:hover,.st-l .on button{color:#fff}
.t:not(.dark) .st-l button{color:var(--muted)}.t:not(.dark) .st-l button:hover,.t:not(.dark) .st-l .on button{color:var(--ink)}
.st-l button::before,.st-l i{content:"";position:absolute;left:0;top:0;height:4px;border-radius:9px;width:100%;background:rgba(143,214,230,.25)}.st-l i{background:var(--node);width:0}.t:not(.dark) .st-l button::before{background:#D5E3E8}
@media (max-width:760px){.st-b{gap:14px}.st-l{gap:6px}.st-l button{font-size:0;padding:20px 0}.st-l button::before,.st-l i{top:20px}}
"""

JS = r"""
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
"""


def data_of(names):
    data = [dict(n=n, l=SCENES[n][1], s=[list(x) for x in SCENES[n][2]]) for n in names]
    return f'<script type="application/json">{json.dumps(data, ensure_ascii=False)}</script>'


ATTR = 'data-story data-still="/images/pup/point.webp" data-word="/images/brand/wordmark-light.png"'


def story(names, title, cta="", poster="/images/pup/s_team.webp", ex=True):
    """names: the scenes, in order. title: what the story shows, in words. cta: html for the last scene."""
    li = "".join(f'<li><button type="button">{SCENES[n][0]}<i></i></button></li>' for n in names)
    words = " ".join(w.strip("*") for n in names for _, w in SCENES[n][2] if w)
    return (f'<div class="st rv" {ATTR}>{data_of(names)}'
            f'<div class="st-v"><div role="img" aria-label="{e(title)} {e(words)}"><img class="st-po" src="{poster}" alt="" width="1280" height="800" loading="lazy"><div class="stg" aria-hidden="true"></div></div>'
            + (f'<div class="st-e" hidden><p>Show us one job that takes too long.</p>{cta}</div>' if cta else "") +
            f'</div><div class="st-b" hidden><button class="st-p" type="button">Pause</button><ol class="st-l">{li}</ol></div>{'<p class="st-x">The messages and numbers are examples.</p>' if ex else ""}</div>')


def mini(name, title, w, h):
    """One small scene that repeats, for the top of a page."""
    return (f'<div class="st mini" {ATTR} data-mini="{w}x{h}">{data_of([name])}<div class="st-v" style="aspect-ratio:{w}/{h}"><div role="img" aria-label="{e(title)}">'
            f'<img class="st-po" src="/images/pup/first-{name}.webp" alt="" width="{w}" height="{h}" fetchpriority="high"><div class="stg" aria-hidden="true" style="width:{w}px;height:{h}px"></div></div></div>'
            f'<div class="st-b" hidden><button class="st-p" type="button">Pause</button></div><span class="core" aria-hidden="true"></span></div>')


# ---------------------------------------------------------------- what it can take off your desk
DESK = [("Sales", ["Answers new enquiries", "Prepares quotes", "Follows up on time"]),
        ("Customer support", ["Answers common questions", "Sorts complaints by urgency", "Keeps track of every request"]),
        ("Front desk", ["Answers calls", "Books visits", "Sends reminders"]),
        ("Finance", ["Reads invoices", "Matches payments", "Reminds late payers"]),
        ("HR", ["Checks salary sheets", "Keeps track of leave", "Answers staff questions"]),
        ("Purchasing", ["Compares supplier quotes", "Chases late deliveries", "Warns you when stock is low"]),
        ("Operations", ["Plans the day", "Fills in reports", "Points out delays early"]),
        ("Leadership", ["Sums up the day each morning", "Collects approvals in one place", "Finds answers in your files"])]

CSS += r"""
/* pick a department */
.dk{display:grid;grid-template-columns:minmax(0,300px) minmax(0,1fr);gap:56px;align-items:center}
.dk-p{position:relative;width:230px;margin:0 auto}.dk-p img{display:block;width:100%;height:auto}.dk-p .eyes{--ex:54.7%;--ey:42.5%;--ew:25%;--eh:9.3%}.dk-p.hop{animation:dkh .6s cubic-bezier(.2,.8,.2,1)}@keyframes dkh{35%{transform:translateY(-22px)}75%{transform:scale(1.03,.97)}}
.dk-t{display:flex;flex-wrap:wrap;gap:10px}.dk-t button{height:46px;padding:0 20px;border-radius:999px;border:1px solid #CBD9DE;background:#fff;font:500 16px var(--b);color:var(--ink);cursor:pointer}.dk-t button:hover{border-color:var(--accent)}.dk-t button[aria-pressed=true]{background:var(--dark);border-color:var(--dark);color:#fff}
.dk-l{list-style:none;margin:26px 0 0;padding:0;border-radius:24px;background:#fff;border:1px solid var(--line);overflow:hidden}.dk-l li{display:flex;align-items:center;gap:18px;padding:19px 26px;font-size:20px;color:var(--ink);border-top:1px solid var(--line)}.dk-l li:first-child{border-top:0}.dk-l .mk{margin:0;flex:none;width:12px;height:12px}.dk-l .p{background:#FFFAF0;color:var(--amtxt)}
.dk-l.go li{animation:dkl .5s both}.dk-l.go li:nth-child(2){animation-delay:.12s}.dk-l.go li:nth-child(3){animation-delay:.24s}.dk-l.go li:nth-child(4){animation-delay:.4s}@keyframes dkl{from{opacity:0;transform:translateX(-14px)}}
@media (max-width:960px){.dk{grid-template-columns:minmax(0,1fr);gap:24px}.dk-p{width:150px;margin:0}}
@media (max-width:760px){.dk-t{gap:8px}.dk-t button{padding:0 16px;font-size:15px;height:44px}.dk-l li{padding:16px 18px;font-size:18px;gap:14px}}
"""
JS += r"""
document.querySelectorAll('[data-desk]').forEach(function(d){var D=JSON.parse(d.querySelector('script').textContent),bs=[].slice.call(d.querySelectorAll('.dk-t button')),l=d.querySelector('.dk-l'),p=d.querySelector('.dk-p');
 bs.forEach(function(b,i){b.addEventListener('click',function(){bs.forEach(function(x,j){x.setAttribute('aria-pressed',j===i)});D[i].forEach(function(t,j){l.children[j].lastChild.textContent=t});l.classList.remove('go');p.classList.remove('hop');void l.offsetWidth;l.classList.add('go');p.classList.add('hop')})})});
"""


def desk():
    from nx_play import MK
    from nx_point import body_img
    b = "".join(f'<button type="button" aria-pressed="{"false" if i else "true"}">{n}</button>' for i, (n, _) in enumerate(DESK))
    li = "".join(f'<li>{MK("ai")}<span>{t}</span></li>' for t in DESK[0][1])
    return (f'<div class="dk rv" data-desk><script type="application/json">{json.dumps([x for _, x in DESK])}</script><div class="dk-p" aria-hidden="true">{body_img()}</div>'
            f'<div><div class="dk-t">{b}</div><ul class="dk-l" aria-live="polite">{li}<li class="p">{MK("p")}<span>Your team approves what matters</span></li></ul></div></div>')
