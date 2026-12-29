"""All pages of the v6 site."""
from nx_core import *
from nx_play import play, sc, k, bb, chips, wire, hub, screen, bar, wave, sw, MK
from nx_film import film, crew, loop, loop_btn, CARDS
from nx_services import SERVICES
from nx_cases import CS, IMG

import json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..") + "/"


def write(rel, text):
    import os
    p = ROOT + rel
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w").write(text)


def hero(copy, vis, sub=False):
    return f'''<section class="hero{" sub" if sub else ""}" data-rail="Start">
<svg class="connector" aria-hidden="true"><path class="dash" d="" stroke="#8FD6E6" stroke-width="1.5" fill="none" stroke-dasharray="4 6"/><path class="lit" d="" fill="none"/></svg>
<div class="wrap"><div class="copy">{copy}</div><div class="vis">{vis}</div></div></section>'''


PH = "/images/placeholders/"
PIC = "/images/crew/"  # Point and the crew, light pictures
CASES = [  # slug, img, metric, metric label, meta, title, cats
    ("people-os", "/images/home/people-os.webp", "13", "AI agents on the build", "HR and payroll · Our own product", "People OS: an HR and payroll product, built with a team of AI agents", "ai software"),
    ("bid-process-automation", PIC + "p_bid.webp", "10", "AI agents, 3 human decisions", "Workflow automation · Working prototype", "Bid process automation: from a tender to a bid that's ready to approve", "ai"),
    ("semilynx", "/images/semilynx/worker-960.webp", "AR", "smart glasses", "Manufacturing · USA", "Live expert help for factory technicians, through Google Glass", "ai software"),
    ("clinical-trac", IMG + "clip.webp", "52", "schools", "Clinical education · USA", "The training platform used by 52 US respiratory therapy schools", "software"),
    ("ontrack-agent", IMG + "video.webp", "2×", "monthly revenue", "Real estate · USA", "From WordPress to an AI-powered SaaS, with monthly revenue doubled", "ai software"),
    ("vidanta", IMG + "resort.webp", "1", "member platform", "Hospitality · USA and Mexico", "One membership and booking platform for Vidanta's resort club", "software"),
    ("pininfarina", IMG + "battista.webp", "AR", "companion app", "Automotive · Germany", "The AR companion app for the Pininfarina Battista", "software"),
    ("quickheal", IMG + "quickheal.webp", "UX", "full redesign", "Cybersecurity · India", "A complete redesign for QuickHeal, India's leading antivirus brand", "software"),
    ("ifound-agent", IMG + "ifound-new.webp", "SaaS", "modernised", "Real estate · USA", "Modernising iFound Agent's real estate platform", "software"),
    ("open-houses-direct", IMG + "houses.webp", "Map", "first search", "Real estate · USA", "Open houses on one map, for buyers and agents", "software"),
    ("building-pulse", IMG + "clock.webp", "AI", "workspace assistant", "Our own product", "PulseWork OS: attendance, leave, projects and an AI assistant in one workspace", "ai"),
]


def case_card(c, light=True):
    slug, img, num, ml, meta, title, cats = c
    return (f'<a class="pc rv" href="/work/{slug}" data-cat="{cats}"><div class="pic"><img src="{img}" alt="" loading="lazy"></div>'
            f'<div class="m"><b>{num}</b><span>{ml}</span></div><small>{meta}</small><span class="tt">{title}</span></a>')


def proof_block_(title="Proof, not promises.", sub="Numbers from our own work, and a look at the AI agent team we run on ourselves.", rail="Proof", cases=True, rid="cr"):
    counters = '<div class="counters">' + "".join(f'<div class="counter rv"><b data-count="{n}" data-suffix="{suf}">{n}{suf}</b><span>{d}</span></div>' for n, suf, d in (
        (130, "+", "systems shipped for clients since 2021"), (35, "+", "engineers, designers and AI specialists"), (531, "", "pull requests merged by our own 13-agent team in its first ten days"), (5, "", "offices across the USA, Canada and India"))) + "</div>"
    board = ('<div class="lb rv" data-live><div class="lb-top"><span class="live">Our agent team · live board</span><span>Illustration</span></div>'
             '<div class="lb-cols"><div class="lb-col"><small>Agents building</small><div class="lb-list"></div></div><div class="lb-col rvw"><small>In review</small><div class="lb-list"></div></div><div class="lb-col done"><small>Merged</small><div class="lb-list"></div></div></div>'
             '<p class="lb-foot">This is how we build <b>our own HR and payroll platform</b>: specialised agents plan, build and test; people approve every release.</p></div>')
    rail_ = ""
    if cases:
        rail_ = (f'<div class="rail-row rv"><h3 class="h3">Selected work</h3><div class="row"><div class="arrows"><button type="button" data-rail-prev aria-controls="{rid}" aria-label="Previous projects">&#8592;</button><button type="button" data-rail-next aria-controls="{rid}" aria-label="Next projects">&#8594;</button></div><a class="tlink" href="/work">All case studies {ARROW}</a></div></div>'
                 f'<div class="cases" id="{rid}" tabindex="0" aria-label="Case studies">' + "".join(case_card(c) for c in CASES) + "</div>")
    mq = '<div class="marquee rv" aria-label="Selected clients"><div class="mq">' + "".join(f"<span>{l}</span>" for l in LOGOS * 2) + "</div></div>"
    return tsec("Proof", head(title, sub) + f'<div class="g2" style="gap:48px;align-items:center">{counters}{board}</div>' + rail_ + mq, rail=rail, dark=True)


LOGOS = ("Reliance Jio", "Pininfarina", "Mahindra", "QuickHeal", "Vidanta", "Semilynx", "Clinical Trac", "RPM One")


# ======================================================================= HOME
def home():
    reset()
    copy = f'''<span class="label rv">AI services for growing businesses</span>
<h1 class="h1 rv" style="font-size:clamp(40px,4.7vw,64px)">AI agents work.<br>Your team decides.</h1>
<p class="lead rv">Bring us an idea, or a task that takes too long. We turn it into a working system, with AI agents doing the heavy lifting.</p>
<div class="row rv"><a class="btn" href="{BOOK}" data-ev="cta_book">Book a strategy session {ARROW}</a><a class="tlink" href="#our-work" data-ev="cta_work">See what we've built {ARROW}</a></div>'''
    four = [("agentic-development", "Agentic development", "Your idea, built into working software by AI agents and checked by our engineers."),
            ("agent-bootcamp", "Agentic setup", "An AI agent team of your own, with the rules and tests to run it safely."),
            ("ai-automation", "Automation workflows", "Enquiries, follow-ups and reports that move between your tools on their own."),
            ("voice-agents", "Voice agents", "Calls answered when your front desk can't, and passed to a person when they should be.")]
    services = tsec("What we do", head("Four ways we put AI to work.") + '<div class="g2">' +
                    "".join(f'<div class="svcw lp rv"><a class="card svc pics" href="/services/{sl}"><div class="pic">{loop(pic)}</div><div class="tx"><h3 class="h3">{n}</h3><p>{d}</p><span class="tlink">Learn more {ARROW}</span></div></a>{demo_link("tlink try") if sl == "voice-agents" else ""}{loop_btn()}</div>' for (sl, n, d), pic in zip(four, ("s_build", "s_setup", "s_auto", "s_voice"))) +
                    f'</div><div class="rv"><a class="tlink" href="/services">All our services {ARROW}</a></div>', rail="What we do", sid="what-we-do")
    dev = SV["agentic-development"]
    one = tsec("One build, step by step", head(dev["see"], "Scroll, and the work moves along.") + film("build", dev["steps"], CARDS["build"], dev["label"], pin=True, size=(1280, 800)), rail="One build", sid="one-build", dark=True)
    team = tsec("The crew", head("Meet the crew.", "Tap anyone to go closer.") + crew(), rail="The crew", sid="crew", alt=True)
    counters = '<div class="counters three">' + "".join(f'<div class="counter rv"><b data-count="{n}" data-suffix="{x}">{n}{x}</b><span>{d}</span></div>' for n, x, d in ((130, "+", "systems shipped since 2021"), (35, "+", "people on the team"), (5, "", "offices in the USA, Canada and India"))) + "</div>"
    # Only projects whose card can be backed up today.
    byslug = {c[0]: c for c in CASES}
    mq = '<div class="marquee rv" aria-label="Selected clients"><div class="mq">' + "".join(f"<span>{l}</span>" for l in LOGOS * 2) + "</div></div>"
    proof = tsec("Our work", head("From idea to working system.") + '<div class="grid-cases">' + "".join(case_card(byslug[k]) for k in ("people-os", "bid-process-automation", "semilynx")) + "</div>" +
                 f'<div class="rv"><a class="tlink" href="/work">All case studies {ARROW}</a></div>' + counters + mq, rail="Our work", dark=True, sid="our-work")
    steps = [("Audit", "Find the first thing to fix.", "You approve the plan"), ("Build", "Run one real piece of work through AI.", "You approve the result"), ("Evolve", "Add the next one.", "You sign off each step")]
    how = tsec("How we work", head("Three steps, and you approve each one.") + '<div class="duo rv"><img src="/images/home/team-photo.webp" alt="OnPoint team members working together at a laptop" width="1200" height="800" loading="lazy"><div class="how">' + "".join(f'<div><b>{t}</b><p>{d}</p><span class="gate">{g}</span></div>' for t, d, g in steps) + "</div></div>", rail="How we work")
    before = [("Staff type each enquiry into three systems", 0), ("Reminders chased by phone", 0), ("Reports built on Friday night", 0)]
    after = [("Enquiries land in every system", 0), ("Reminders go out on their own", 0), ("Reports are ready for your team to approve", 1)]
    ba = lambda rows, on: "".join(f'<div class="ba{" on" if on else ""}"><i class="{"p" if p else ""}"></i>{t}</div>' for t, p in rows)
    day = tsec("A day with AI", head("The same morning, two ways.") +
               f'<div class="g2 rv" style="gap:48px"><div><img class="daypic" src="/images/home/before.webp" alt="" width="1200" height="675" loading="lazy"><span class="small muted">Before</span><div style="margin-top:12px">{ba(before, False)}</div></div><div><img class="daypic" src="/images/home/after.webp" alt="" width="1200" height="675" loading="lazy"><span class="small" style="color:#9FDDEB">After</span><div style="margin-top:12px">{ba(after, True)}</div></div></div>', rail="A day with AI", dark=True, sid="a-day")
    faq = tsec("Questions", head("Good questions, straight answers.") + faqs(HOME_FAQ), rail="Questions", alt=True)
    body = hero(copy, build_visual()) + services + one + team + proof + how + day + faq + finale(who='<div class="who rv"><img src="/images/home/vikas.webp" alt="Vikas Sawant" width="160" height="160" loading="lazy"><span><b>Vikas Sawant</b>Founder, OnPoint Nexus</span></div>')
    write("index.html", page("/", "OnPoint Nexus | AI agents, agentic development and automation", "We turn ideas into working systems with AI agents: agentic development, agent teams set up for you, automation workflows and voice agents. Agents do the work, your team decides.", body))


def how_block():
    st = [("Audit", "We sit with your team, map where time goes, and agree the first thing to fix.", "You approve the plan"),
          ("Build", "We connect your tools and run one real piece of work through AI, start to finish.", "You approve the result"),
          ("Evolve", "We add the next automation, assistant or feature, and tune what's running.", "You sign off each step")]
    return '<div class="how rv">' + "".join(f'<div><span class="small muted">Step {i+1}</span><b>{t}</b><p>{d}</p><span class="gate">{g}</span></div>' for i, (t, d, g) in enumerate(st)) + "</div>"


def stats():
    return '<div class="g4 rv">' + "".join(f'<div class="stat"><b>{n}</b><span>{d}</span></div>' for n, d in (
        ("130+", "systems shipped since 2021"), ("35+", "engineers, designers and AI specialists"), ("531", "changes shipped by our own AI agent team in its first ten days"), ("5", "offices across the USA, Canada and India"))) + "</div>"


def faqs(qs):
    return '<div class="rv">' + "".join(f'<details class="q"><summary>{q}</summary><p>{a}</p></details>' for q, a in qs) + '<div class="rule"></div></div>'


HOW_FAQ = [("Do I need technical staff to use this?", "No. We set everything up inside the tools you already use, and train your team in plain language."),
            ("Do you work in my industry?", "Yes, whatever it is. We learn how your work is done, then train AI agents on it. Our case studies are examples, not limits."),
            ("Will AI replace my people?", "No. AI takes the repetitive work so your people can focus on customers and decisions. A person approves anything important."),
            ("Is my data safe?", "Before we build, we agree with you in writing what data the AI may use, where it runs, what is logged and which rules apply, such as HIPAA, GDPR or India's DPDP Act."),
            ("What does it cost?", "It depends on what we build. After a strategy session we send a written proposal with a fixed scope, so you know the cost before anything starts."),
            ("How do we start?", "Book a 30-minute strategy session. We'll find the one task where AI would help you most, and show you how.")]
HOME_FAQ = [("Do you work in my industry?", "Yes, whatever it is. We learn how your work is done, then train AI agents on it. Our case studies are examples, not limits."),
            ("Will AI replace my people?", "No. AI takes the repetitive work, and a person approves anything important."),
            ("Is my data safe?", "Before we build, we agree with you in writing what data the AI may use, where it runs, what is logged and which rules apply, such as HIPAA, GDPR or India's DPDP Act."),
            ("What does it cost?", "After a strategy session we send a written proposal with a fixed scope, so you know the cost before anything starts.")]


# ======================================================================= SHARED PIECES FOR INNER PAGES
SV = {s["slug"]: s for s in SERVICES}


def pic_hero(img, chips_=(), gate=None, alt="", dim=(1200, 900)):
    c = "".join(f'<div class="hp-chip c{i}" data-s="{i}"><span class="mk ai"></span><b>{t}</b></div>' for i, t in enumerate(chips_))
    g = f'<div class="call-ok" data-s="{len(chips_)}"><span class="mk p"></span><div><b>{gate[0]}</b><small>Example</small></div><span class="state"><em class="wait">Needs a person</em><em class="done">{gate[1]}</em></span></div>' if gate else ""
    return f'<div class="hv call hp p43"><img src="{img}" alt="{alt}" width="{dim[0]}" height="{dim[1]}" fetchpriority="high"><span class="core"></span>{c}{g}</div>'


def hcopy(label, h1, intro, second="", size="clamp(38px,4.6vw,62px)", first=None):
    btn = first or f'<a class="btn" href="{BOOK}" data-ev="cta_book">Book a strategy session {ARROW}</a>'
    return f'<span class="label rv">{label}</span><h1 class="h1 rv" style="font-size:{size}">{h1}</h1><p class="lead rv">{intro}</p><div class="row rv">{btn}{second}</div>'


def tiles(rows, cls="", tag="b"):
    return f'<div class="tl3 {cls}">' + "".join(f'<div class="rv"><b>{t}</b><span>{d}</span></div>' for t, d in rows) + "</div>"


def pcard(href, img, title, text, link="Learn more"):
    return f'<a class="card rv svc pics" href="{href}"><div class="pic"><img src="{img}" alt="" width="1200" height="675" loading="lazy"></div><div class="tx"><h3 class="h3" style="font-size:24px">{title}</h3><p>{text}</p><span class="tlink">{link} {ARROW}</span></div></a>'


def svc_card(slug):
    s = SV[slug]
    return pcard(f"/services/{slug}", f"{PIC}p_{s['img']}.webp", s["name"], s["promise"])


# The live voice agent demo runs on its own address.
DEMO = "https://ai.onpointnexus.com/"


def demo_link(cls):
    return f'<a class="{cls}" href="{DEMO}" target="_blank" rel="noopener" data-ev="cta_voice_demo">Try the live demo {ARROW}</a>'


SEE = f'<a class="tlink" href="#see">See how it works {ARROW}</a>'


# ======================================================================= SERVICES
def service_page(s):
    reset()
    copy = hcopy(f'<a href="/services" style="text-decoration:none">Services</a> · {s["group"]}', s["h1"], s["intro"], demo_link("tlink") if s["slug"] == "voice-agents" else SEE)
    tools = '<div class="chips rv">' + "".join(f'<span class="chip dot">{t}</span>' for t in s["uses"]) + "</div>"
    works = '<div class="rv"><p class="small muted" style="margin-bottom:14px">Works with</p><div class="chips">' + "".join(f'<span class="chip out">{t}</span>' for t in s["tools"]) + "</div></div>"
    others = [x["slug"] for x in SERVICES if x["group"] == s["group"] and x["slug"] != s["slug"]][:3]
    proof = ""
    if s.get("proof"):
        proof = tsec("We do it too", head("We build our own software this way.") + f'<div class="g2" style="gap:48px;align-items:center"><div class="rv" style="display:flex;flex-direction:column;gap:20px;align-items:flex-start"><p class="lead">Our HR and payroll product, People OS, is built by a team of 13 AI agents, led by our engineers.</p><a class="tlink" href="/work/people-os">Read the case study {ARROW}</a></div><img class="shot rv" src="/images/home/people-os.webp" alt="Screens from People OS, with test data" width="1216" height="760" loading="lazy"></div>', rail="We do it too", alt=True)
    see = tsec("See it work", head(s["see"]) + (film(s["film"], s["steps"], CARDS[s["film"]], s["label"]) if s.get("film") else play(s["steps"], s["stage"], s["label"])), rail="See it work", sid="see", dark=True)
    if s["slug"] == "voice-agents":
        see += tsec("Try it yourself", head("Now talk to one yourself.") + f'<div class="g2" style="gap:48px;align-items:start"><div class="rv" style="display:flex;flex-direction:column;gap:24px;align-items:flex-start"><p class="lead">Our live demo takes about two minutes. You talk, and the system does the rest while you watch.</p>{demo_link("btn")}<p class="small muted">It asks for your name and phone number, and sends you a code before it starts.</p></div><div class="rv">' + ticks(["You have a conversation with a voice agent", "Your enquiry is checked and saved in a CRM", "A WhatsApp message arrives on your phone"]) + "</div></div>", rail="Try it", sid="try", alt=True)
    body = (hero(copy, pic_hero(f"{PIC}p_{s['img']}.webp", s["chips"], s["gate"]), sub=True) +
            see +
            tsec("What you get", head("What changes for your team.") + tiles(s["gets"]), rail="What you get") +
            (tsec("The crew", head("Meet the crew.", "Tap anyone to go closer.") + crew(), rail="The crew", alt=True) + proof.replace('class="t alt"', 'class="t"') if s["slug"] == "agentic-development" else proof) +
            tsec("Where it helps", head("Good places to start.", "These are examples. Whatever your industry, we learn how your work is done and build for it.") + tools + works, rail="Where it helps", alt=True) +
            tsec("Questions", head("Questions we hear often.") + faqs(s["faq"]), rail="Questions", alt=False) +
            tsec("Related", head("Works well with.") + '<div class="pz">' + "".join(svc_card(o) for o in others) + "</div>", rail="Related", alt=True) +
            finale())
    write(f"services/{s['slug']}/index.html", page(f"/services/{s['slug']}", f"{s['name']} | OnPoint Nexus", s["intro"], body, cur="/services"))


def services_hub():
    reset()
    copy = hcopy("Services", "Put AI to work, one service at a time.", "Pick the one that would help you most today. Add the rest when you're ready.", f'<a class="tlink" href="/ai-readiness">Not sure where to start? {ARROW}</a>')
    grp = lambda g: '<div class="pz">' + "".join(svc_card(m[0]) for m in SVC_MENU if m[3] == g) + "</div>"
    steps = [("sys", "Work comes in", "A call, a message or an idea."), ("ai", "Agents pick it up", "Each one has a single job."), ("ai", "They use your tools", "The ones you have today."), ("p", "Your team approves", "Money, records, customers, releases."), ("ai", "The work is done", "And logged, so you can look back.")]
    stage = hub("AI agents", [(0, "Call", 16, 18, "sys"), (0, "Message", 50, 9, "sys"), (0, "Idea", 84, 18, "sys"), (2, "CRM", 13, 55, "sys"), (2, "Calendar", 86, 55, "sys"), (3, "Your team", 28, 88, "p"), (4, "Done", 74, 88, "ai")])
    body = (hero(copy, pic_hero(PIC + "hero.webp", ("Build your software", "Run your business"), ("What matters", "Decided by your team"), alt="Point with two AI agents and a person holding a check mark", dim=(1240, 1040))) +
            tsec("Build your software with AI", head("For founders and product teams.") + grp(BUILD).replace('"pz"', '"pz two"'), rail="Build your software") +
            tsec("The idea", head("One pattern behind every service.", "It works in any industry, because we learn yours first.") + play(steps, stage, "Diagram: a call, a message or an idea reaches AI agents, which use your CRM and calendar, wait for your team's approval and finish the work.", ex="How it fits together"), rail="The idea", sid="see", dark=True) +
            tsec("Run your business on AI", head("For owners and operations teams.") + grp(RUN) + f'<div class="rv"><a class="tlink" href="/scaleos">See how they connect in ScaleOS {ARROW}</a></div>', rail="Run your business") +
            finale())
    write("services/index.html", page("/services", "Services | AI automation, AI integration & agentic development | OnPoint Nexus", "Agentic development, agent team setup, automation workflows, AI assistants, integration, dashboards, voice agents, custom software and dedicated engineers.", body, cur="/services"))


# ======================================================================= SCALEOS
def scaleos():
    reset()
    copy = hcopy("ScaleOS™", "One system that connects your whole business.", "ScaleOS joins your tools, runs routine work, shows live numbers and helps every team. Start with one part.", SEE)
    steps = [("ai", "Connect: ScaleSync™", "Your tools share one set of facts."), ("ai", "Automate: ScaleFlow™", "Routine work moves on its own."), ("ai", "See: ScaleVision™", "Live numbers and daily summaries."), ("ai", "Assist: ScaleAI™", "Helpers for sales, support, operations and HR."), ("p", "Evolve: ScaleMax™", "We tune it with you as you grow.")]
    stage = hub("ScaleOS", [(0, "Your tools", 20, 17, "sys"), (1, "Workflows", 80, 17, "ai"), (2, "Live numbers", 17, 54, "ai"), (3, "Assistants", 84, 54, "ai"), (4, "Your team decides", 50, 90, "p")])
    roles = [("ai", "Planner", "Turns your request into a spec"), ("ai", "Analyst", "Checks the rules"), ("ai", "Builders", "Write the code and screens"), ("ai", "Testers", "Check every change"), ("ai", "Reviewer", "Looks before a person does"), ("p", "Your engineer", "Approves the release")]
    guard = [("Your accounts", "We build in your cloud, with your keys."), ("People approve", "Releases, money and records wait for a person."), ("A clear trail", "Each agent has its own name in the log."), ("Test data only", "Agents don't work with your customers' records.")]
    lnk = "".join(f'<a class="chip out" style="text-decoration:none" href="/services/{sl}">{n}</a>' for sl, n, d, g in SVC_MENU if g == RUN)
    body = (hero(copy, pic_hero(IMG + "scale.webp", ("Start with one part", "Add the next"), ("Each new step", "Agreed with you")), sub=True) +
            tsec("How it works", head("Five parts, one system.", "Each part makes the next one easier.") + play(steps, stage, "Diagram: ScaleOS in the middle, connected to your tools, workflows, live numbers, assistants and your team, who decide.", ex="How it fits together"), rail="Five parts", sid="see", dark=True) +
            tsec("Services", head("Pick a part to start with.") + f'<div class="chips rv">{lnk}</div>', rail="Services") +
            tsec("ScaleOS Agentic", head("For software teams: an AI agent team, installed.", "Agents plan, build and test. Your engineers approve every release.") + '<div class="stgl rv">' + wire(roles).replace(" data-at=", " data-x=") + "</div>" +
                 f'<div class="row rv"><a class="btn ghost" href="/services/agentic-development">Agentic Development {ARROW}</a><a class="tlink" href="/services/agent-bootcamp">Set it up for your own team {ARROW}</a></div>', rail="ScaleOS Agentic", sid="agentic", alt=True) +
            tsec("Guardrails", head("Your data stays yours.") + tiles(guard, "four"), rail="Guardrails") +
            finale())
    write("scaleos/index.html", page("/scaleos", "ScaleOS | The AI operating system for your business | OnPoint Nexus", "ScaleOS connects your tools, automates routine work, gives leaders live numbers and adds AI assistants, with guardrails and people in charge.", body, cur="/scaleos"))


# ======================================================================= HOW WE WORK
def how_we_work():
    reset()
    copy = hcopy("How we work", "Simple steps. You're in control.", "We find the first thing to fix, make it work, then add the next. You approve each step.", SEE)
    steps = [("sys", "Audit: we watch how work happens", "And talk with the people who do it."), ("p", "You approve the plan", "In writing, with scope and cost."), ("ai", "Build: we make one thing work", "With your tools and your team."), ("p", "You approve the result", "After it has done real work."), ("ai", "Evolve: we add the next one", "And tune what's running."), ("p", "You sign off each step", "Stop or go on, as you like.")]
    stage = screen("Your project", k(0, "sys", "Where the hours go", "Typing enquiries, reminders, Friday report"), k(1, "p", "Plan and proposal", "", "Approved"), k(2, "ai", "First automation", "Enquiries land in your CRM", "Running", "ok"), k(3, "p", "Two weeks of real work", "", "Approved"), k(4, "ai", "Next: reminders", "Building on the first", "Started", "ok"), k(5, "p", "Next step", "", "Your call"))
    where = [("Your cloud", "AWS, Google Cloud or Azure, in your own account."), ("Your servers", "On your own hardware."), ("Fully private", "AI models that never leave your network, where needed.")]
    models = [("A project", "Fixed scope, fixed proposal. Good for a first automation or a new app."), ("Ongoing improvement", "A monthly plan to add and tune."), ("A dedicated team", "Engineers and agents, for as long as you need them.")]
    body = (hero(copy, pic_hero(IMG + "steps3.webp", ("One step at a time", "Working at each stop"), ("Next step", "Approved by you")), sub=True) +
            tsec("The steps", head("Audit. Build. Evolve.") + play(steps, stage, "Example project: we list where the hours go, you approve the plan, the first automation runs, you approve the result, the next one starts and you decide on each step."), rail="The steps", sid="see", dark=True) +
            tsec("Ways to work together", head("Start small or go big.", "You get a written proposal first, so you know the scope and cost before anything starts.") + tiles(models), rail="Working together") +
            tsec("Where it runs", head("Your data stays where you want it.") + tiles(where) + f'<div class="rv"><a class="tlink" href="/security">Data and security {ARROW}</a></div>', rail="Where it runs", alt=True) +
            tsec("Questions", head("Questions we hear often.") + faqs(HOW_FAQ), rail="Questions") +
            finale())
    write("how-we-work/index.html", page("/how-we-work", "How we work | Audit, Build, Evolve | OnPoint Nexus", "Audit, Build, Evolve: how OnPoint Nexus puts AI to work in your business, with guardrails and people in charge at every step.", body, cur="/how-we-work"))


# ======================================================================= DATA & SECURITY
def security():
    reset()
    copy = hcopy("Data &amp; security", "Your data, on your terms.", "Before we build, we agree in writing what the AI may see, what it may do and who approves it.", SEE)
    steps = [("sys", "A message comes in", "With a name, a number and a request."), ("ai", "The AI sees only what it needs", "The rest stays hidden."), ("ai", "It works in your account", "Or in a setup that you choose."), ("p", "A person approves", "Before a record changes."), ("ai", "The step is logged", "What happened, and when."), ("sys", "It's deleted on time", "On the date we agreed.")]
    stage = sc(k(0, "sys", "“Please move my delivery to Monday.”", "Name, phone, order number"), '<div class="cl" data-at="1"><div class="k"><div><b>Order</b><small>Shown</small></div></div><div class="k"><div><b>Name</b><small>●●●●●</small></div></div><div class="k"><div><b>Phone</b><small>●●●●●</small></div></div></div>', k(2, "ai", "Your own account", "Your keys, your rules"), k(3, "p", "Change the delivery date", "", "Approved"), k(4, "ai", "Log entry", "Date changed, approved by a person", "Saved", "ok"), k(5, "sys", "Message deleted", "After 30 days, as agreed", "Done"))
    first = [("What data is used", "And what the AI must never see."), ("Where it runs", "Your own accounts wherever possible."), ("Who approves", "The steps that always wait for a person."), ("What is logged", "And who can review it."), ("What is kept", "How long, and when it's deleted."), ("Which rules apply", "Such as HIPAA, GDPR or India's DPDP Act.")]
    care = [("No clinical advice", "Clinical questions go to your staff."), ("Callers are told", "A voice agent says that it's AI, and callers can ask for a person."), ("Agreements first", "Settled before any patient information is used.")]
    qs = [("Will our data train AI models?", "We choose AI services and settings with you, and use the options that keep your data out of model training where the provider offers them."),
          ("Can we see what the AI did?", "Yes. We set up logs with every automation, so you can review what happened and when."),
          ("Who on your team can see our data?", "Only the people working on your project, with the access you agree to. You can remove it at any time.")]
    body = (hero(copy, pic_hero(IMG + "lock.webp", ("Only what it needs", "Every step logged"), ("Change to a record", "Approved by your team")), sub=True) +
            tsec("How it works", head("Follow one message through the system.") + play(steps, stage, "Example: a delivery request comes in, the AI sees the order but not the name or phone, works in your own account, a person approves the change, the step is logged and the message is deleted after 30 days."), rail="How it works", sid="see", dark=True) +
            tsec("Before we build", head("Six things we agree first.") + tiles(first), rail="Before we build") +
            tsec("Healthcare", head("Extra care for patient information.") + tiles(care) + f'<div class="rv"><a class="tlink" href="/services/voice-agents">Healthcare Voice Agents {ARROW}</a></div>', rail="Healthcare", alt=True) +
            tsec("Questions", head("Questions we hear often.") + faqs(qs), rail="Questions") +
            finale())
    write("security/index.html", page("/security", "Data & security | OnPoint Nexus", "What OnPoint Nexus agrees with you before building with AI: what data is used, where it runs, who approves, and what is logged and kept.", body))


# ======================================================================= WORK
def work():
    reset()
    copy = hcopy("Work", "130+ systems shipped since 2021.", "Our projects are examples, not limits. We can build for any industry, once we've learned how yours works.", f'<a class="tlink" href="#cases">See the projects {ARROW}</a>')
    filt = '<div class="filters rv" role="group" aria-label="Filter projects"><button data-f="all" aria-pressed="true">All</button><button data-f="ai" aria-pressed="false">AI &amp; automation</button><button data-f="software" aria-pressed="false">Software &amp; apps</button></div>'
    mq = '<div class="marquee rv" aria-label="Selected clients"><div class="mq">' + "".join(f"<span>{l}</span>" for l in LOGOS * 2) + "</div></div>"
    counters = '<div class="counters three">' + "".join(f'<div class="counter rv"><b data-count="{n}" data-suffix="{x}">{n}{x}</b><span>{d}</span></div>' for n, x, d in ((130, "+", "systems shipped since 2021"), (35, "+", "people on the team"), (5, "", "offices in the USA, Canada and India"))) + "</div>"
    body = (hero(copy, pic_hero(IMG + "shelf.webp", ("AI and automation", "Software and apps")), sub=True) +
            tsec("Case studies", head("What we've built so far.", "Don't see your industry? Tell us how your work is done, and we'll train AI agents on it.") + filt + '<div class="grid-cases cases light" style="display:grid;grid-auto-flow:row;overflow:visible">' + "".join(case_card(c) for c in CASES) + "</div>", rail="Case studies", sid="cases") +
            tsec("In numbers", head("Built by one team.") + counters + mq, rail="In numbers", dark=True) +
            finale(h="Your project could be next.", sub="Tell us what you want to build or automate. We'll show you how we'd approach it."))
    write("work/index.html", page("/work", "Work | Case studies | OnPoint Nexus", "Case studies from OnPoint Nexus: AI, automation, web and mobile platforms for healthcare, real estate, manufacturing, automotive and more.", body, cur="/work"))


def next_cases(slug):
    o = [c[0] for c in CASES]
    i = o.index(slug)
    by = {c[0]: c for c in CASES}
    return tsec("More work", head("Keep looking.") + '<div class="grid-cases cases light" style="display:grid;grid-auto-flow:row;overflow:visible">' + "".join(case_card(by[o[(i + j) % len(o)]]) for j in (1, 2, 3)) + f'</div><div class="rv"><a class="tlink" href="/work">All case studies {ARROW}</a></div>', rail="More work", alt=True)


def client_case(s):
    reset()
    copy = hcopy(f'<a href="/work" style="text-decoration:none">Work</a> · {s["label"]}', s["h1"], s["intro"], SEE, size="clamp(36px,4.2vw,58px)")
    extra = ""
    if s.get("hard"):
        extra += f'<div class="hard rv"><b>{s.get("hardt", "The hard part")}</b><p>{s["hard"]}</p></div>'
    if s.get("cmp"):
        extra += (f'<div class="rv"><div class="cmp"><img src="{s["cmp"][1]}" alt="The new property search: a map with listings beside it" width="1200" height="750" loading="lazy"><div class="old"><img src="{s["cmp"][0]}" alt="The old property search: a form above a list" width="1200" height="750" loading="lazy"></div><span class="l">Before</span><span class="rr">After</span></div>'
                  '<input class="cmpr" type="range" min="0" max="100" value="50" aria-label="Compare the old and new search"></div>')
    meta = f'<div class="meta rv"><span><b>{s["name"]}</b></span><span>Built with {s["made"]}</span></div>' + (f'<p class="small muted rv" style="margin-top:-24px">{s["said"]}</p>' if s.get("said") else "")
    if s.get("more"):
        meta += f'<div class="rv"><a class="tlink" href="{s["more"][1]}">{s["more"][0]} {ARROW}</a></div>'
    body = (hero(copy, pic_hero(s["img"], alt=s["alt"], dim=s.get("dim", (1200, 900))), sub=True) +
            tsec("How it works", head(s["see"]) + play(s["steps"], s["stage"], s["seelabel"]), rail="How it works", sid="see", dark=True) +
            tsec("What we built", head("What we built.") + tiles(s["built"]) + extra + meta, rail="What we built") +
            next_cases(s["slug"]) + finale(h="Have a problem like this?", sub="Ask Point, our AI assistant, or book a call with our founder."))
    write(f"work/{s['slug']}.html", page(f"/work/{s['slug']}", s["title"], s["desc"], body, cur="/work"))


# ======================================================================= PEOPLE OS
def people_os():
    reset()
    copy = hcopy('<a href="/work" style="text-decoration:none">Work</a> · Our own product · HR and payroll', "How AI agents built our HR and payroll product.", "People OS is an HR and payroll product for companies in India. A team of AI agents took it from a written requirement to a working system, led by our engineers.", SEE, size="clamp(36px,4.2vw,58px)")
    steps = [("sys", "We wrote down what HR needs", "Twelve areas, from leave to exit."), ("p", "People answered the hard questions", "216 of them, so no agent has to guess."), ("ai", "Agents split up the work", "Each piece has a clear test."), ("ai", "Builders and testers worked together", "Payroll is checked against 50+ worked examples."), ("p", "People approve what matters", "Every release, tax rule and pay rate."), ("ai", "It joins the product", "531 changes in the first ten days.")]
    stage = sc(k(0, "sys", "The requirement", "Leave, attendance, payroll, exits and more"), k(1, "p", "216 questions, answered", "Written down for every agent", "By people"), '<div class="cx" data-at="2"><span>Leave rules</span><span>Payslip</span><span>Clock-in</span><span>Letters</span><span>Tax form</span></div>',
               '<div class="cl" data-at="3">' + "".join(f'<div class="k">{MK("ai")}<div><b>{n}</b><small>agents</small></div>{bar(100)}</div>' for n in ("Builder", "Testing", "Review")) + "</div>", k(4, "p", "Release payroll", "An engineer checks and signs", "Approved"), k(5, "ai", "Part of People OS", "", "Merged", "ok"))
    facts = '<div class="counters three">' + "".join(f'<div class="counter rv"><b data-count="{n}">{n}</b><span>{d}</span></div>' for n, d in ((13, "AI agents, in five roles"), (216, "questions answered before the build"), (531, "changes merged in the first ten days"))) + "</div>"
    feats = [("Hiring and onboarding", "From job post to first day."), ("Leave and attendance", "Policies, balances and clock-in with a location check."), ("Payroll and tax", "Payslips, PF, ESI, professional tax and TDS."), ("Documents and letters", "Templates and signatures."), ("Exits", "Clearance and final settlement."), ("Reports and audit", "Who changed what, and when.")]
    why = [("Clear rules", "One agent plans, one writes the specs, the others build or test. Builders don't approve their own work."), ("Tests first", "Every change is tested before it joins the product."), ("People in charge", "Releases, access and payroll rates wait for a person.")]
    body = (hero(copy, pic_hero("/images/home/people-os.webp", alt="Screens from People OS, with test data", dim=(1216, 760)), sub=True) +
            tsec("How we built it", head("From requirement to release.") + film("pos", steps, CARDS["pos"], "How it was built: a requirement, 216 questions answered by people, work split into small pieces, builder and testing agents, an engineer's approval, and the change joins the product.", ex="How the team works") + facts, rail="How we built it", sid="see", dark=True) +
            tsec("What it does", head("Everything HR does, in one place.") + tiles(feats), rail="What it does") +
            tsec("Why it works", head("What made it work.") + tiles(why), rail="Why it works", alt=True) +
            tsec("Today", head("Where it is today.", "OnPoint Nexus is a client itself, and two more organisations are onboarded. We keep adding to it.") + f'<div class="row rv"><a class="btn ghost" href="/services/agentic-development">Agentic Development {ARROW}</a><a class="tlink" href="/work">All case studies {ARROW}</a></div>', rail="Today") +
            finale(h="Have a product in mind?", sub="Bring us the idea. We'll show you how an agent team would build it."))
    write("work/people-os/index.html", page("/work/people-os", "People OS case study | HR and payroll built with AI agents | OnPoint Nexus", "How OnPoint Nexus took People OS, an HR and payroll product for India, from requirement to working system with a team of 13 AI agents led by engineers.", body, cur="/work"))


# The bid page: keep it general. Any business, any kind of bid.
def bid():
    reset()
    copy = hcopy('<a href="/work" style="text-decoration:none">Work</a> · Workflow automation · Working prototype', "From a tender to a bid that's ready to approve.", "A good bid takes your experts away from their real work for days. AI agents do the reading, research and paperwork. Your experts make the calls.", SEE, size="clamp(36px,4.2vw,58px)")
    steps = [("ai", "Understand the tender", "Every file read, every requirement listed."), ("p", "You decide: do we bid?", "Before anyone spends a day on it."), ("ai", "Shape the offer", "From your rules and past work."), ("p", "Your expert decides: is it right?", "The agents wait here."), ("ai", "Price it and test it", "Each agent checks the one before."), ("ai", "Build the bid pack", "In the customer's format."), ("p", "You decide: price and sign-off", "Nothing is sent without this."), ("ai", "Learn from the result", "A better start for the next bid.")]
    lane = lambda i, n, ags: f'<div class="ln2" data-at="{i}"><span>{n}</span><div class="cx">' + "".join(f"<span>{MK('ai')}{a}</span>" for a in ags) + "</div></div>"
    gate = lambda i, t: f'<div class="k p" data-at="{i}" style="padding:9px 16px">{MK("p")}<b>{t}</b><span class="r">You decide</span></div>'
    stage = '<div class="sc lanes">' + lane(0, "Understand", ["Intake", "Reading", "Research"]) + gate(1, "Do we bid?") + lane(2, "Shape", ["Facts", "Solution"]) + gate(3, "Is this the right offer?") + lane(4, "Price", ["Quantities", "Pricing", "Risk"]) + lane(5, "Build", ["Documents"]) + gate(6, "Price and sign-off") + lane(7, "Learn", ["Memory"]) + "</div>"
    rows = [("Furniture, 9 schools", "Won", 88, "Delivery was priced per school"), ("Furniture, 6 offices", "Lost", 74, "Cabinets were priced too high"), ("Lab benches, 3 colleges", "Didn't bid", 61, "The dates were too tight")]
    match = ('<div class="match rv"><div class="q"><span>Research agent</span><span>Example, made-up data</span></div><b>New tender: furniture for 14 schools</b>' +
             "".join(f'<div class="r"><div><b>{n}</b><span>{o}</span></div><small>{m}% alike. {w}.</small><div class="bar"><i style="width:{m}%"></i></div></div>' for n, o, m, w in rows) +
             "<p>Suggestion: price delivery per school again, and get a new quote for cabinets first.</p></div>")
    srcs = [("Your past bids", "What you offered, at what price, and whether you won."), ("Your rules and prices", "What you always do, and which rates are out of date."), ("Supplier quotes and public data", "For anything your own files don't cover.")]
    ba = lambda rs, on: "".join(f'<div class="ba on"><i class="{"p" if on else ""}"></i>{t}</div>' for t in rs)
    hours = ('<div class="g2 rv" style="gap:64px"><div><span class="small muted">AI agents take over</span><div style="margin-top:12px">' + ba(["Reading every page, again and again", "Searching old folders for a similar job", "Counting, copying and filling in forms", "Checking the pack against the requirements"], 0) +
             '</div></div><div><span class="small muted">Your experts keep</span><div style="margin-top:12px">' + ba(["Whether the job is worth it", "The solution, and what makes it better", "The price and the margin", "The customer relationship"], 1) + "</div></div></div>")
    docs = '<div class="chips rv">' + "".join(f'<span class="chip dot">{t}</span>' for t in ("Answer to every requirement", "The proposal", "Quantities and prices", "Questions for the customer", "Exceptions and terms", "List of assumptions")) + "</div>"
    hard = [("What if the tender changes?", "The requirements are checked again, so a late change doesn't slip through."), ("What if a fact is missing?", "The agent uses the closest record it has, says so, and adds it to the list of assumptions."), ("What if an agent gets it wrong?", "Your expert flags it, and the agent redoes that step. Repeated corrections become a suggested rule, which a person approves."),
            ("Can AI get the sums wrong?", "AI reads and drafts. Set rules and ordinary code do the calculating."), ("Where did this number come from?", "Every figure links to a page, a rule, a past bid or a person.")]
    body = (hero(copy, pic_hero(PIC + "p_bid.webp", ("Reads every page", "Finds similar past bids"), ("Do we bid?", "Decided by you")), sub=True) +
            tsec("How agents work together", head("Ten agents. Three decisions that stay with people.") + film("bid", steps, CARDS["bid"], "Scene: ten agents in five stages. Intake, reading and research; then you decide whether to bid; facts and solution; your expert checks the offer; quantities, pricing and risk; documents; you sign off the price; and a memory agent learns from the result.", ex="How the work moves"), rail="How it works", sid="see", dark=True) +
            tsec("Research", head("It learns from every bid you've made.") + '<div class="src"><dl class="rv">' + "".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in srcs) + f"</dl>{match}</div>", rail="Research") +
            tsec("Your experts' time", head("Where the hours go.", "We haven't measured the saving yet, so we won't quote a number.") + hours, rail="Expert time", alt=True) +
            tsec("The bid pack", head("Six documents, one set of facts.") + docs, rail="The bid pack") +
            tsec("The hard questions", head("What we planned for.") + faqs(hard), rail="Hard questions", alt=True) +
            tsec("Today", head("Where it is today.", "It's a working prototype with sample bids. A test on real work comes next, so we don't claim results yet.") + f'<div class="row rv"><a class="btn ghost" href="/services/ai-automation">AI Automation {ARROW}</a><a class="tlink" href="/work">All case studies {ARROW}</a></div>', rail="Today") +
            finale(h="Which work takes your experts' time?", sub="It doesn't have to be bids. Show us the process, and we'll show you how we'd break it down."))
    write("work/bid-process-automation/index.html", page("/work/bid-process-automation", "Bid process automation with AI agents | Case study | OnPoint Nexus", "How OnPoint Nexus designed bid process automation: ten AI agents read, research, price and prepare a bid, and three decisions stay with people.", body, cur="/work"))


# ======================================================================= PRODUCTS
def products():
    reset()
    copy = hcopy("Products", "Products we build and own.", "When we've built the same thing for several clients, we turn it into a product.", f'<a class="tlink" href="#products">See the products {ARROW}</a>')
    cards = ('<div class="pz two">' + pcard("/work/people-os", "/images/home/people-os.webp", "People OS", "HR and payroll for companies in India, from hiring to exit.", "Read the case study") + pcard("/products/dinepoint", IMG + "dine.webp", "DinePoint", "An AI menu for restaurants. Guests scan a code, ask questions and call the waiter.") +
             pcard("/products/pulsework-os", IMG + "clock.webp", "PulseWork OS", "Attendance, leave, projects and targets in one workspace, with a voice assistant.") +
             f'<div class="card rv" style="justify-content:center;background:var(--alt)"><span class="kick">Coming soon</span><h3 class="h3">AdPoint</h3><p>AI for advertising: better ads, and a clear view of what works.</p><a class="tlink" style="align-self:flex-start" href="mailto:hello@onpointnexus.com?subject=AdPoint">Ask to be told {ARROW}</a></div></div>')
    steps = [("sys", "Clients keep asking for it", "The same need, again and again."), ("ai", "We build it once, well", "With our own AI agents."), ("p", "Real users try it", "With a partner who uses it daily."), ("ai", "It gets better every week", "From what they tell us."), ("sys", "You can use it too", "As it is, or shaped for you.")]
    stage = wire([("sys", "Same request", "From several clients"), ("ai", "One product", "Built by our agents"), ("p", "Real users", "A daily partner"), ("ai", "Improved", "From their feedback"), ("sys", "Ready for you", "Use it as it is"), ("p", "Or shaped", "To fit your work")]).replace('data-at="5"', 'data-at="4"')
    body = (hero(copy, pic_hero(IMG + "stand.webp"), sub=True) + tsec("Our products", head("Three products, and one on the way.") + cards, rail="Products", sid="products") +
            tsec("How they start", head("Every product starts as a real problem.") + play(steps, stage, "Diagram: the same request from several clients becomes one product, tried by real users, improved from feedback, and ready to use as it is or shaped for you.", ex="How a product starts"), rail="How they start", dark=True) +
            finale(h="Have a product idea?", sub="If you know the problem well, we can build the product with you."))
    write("products/index.html", page("/products", "Products | People OS, DinePoint and PulseWork OS | OnPoint Nexus", "Products from OnPoint Nexus: People OS for HR and payroll, DinePoint for restaurants, PulseWork OS for teams, and AdPoint, coming soon.", body))


def product_page(slug, name, label, h1, intro, img, chips_, gate, link, see, steps, stage, lab, feats, extra, qs, fin, desc, title):
    reset()
    copy = hcopy(f'<a href="/products" style="text-decoration:none">Products</a> · {label}', h1, intro, SEE, first=f'<a class="btn" href="{link[1]}" target="_blank" rel="noopener">{link[0]} {ARROW}</a>')
    body = (hero(copy, pic_hero(img, chips_, gate), sub=True) + tsec("See it work", head(see) + play(steps, stage, lab), rail="See it work", sid="see", dark=True) +
            tsec("What's inside", head("What's inside.") + tiles(feats), rail="What's inside") + extra + tsec("Questions", head("Questions we hear often.") + faqs(qs), rail="Questions", alt=not extra) + finale(h=fin[0], sub=fin[1]))
    write(f"products/{slug}.html", page(f"/products/{slug}", title, desc, body))


def dinepoint():
    steps = [("sys", "A guest scans the code", "The menu opens. No app to install."), ("ai", "They ask the AI", "In English, Hindi or their own language."), ("ai", "It suggests a dish", "To suit their taste and diet."), ("sys", "They call the waiter", "One tap, and the kitchen screen rings."), ("p", "Your staff respond", "And the guest sees they're coming."), ("ai", "The guest follows you", "And gets a reward you chose.")]
    stage = screen("Table 7", k(0, "sys", "Today's menu", "Photos, spice level, veg and Jain filters"), '<div class="bb" style="background:#CFE8EF;color:var(--ink)" data-at="1">Something spicy but light?</div>', k(2, "ai", "Palak paneer, medium spicy", "390 kcal, vegetarian", "Add"), k(3, "sys", "Water, please", "Table 7", "Sent"), k(4, "p", "On my way", "From your waiter's phone", "10 sec"), k(5, "ai", "Follow us for a free dessert", "Code checked at the table", "Reward", "ok"))
    product_page("dinepoint", "DinePoint", "For restaurants", "A menu that answers back.", "Guests scan a code at the table, ask the AI what to eat and call the waiter with one tap. Nothing to install.", IMG + "dine.webp", ("Ask in any language", "One code per table"), ("Water for table 7", "Your waiter is coming"), ("Try DinePoint", "https://dinepoint.onpointnexus.com"),
                 "One table, from scan to dessert.", steps, stage, "Example: a guest at table 7 opens the menu, asks for something spicy but light, gets a suggestion, asks for water, a waiter replies and the guest unlocks a free dessert.",
                 [("AI food guide", "Answers by taste, diet or mood, by text or voice."), ("Kitchen screen", "Every request, with a colour that shows how long it has waited."), ("Waiter's phone", "Sound, vibration and “on my way”."), ("Rewards", "For a follow or a review, with limits you set."), ("Menu in minutes", "Change a dish or a price at any time."), ("Weekly report", "Visits, top dishes and reviews.")], "",
                 [("Do guests need an app?", "No. It opens in the phone's browser."), ("What equipment do we need?", "WiFi, a phone, and any tablet or TV for the kitchen."), ("Does it work in Indian languages?", "Yes. The menu and the AI work in English, Hindi and other Indian languages."), ("Does it work with our billing system?", "Not yet. Today it runs beside it. Billing and kitchen printer links are being developed.")],
                 ("Own a restaurant?", "Ask Point, or book a call and we'll show you DinePoint."), "DinePoint is an AI menu for restaurants in India: guests scan a code, ask the AI, call the waiter and earn rewards. No app needed.", "DinePoint | AI menu for restaurants | OnPoint Nexus")


def pulsework():
    steps = [("sys", "Your team checks in", "One tap, from any phone."), ("ai", "They log work by voice", "“Three hours on the report.”"), ("ai", "Projects and targets update", "On their own."), ("p", "Leave waits for a manager", "With the team calendar in view."), ("ai", "You ask, it answers", "“Who's away on Friday?”")]
    stage = screen("Your workspace", k(0, "sys", "12 of 18 checked in", "9:05 am"), f'<div class="k" data-at="1">{MK("ai")}<div><b>“Three hours on the report.”</b><small>Voice note</small></div>{wave()}</div>', f'<div class="k" data-at="2" style="flex-direction:column;align-items:stretch"><b>Quarterly report</b>{bar(68)}</div>', k(3, "p", "Leave on Friday", "One person, no clash", "Approved"), k(4, "ai", "Three people are away on Friday", "Answer from your workspace", "Asked", "ok"))
    plans = [("Pilot", "Free", "Every module, for up to 50 people. Available now."), ("Growth", "Coming soon", "For bigger teams, with links to other tools."), ("Enterprise", "On request", "Your own setup, sign-in and support.")]
    extra = tsec("Plans", head("Start with the free pilot.") + '<div class="price">' + "".join(f'<div class="card rv"><span class="kick">{a}</span><h3 class="h3">{b}</h3><p>{c}</p></div>' for a, b, c in plans) + "</div>", rail="Plans", alt=True)
    product_page("pulsework-os", "PulseWork OS", "For teams of 20 to 200", "Your team's day, in one place.", "Attendance, leave, projects and targets in one workspace. Log your work by simply saying it.", IMG + "clock.webp", ("Log work by voice", "Reports write themselves"), ("Leave on Friday", "Approved by a manager"), ("Start the free pilot", "https://pulse-stage.onpointnexus.com/"),
                 "A day in PulseWork OS.", steps, stage, "Example with made-up data: 12 of 18 people check in, one logs three hours by voice, a project bar moves, a manager approves leave and the assistant answers who is away on Friday.",
                 [("Attendance", "Check in and out, with shifts and location."), ("Leave", "Apply, approve and see balances."), ("Projects and tasks", "Work linked to people and hours."), ("Targets and reports", "Built from what people log."), ("People", "Teams, roles and who reports to whom."), ("Voice assistant", "Log, ask and sum up.")], extra,
                 [("Who is it for?", "Growing teams of 20 to 200 people who have outgrown spreadsheets."), ("What does it cost?", "The pilot is free for up to 50 people, with every module and no credit card."), ("How long does it take to set up?", "Sign up, add your logo and invite your first team. It takes about ten minutes.")],
                 ("Want to see it first?", "Ask Point, or book a call and we'll show you around."), "PulseWork OS brings attendance, leave, projects and targets into one workspace, with a voice assistant. Free pilot for up to 50 people.", "PulseWork OS | One workspace for your team | OnPoint Nexus")


# ======================================================================= CAREERS
def careers():
    reset()
    roles = [r for r in json.load(open(ROOT + "jobs.json"))["roles"] if r["status"] == "open"]
    mail = "mailto:hr@onpointsoft.com?subject=General%20application"
    copy = hcopy("Careers", "Ordinary need not apply.", "We look for people who question the brief, keep their promises and want to grow fast. If that's you, read on.", f'<a class="tlink" href="{mail}">Write to us anyway {ARROW}</a>', first=f'<a class="btn" href="#roles">See open roles {ARROW}</a>')
    pos = lambda r: f'{r["positions"]} positions' if r["positions"] > 1 else "1 position"
    lst = '<div class="roles rv" data-roles>' + "".join(f'<a href="/careers/{r["slug"]}"><b>{e(r["title"])}</b><small>{e(r["location"])} · {e(r["type"])} · {e(r["experience"])} · {pos(r)}</small><span class="tlink">View and apply {ARROW}</span></a>' for r in roles) + "</div>"
    traits = [("Creative", "You look for the answer nobody has tried."), ("Restless", "You change what's slow or outdated."), ("Reliable", "A deadline is a promise."), ("Ambitious", "You like work that stretches you."), ("Here to grow", "You care about skills more than perks."), ("Good with AI", "Or ready to learn it fast. We use it all day.")]
    steps = [("sys", "You pick a real problem", "From a client or from our own products."), ("ai", "AI agents do the groundwork", "Research, drafts, first versions."), ("p", "You make the calls", "What's right, what's good enough, what's next."), ("p", "The team looks at it with you", "One screen, a few brains."), ("sys", "It ships, and there's cake", "Every launch gets one.")]
    stage = sc(k(0, "sys", "Today's problem", "A clinic misses calls after 7 pm"), k(1, "ai", "Agents", "3 ideas, 1 first version", "Drafted", "ok"), k(2, "p", "You", "“Idea two. Shorter greeting.”", "Your call"), k(3, "p", "Your team", "“Try it with a real script.”", "15 min"), k(4, "sys", "Launched", "Cake at five", "Shipped", "ok"))
    body = (hero(copy, pic_hero("/images/careers/team-laptop-1200.webp", alt="Four people from the OnPoint team around a laptop", dim=(1200, 800)), sub=True) +
            tsec("Open roles", head("Open roles.", "Full time, at our Kolhapur office.") + lst, rail="Open roles", sid="roles") +
            tsec("A day here", head("What work feels like.") + play(steps, stage, "Example day: you take on a problem, AI agents draft ideas, you choose one, the team reviews it with you and it launches with cake."), rail="A day here", dark=True) +
            tsec("Who fits", head("Does this sound like you?", "Four out of six is enough.") + tiles(traits), rail="Who fits") +
            tsec("Our team", head("Chai, whiteboards and cake.") + '<img class="shot rv" src="/images/pages/cake.webp" alt="The OnPoint team in Kolhapur around a cake" width="1200" height="560" loading="lazy">' + f'<div class="rv"><a class="tlink" href="{mail}">No role that fits? Tell us what you\'ve built {ARROW}</a></div>', rail="Our team", alt=True) +
            finale())
    write("careers/index.html", page("/careers", "Careers | OnPoint Nexus", "Open roles at OnPoint Nexus in Kolhapur. We look for creative, reliable people who want to grow fast and work with AI every day.", body))
    # the role pages are served by api/careers-detail.js; hand it the same header and footer
    sh = page("/careers/ROLE", "@@TITLE@@", "", "@@BODY@@")
    sh = re.sub(r"<title>.*?</title>", "@@HEAD@@", sh, count=1, flags=re.S)
    sh = re.sub(r'<meta name="description"[^>]*>\n|<link rel="canonical"[^>]*>\n|<meta property="og:[^\n]*\n|<meta name="twitter[^\n]*\n', "", sh)
    write("api/_shell.js", "// Made by scripts/site/nx_pages.py. Header, footer and styles for the role pages.\nexport const SHELL = " + json.dumps(sh, ensure_ascii=False).replace("</", "<\\/") + ";\n")


# ======================================================================= LEGAL (words unchanged, new look)
def legal(slug, title):
    src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "legal", slug + ".html")
    reset()
    body = f'<section class="t" style="padding-bottom:40px"><div class="t-line" aria-hidden="true"><i></i></div><div class="t-node" aria-hidden="true"></div><div class="wrap"><div class="legal">{open(src).read()}</div></div></section>'
    write(slug + ".html", page("/" + slug, f"{title} | OnPoint Nexus", {"privacy-policy": "How OnPoint Nexus collects, uses and protects your information.", "terms": "The terms for using the OnPoint Nexus website."}[slug], body))


# ======================================================================= ABOUT
def about():
    reset()
    copy = hcopy("About", "We connect people, tools and AI.", "We help businesses in any industry put AI to work, so that their teams have more room to do their best work. We run our own company the same way.", f'<a class="tlink" href="/careers">Careers {ARROW}</a>', first=f'<a class="btn" href="{BOOK}" data-ev="cta_book">Talk to our founder {ARROW}</a>')
    vis = '<div class="rv" style="border-radius:28px;overflow:hidden;aspect-ratio:4/5;max-width:440px;margin-left:auto;background:var(--alt)"><img src="/images/founder/vikas-portrait.webp" alt="Vikas Sawant, Founder and CEO of OnPoint Nexus" style="width:100%;height:100%;object-fit:cover"></div>'
    steps = [("sys", "Vikas learns the craft", "18+ years, from mobile apps to architecture."), ("sys", "2021: the company starts", "As OnPoint Software Services."), ("sys", "The team grows", "35+ people in the USA, Canada and India."), ("sys", "Clients on three continents", "130+ systems shipped."), ("ai", "Today: people and AI agents", "13 agents help build our own product.")]
    stage = hub("OnPoint", [(0, "18+ years of software", 26, 13, "sys"), (1, "Founded in 2021", 77, 25, "sys"), (2, "35+ people", 17, 54, "sys"), (3, "130+ systems", 84, 60, "sys"), (4, "13 AI agents", 45, 90, "ai")])
    quote = '<blockquote class="rv" style="margin:0;font:500 clamp(26px,3vw,40px)/1.3 var(--h);letter-spacing:-.025em;color:var(--ink);max-width:940px">“Clients don\'t need more people managing projects. They need engineers who own the outcome, and now, AI that does the busywork.”<footer style="margin-top:20px;font:400 16px var(--b);color:var(--body)"><b style="font-weight:500;color:var(--ink)">Vikas Sawant</b> · Founder &amp; CEO</footer></blockquote>'
    values = [("Own the outcome", "We judge our work by what it does for you."), ("People stay in charge", "AI does the busywork. People decide."), ("Plain language", "If we can't say it simply, we haven't understood it."), ("Use it first", "We run our own company on what we sell.")]
    offices = [("Dallas", "Texas, USA"), ("Pointe-Claire", "Quebec, Canada"), ("Mumbai", "India"), ("Pune", "India"), ("Kolhapur", "India")]
    pic = lambda f, a: f'<img class="rv" src="/images/careers/{f}" alt="{a}" loading="lazy" style="border-radius:24px;aspect-ratio:4/3;object-fit:cover;width:100%">'
    mq = '<div class="marquee rv" style="border-color:var(--line)" aria-label="Selected clients"><div class="mq" style="color:var(--muted)">' + "".join(f"<span>{l}</span>" for l in LOGOS * 2) + "</div></div>"
    body = (hero(copy, vis, sub=True) +
            tsec("Our story", head("From one engineer to people and agents.") + play(steps, stage, "Our story: 18 years of software, founded in 2021, 35 or more people, 130 or more systems and 13 AI agents, all around OnPoint.", ex="Our story so far"), rail="Our story", sid="see", dark=True) +
            tsec("What we believe", quote + tiles(values, "four"), rail="Values") +
            tsec("Our team", head("35+ people, five offices.") + f'<div class="g2">{pic("../pages/cake.webp", "The OnPoint Nexus team around a cake")}{pic("team-laptop-1200.webp", "OnPoint Nexus engineers at work")}</div>'.replace("/images/careers/../", "/images/") +
                 '<div class="g5">' + "".join(f'<div class="rv" style="padding-top:16px;border-top:1px solid var(--line)"><b style="display:block;font-weight:500;color:var(--ink)">{c}</b><span class="small">{r}</span></div>' for c, r in offices) + "</div>" + mq, rail="Team", alt=True) +
            finale())
    write("about/index.html", page("/about", "About | OnPoint Nexus", "OnPoint Nexus connects people, tools and AI. Founded in 2021 by Vikas Sawant, 35+ people, 130+ systems shipped.", body, cur="/about"))

# ======================================================================= BOOK
def book():
    reset()
    expect = [("30 minutes with our founder", "A real conversation, not a sales script."), ("One task or one project", "The one that costs you the most time."), ("A clear next step", "If it's a fit, you get a written proposal with scope and cost.")]
    body = f'''<section class="t" data-rail="Book"><div class="t-line" aria-hidden="true"><i></i></div><div class="t-node" aria-hidden="true"></div><div class="t-branch" aria-hidden="true"><i></i></div>
<div class="wrap"><div class="stack"><span class="label">Book a strategy session</span>
<div class="hd2"><div class="t-head" style="margin-top:-28px"><h1 class="h1" style="font-size:clamp(40px,5vw,68px)">Let's find your first point.</h1><p class="lead">Pick a time that suits you. We'll look at where AI can save your team the most time.</p></div><img src="{IMG}cal.webp" alt="" width="1200" height="900"></div>
<ol class="onc">{"".join(f'<li><b>{t}</b><span>{d}</span></li>' for t, d in expect)}</ol>
<form id="prep" class="prep" novalidate><div><b>Three quick questions, so we come prepared.</b><span class="small">Optional. You can also go straight to the calendar.</span></div>
<div class="g3">
<div class="field"><label for="p-need">What do you need help with?</label><select id="p-need" name="need"><option value="">Choose one</option><option>Saving time on routine work</option><option>An AI assistant or agent</option><option>Connecting tools and data</option><option>Building software or an app</option><option>Not sure yet</option></select></div>
<div class="field"><label for="p-size">How big is your team?</label><select id="p-size" name="size"><option value="">Choose one</option><option>1 to 10</option><option>11 to 50</option><option>51 to 200</option><option>More than 200</option></select></div>
<div class="field"><label for="p-when">When would you like to start?</label><select id="p-when" name="when"><option value="">Choose one</option><option>As soon as possible</option><option>In the next three months</option><option>Later</option><option>Just exploring</option></select></div>
</div>
<div class="prep-send"><div class="field"><label for="p-em">Your email</label><input id="p-em" name="email" type="email" autocomplete="email"></div><button class="btn ghost" type="submit">Send my answers</button></div>
<p class="status small" role="status">We use your answers and email only to prepare for our call. <a href="/privacy-policy">Privacy policy</a></p></form>
<div class="cal"><iframe src="https://calendar.google.com/calendar/appointments/schedules/AcZssZ3fkKQTviRf09A_6vZHRRFWDAAaJHftfBcwU_RxvxXy9cULflDBauhi642QUMhjLhORm0DTEhZQ?gv=true" title="Book a call with Vikas Sawant" loading="lazy"></iframe></div>
<p class="note">Trouble with the calendar? <a href="https://calendar.app.google/shqED6J6FEe1rb9Z9" target="_blank" rel="noopener">Open it in a new tab</a> or email <a href="mailto:hello@onpointnexus.com">hello@onpointnexus.com</a>.</p>
</div></div></section>'''
    write("book/index.html", page("/book", "Book a strategy session | OnPoint Nexus", "Book a 30-minute strategy session with OnPoint Nexus founder Vikas Sawant to find where AI can save your team the most time.", body))


# ======================================================================= READINESS CHECK
def readiness():
    reset()
    qs = ["Your team repeats the same tasks every day or week.", "Key information (customers, orders, bookings) is kept in a digital tool, not on paper.",
          "You use at least two tools that should share information but don't.", "Customers often wait for replies outside office hours.",
          "Reports or numbers take someone hours to put together.", "You have written steps for how important tasks get done.",
          "Someone in your team would own an AI project.", "You're comfortable with AI drafting work that a person approves."]
    rows = "".join(f'<fieldset class="qrow" style="margin:0"><legend style="padding:0"><b>{i+1}. {q}</b></legend><div class="opts">' + "".join(f'<label><input type="radio" name="q{i}" value="{v}"><span>{t}</span></label>' for v, t in ((2, "Yes"), (1, "Partly"), (0, "No"))) + "</div></fieldset>" for i, q in enumerate(qs))
    body = f'''<section class="t" data-rail="Check"><div class="t-line" aria-hidden="true"><i></i></div><div class="t-node" aria-hidden="true"></div><div class="t-branch" aria-hidden="true"><i></i></div>
<div class="wrap"><div class="stack" style="max-width:900px"><span class="label">AI readiness check</span>
<div class="hd2"><div class="t-head" style="margin-top:-28px"><h1 class="h1" style="font-size:clamp(38px,4.4vw,60px)">How ready is your business for AI?</h1><p class="lead">Eight questions, two minutes. You'll get a score and a first step, with no email needed.</p></div><img src="{IMG}gauge.webp" alt="" width="1200" height="900"></div>
<form id="quiz" class="quiz" novalidate>{rows}<div class="row" style="margin-top:12px"><button class="btn" type="submit">See my result {ARROW}</button></div></form>
<div id="result" class="result" aria-live="polite"><span class="label" style="color:#9FDDEB">Your result</span><h3 class="h2" style="color:#fff"><span data-score>0</span>/100 · <span data-band></span></h3><div class="meter"><i></i></div><p data-text></p>
<div class="row"><a class="btn light" href="{BOOK}" data-ev="cta_book">Talk it through with us {ARROW}</a></div>
<form id="lead" style="display:grid;grid-template-columns:1fr 1fr auto;gap:12px;align-items:end;margin-top:8px" novalidate>
<div class="field"><label for="fn" style="color:#fff">First name</label><input id="fn" name="firstname" autocomplete="given-name"></div>
<div class="field"><label for="em" style="color:#fff">Email, for a short written plan</label><input id="em" name="email" type="email" autocomplete="email" required></div>
<button class="btn light" type="submit">Send my plan</button><p class="status small" role="status" style="grid-column:1/-1;color:#C3D3D9">We use your answers and email only to write to you about your plan. <a href="/privacy-policy">Privacy policy</a></p></form></div>
</div></div></section>'''
    write("ai-readiness/index.html", page("/ai-readiness", "AI readiness check | OnPoint Nexus", "Answer eight quick questions to see how ready your business is for AI, and get a suggested first step.", body))


def notfound():
    reset()
    body = f'''<section class="fin" style="padding-top:200px"><svg class="sweep" style="height:200px" viewBox="0 0 1440 200" preserveAspectRatio="none" aria-hidden="true"><path d="M64 0 C 64 120, 720 40, 720 150" stroke="#8FD6E6" stroke-width="1.5" fill="none" stroke-dasharray="4 6" vector-effect="non-scaling-stroke"/></svg>
<div aria-hidden="true" style="position:absolute;left:50%;top:136px;width:28px;height:28px;margin-left:-14px;border-radius:50%;border:1.5px dashed #9FB9C2"></div>
<div class="wrap"><h1 class="big">This point isn't connected.</h1><p class="lead">The page you're looking for has moved or doesn't exist.</p><div class="row" style="justify-content:center"><a class="btn" href="/">Back to home {ARROW}</a><a class="btn ghost" href="/services">Our services</a></div></div></section>'''
    write("404.html", page("/404", "Page not found | OnPoint Nexus", "This page has moved or doesn't exist.", body))


def sitemap():
    urls = ["/", "/services"] + [f"/services/{s['slug']}" for s in SERVICES] + ["/scaleos", "/how-we-work", "/security", "/work", "/about", "/book", "/ai-readiness", "/products", "/products/dinepoint", "/products/pulsework-os", "/careers"] + [f"/careers/{r['slug']}" for r in json.load(open(ROOT + "jobs.json"))["roles"] if r["status"] == "open"] + [f"/work/{c[0]}" for c in CASES] + ["/privacy-policy", "/terms"]
    x = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE}{u if u != '/' else '/'}</loc><lastmod>2026-12-25</lastmod></url>\n" for u in urls) + "</urlset>\n"
    write("sitemap.xml", x)


if __name__ == "__main__":
    write("css/nx.css", CSS.strip() + "\n")
    write("js/nx.js", JS.strip() + "\n")
    home(); services_hub()
    for s in SERVICES:
        service_page(s)
    scaleos(); how_we_work(); security(); work(); people_os(); bid()
    for s in CS:
        client_case(s)
    products(); dinepoint(); pulsework(); careers()
    legal("privacy-policy", "Privacy Policy"); legal("terms", "Terms of Service")
    about(); book(); readiness(); notfound(); sitemap()
    print("built")
