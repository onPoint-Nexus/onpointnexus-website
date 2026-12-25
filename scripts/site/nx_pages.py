"""All pages of the v6 site."""
from nx_core import *

import os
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
CASES = [  # slug, img, metric, metric label, meta, title, cats
    ("people-os", "/images/home/people-os.webp", "13", "AI agents on the build", "HR and payroll · Our own product", "People OS: an HR and payroll product, built with a team of AI agents", "ai software"),
    ("bid-process-automation", "/images/home/bid.webp", "10", "AI agents, 3 human decisions", "Workflow automation · Working prototype", "Bid process automation: from a tender to a bid that's ready to approve", "ai"),
    ("semilynx", "/images/semilynx/worker-960.webp", "AR", "smart glasses", "Manufacturing · USA", "Live expert help for factory technicians, through Google Glass", "ai software"),
    ("clinical-trac", PH + "case-clinical-trac.svg", "52", "schools", "Clinical education · USA", "The training platform used by 52 US respiratory therapy schools", "software"),
    ("ontrack-agent", PH + "case-ontrack-agent.svg", "2×", "monthly revenue", "Real estate · USA", "From WordPress to an AI-powered SaaS, with monthly revenue doubled", "ai software"),
    ("vidanta", PH + "case-vidanta.svg", "1", "member platform", "Hospitality · USA and Mexico", "One membership and booking platform for Vidanta's resort club", "software"),
    ("pininfarina", "/images/hero/pininfarina.png", "AR", "companion app", "Automotive · Germany", "The AR companion app for the Pininfarina Battista", "software"),
    ("quickheal", "/images/quickheal/qh-960.webp", "UX", "full redesign", "Cybersecurity · India", "A complete redesign for QuickHeal, India's leading antivirus brand", "software"),
    ("ifound-agent", "/images/hero/ifound.jpg", "SaaS", "modernised", "Real estate · USA", "Modernising iFound Agent's real estate platform", "software"),
    ("open-houses-direct", PH + "case-open-houses-direct.svg", "3", "platforms", "Real estate · USA", "Open house discovery on iOS, Android and web", "software"),
    ("building-pulse", PH + "case-building-pulse.svg", "AI", "workspace assistant", "Our own product", "PulseWork OS: attendance, leave, projects and an AI assistant in one workspace", "ai"),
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
                    "".join(f'<a class="card rv svc pics" href="/services/{sl}"><div class="pic"><img src="/images/home/{pic}.webp" alt="" width="1200" height="675" loading="lazy"></div><div class="tx"><h3 class="h3">{n}</h3><p>{d}</p><span class="tlink">Learn more {ARROW}</span></div></a>' for (sl, n, d), pic in zip(four, ("build", "team", "flow", "voice"))) +
                    f'</div><div class="rv"><a class="tlink" href="/services">All our services {ARROW}</a></div>', rail="What we do", sid="what-we-do")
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
    body = hero(copy, build_visual()) + services + proof + how + day + faq + finale(sub="Tell us your idea, or the one task that takes your team the most time.", who='<div class="who rv"><img src="/images/home/vikas.webp" alt="Vikas Sawant" width="160" height="160" loading="lazy"><span><b>Vikas Sawant, founder</b>Joins your first call.</span></div>')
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
            ("Will AI replace my people?", "No. AI takes the repetitive work so your people can focus on customers and decisions. A person approves anything important."),
            ("Is my data safe?", "Before we build, we agree with you in writing what data the AI may use, where it runs, what is logged and which rules apply, such as HIPAA, GDPR or India's DPDP Act."),
            ("What does it cost?", "It depends on what we build. After a strategy session we send a written proposal with a fixed scope, so you know the cost before anything starts."),
            ("How do we start?", "Book a 30-minute strategy session. We'll find the one task where AI would help you most, and show you how.")]
HOME_FAQ = [("Will AI replace my people?", "No. AI takes the repetitive work, and a person approves anything important."),
            ("Is my data safe?", "Before we build, we agree with you in writing what data the AI may use, where it runs, what is logged and which rules apply, such as HIPAA, GDPR or India's DPDP Act."),
            ("What does it cost?", "After a strategy session we send a written proposal with a fixed scope, so you know the cost before anything starts.")]


# ======================================================================= SERVICES DATA
SERVICES = [
    dict(slug="voice-agents", group=RUN, name="Healthcare Voice Agents", ill="call",
         promise="Every patient call answered.", short="An AI voice agent that picks up when your front desk can't, books visits and passes anything clinical to your staff.",
         bullets=["Picks up after hours and at busy times", "Books, moves and confirms visits", "Hands anything clinical to a person"],
         h1="Every patient call, answered.", intro="A voice agent for clinics and healthcare practices. It picks up when your front desk is busy or closed, books and moves visits, and passes every clinical question to your team.",
         flow=[("sys", "A patient calls at 7:40 pm", "The front desk has closed"), ("ai", "The voice agent answers", "And says that it's an AI assistant"),
               ("ai", "It asks what the caller needs", "A new visit, a change or a question"), ("ai", "It offers times from your calendar", "And books the one they choose"),
               ("p", "Anything clinical goes to your staff", "With a short note of the call"), ("ai", "A summary waits in the morning", "So your team starts prepared")],
         cols=[("The problem", "Calls go unanswered", "The front desk is with a patient, at lunch or closed, and the caller tries another clinic."),
               ("What we set up", "A voice agent on your number", "It follows your script, your hours and your booking rules, and knows when to hand over."),
               ("What changes", "Your team gets time back", "Routine calls are handled, and your staff focus on the people in front of them.")],
         uses=["After-hours calls", "Overflow at busy times", "Booking and rescheduling", "Visit reminders and confirmations", "Directions, hours and insurance questions", "New patient enquiries"],
         tools=["Your phone number", "Your calendar", "Your practice software", "Your CRM", "WhatsApp", "Email"],
         faq=[("Can I hear it first?", "We're getting a live demo line ready. Book a call and we'll walk you through how it would handle your own front desk calls."),
              ("Will it give medical advice?", "No. It's set up to handle bookings and simple questions. Clinical questions go to your staff, and a caller who describes an emergency is told to call the emergency number."),
              ("Do callers know it's AI?", "Yes. It says so at the start of the call, and callers can ask for a person."),
              ("What about HIPAA?", "Before any patient information is used, we agree with you in writing which rules apply, which tools may handle it and what is recorded.")]),
    dict(slug="ai-automation", group=RUN, name="AI Automation & Workflows", ill="flow",
         promise="Let routine work run itself.", short="Forms, follow-ups, reminders and data entry flow between your tools on their own.",
         bullets=["No more copy-paste between apps", "Nothing falls through the cracks", "Works with the tools you have"],
         h1="Let routine work run itself.", intro="We find the tasks your team repeats every day and hand them to automations and AI. Your people approve what matters; everything else just happens.",
         flow=[("sys", "A new enquiry arrives", "Website form, WhatsApp or phone"), ("ai", "AI reads it and creates the record", "In your CRM, with nothing typed twice"),
               ("ai", "Three appointment slots are offered", "From your live calendar"), ("ai", "A reply is drafted in your tone", "With the details the customer needs"),
               ("p", "Your team approves and sends", "Nothing important goes out unchecked"), ("ai", "The dashboard updates", "So you see the day as it happens")],
         cols=[("The problem", "Hours lost to busywork", "Your team re-types the same details into several tools and chases replies by hand."),
               ("What we set up", "Automations on the repetitive steps", "Intake, follow-ups, reminders, data entry, documents and reporting, connected end to end."),
               ("What changes", "Same team, more done", "People spend their time on customers and decisions. AI drafts; people decide.")],
         uses=["Lead and enquiry intake", "Appointment booking and reminders", "Quotes, invoices and payment reminders", "Onboarding paperwork", "Weekly and monthly reports", "Moving data between systems"],
         tools=["Google Workspace", "Microsoft 365", "WhatsApp", "Your CRM", "GoHighLevel", "Zoho", "Tally", "QuickBooks", "Calendars"],
         faq=[("Which tasks should we automate first?", "The ones that happen often, follow the same steps and take real time. In the audit we list them and pick the one with the biggest payoff."),
              ("What if something goes wrong?", "Every automation has checks and a person-approval step wherever money, records or customers are involved, and a log that you can review.")]),
    dict(slug="ai-agents", group=RUN, name="AI Assistants & Agents", ill="chat",
         promise="A helper for every team.", short="Assistants that answer customers, book appointments and prepare work for your staff to approve.",
         bullets=["Replies in minutes, day and night", "Your tone, your rules", "A person approves what matters"],
         h1="A helper for every team.", intro="AI assistants that answer questions, book appointments, prepare documents and follow up, using your information and your rules. They work around the clock; your team stays in charge.",
         flow=[("sys", "A customer asks a question at 11 pm", "On WhatsApp, chat or email"), ("ai", "The assistant checks your information", "Policies, prices, availability"),
               ("ai", "It answers and offers to book", "In your tone"), ("ai", "The booking is made", "And added to your calendar"),
               ("p", "Anything unusual goes to your team", "With the conversation summarised"), ("ai", "Next morning, it's all in one place", "Ready for your staff")],
         cols=[("The problem", "Questions wait for office hours", "Customers expect quick answers, and your team can't be online all the time."),
               ("What we set up", "Assistants trained on your business", "Customer, sales, support and internal assistants that know your documents and rules."),
               ("What changes", "Faster answers, calmer team", "Simple questions are handled; your people take the conversations that need a human.")],
         uses=["Customer support on chat and WhatsApp", "Booking and rescheduling", "Answering staff questions from your documents", "Preparing proposals and replies", "Qualifying new leads", "Summarising calls and meetings"],
         tools=["WhatsApp", "Website chat", "Email", "Your CRM", "Calendars", "Google Drive", "SharePoint", "Slack", "Microsoft Teams"],
         faq=[("Will it say something wrong?", "Assistants answer only from your approved information, hand off when unsure, and every conversation can be reviewed."),
              ("Can customers tell it's AI?", "Yes. We always make it clear they're talking to an assistant, and they can reach a person at any time.")]),
    dict(slug="ai-integration", group=RUN, name="AI Integration", ill="hub",
         promise="AI inside the tools you already use.", short="We connect AI to your email, spreadsheets, accounting and CRM, so nobody has to learn a new system.",
         bullets=["Keep your current software", "One view of your data", "Your data stays in your accounts"],
         h1="AI inside the tools you already use.", intro="You don't need new software to use AI. We connect it to the systems you already pay for, so your information flows between them and your team works where it always has.",
         flow=[("sys", "Your tools today", "Email, spreadsheets, CRM, accounting"), ("ai", "We connect them securely", "With your own accounts and keys"),
               ("ai", "Data flows between them", "Updated once, correct everywhere"), ("ai", "AI works on top", "Summaries, drafts, checks, alerts"),
               ("p", "Your team approves changes", "To records and money"), ("ai", "Changes are logged", "So you can review what happened and when")],
         cols=[("The problem", "Information lives in silos", "The same customer exists in five places, and nobody's sure which version is right."),
               ("What we set up", "Connections and AI on top", "Secure links between your systems, plus AI features where they help most."),
               ("What changes", "One source of truth", "Your team trusts the numbers and stops switching between apps to find things.")],
         uses=["Connect CRM, email and accounting", "AI summaries inside your CRM", "Document reading and data extraction", "Smart search across your files", "Alerts when something needs attention", "Adding AI to your existing app"],
         tools=["Salesforce", "HubSpot", "Zoho", "Tally", "QuickBooks", "Google Workspace", "Microsoft 365", "Health Gorilla", "Your own systems"],
         faq=[("Do we have to replace our software?", "No. That's the point: we work with what you already have, and only suggest a change if something truly blocks you."),
              ("Where does our data go?", "We keep it in your own accounts wherever possible, use the AI settings that keep it out of model training where the provider offers them, and limit access to what each step needs.")]),
    dict(slug="data-dashboards", group=RUN, name="Data & Dashboards", ill="bars",
         promise="See your business, live.", short="Dashboards that update themselves, so leaders decide with today's numbers, not last week's.",
         bullets=["Numbers update daily", "One view across all your tools", "Plain-language summaries by AI"],
         h1="See your business, live.", intro="We pull the numbers from every tool you use into one clear dashboard that updates itself, with AI summaries that tell you what changed and what needs attention.",
         flow=[("sys", "Data sits in many tools", "Sales, finance, operations"), ("ai", "We connect and clean it", "So the numbers agree"),
               ("ai", "Dashboards update themselves", "Every day, without manual work"), ("ai", "AI writes the morning summary", "What changed, and why it matters"),
               ("p", "Leaders decide", "With today's numbers"), ("ai", "Targets and alerts", "When something drifts")],
         cols=[("The problem", "Reports arrive too late", "Someone spends Friday building a spreadsheet that's out of date by Monday."),
               ("What we set up", "Live dashboards and summaries", "Connected data, clear charts and a daily AI briefing for leadership."),
               ("What changes", "Faster, calmer decisions", "Everyone looks at the same numbers, and problems show up early.")],
         uses=["Daily leadership dashboard", "Sales and pipeline tracking", "Cash flow and collections", "Team workload and capacity", "Customer and service metrics", "Automatic weekly reports"],
         tools=["Google Sheets", "Excel", "Looker Studio", "Power BI", "Your CRM", "Accounting tools", "Databases"],
         faq=[("We already have spreadsheets. Why change?", "Keep them if they work. We connect them so they update themselves, and add a clear view on top."),
              ("Who can see what?", "Access follows your roles, so each person sees what they need and nothing more.")]),
    dict(slug="agentic-development", group=BUILD, name="Agentic Development", ill="board",
         promise="Software built faster, with AI agents.", short="Our engineers lead a team of AI agents to build your apps and platforms, with every release checked by a person.",
         bullets=["Web, mobile and SaaS", "More delivered with the same team", "Or we set it up for your own team"],
         h1="Software built faster, with AI agents.", intro="Our engineers lead a team of AI agents that plan, write, test and review code. It's how we build our own platforms, and we can build yours the same way, or set it up inside your team.",
         flow=[("sys", "You describe what you need", "In plain words"), ("ai", "A planning agent writes the spec", "Your team reviews it"),
               ("ai", "Builder agents write the code", "Backend, frontend and mobile"), ("ai", "Testing agents check every change", "Before anyone sees it"),
               ("p", "An engineer reviews and approves", "Every release, every time"), ("ai", "It goes live", "And the agents move to the next task")],
         cols=[("The problem", "Software takes too long", "Backlogs grow faster than teams can hire, and every delay costs money."),
               ("What we do", "An agent team led by engineers", "Specialised AI agents with clear rules, tests and human review at each step."),
               ("What changes", "More shipped, same quality", "Your roadmap moves faster without cutting corners on testing or security.")],
         uses=["New web platforms and SaaS", "Mobile apps", "Rebuilding old systems", "Adding features to existing products", "Automated testing", "Setting up an agent team for your developers"],
         tools=["GitHub", "GitLab", "Jira", "Linear", "AWS", "Google Cloud", "Azure", "Your repositories"],
         faq=[("Is AI-written code safe?", "Every change goes through automated tests and a review by an experienced engineer before it ships. We set agents up without access to live customer data."),
              ("Can you set this up for our own developers?", "Yes. We install the same agent team, rules and guardrails in your repositories and train your team to run it.")],
         proof=True),
    dict(slug="custom-software", group=BUILD, name="Custom Software & Mobile Apps", ill="code",
         promise="Your idea, built properly.", short="Web platforms, SaaS products and native mobile apps, designed and built end to end.",
         bullets=["Design, build and launch", "iOS, Android and web", "You own the code"],
         h1="Your idea, built properly.", intro="From first sketch to App Store, we design and build web platforms, SaaS products and mobile apps, using AI agents to move faster and experienced engineers to keep quality high.",
         flow=[("sys", "We start with your goal", "Who it's for and what it must do"), ("ai", "Designs you can click through", "Before any code is written"),
               ("ai", "Engineers and agents build it", "In small, working pieces"), ("ai", "Tested on real devices", "Phones, tablets and browsers"),
               ("p", "You approve each release", "Nothing ships without you"), ("ai", "Launch and support", "Updates as your users grow")],
         cols=[("The problem", "Ideas stuck on the whiteboard", "You know what you need, but not who can build it well."),
               ("What we do", "Design, build and launch", "One team from design to launch, with AI agents to speed up the work."),
               ("What changes", "A product your users love", "Clean design, solid engineering and full ownership of your code.")],
         uses=["SaaS platforms", "Customer and partner portals", "iOS and Android apps", "Internal tools", "Marketplaces and booking apps", "AR and connected-device apps"],
         tools=["React", "Next.js", "Flutter", "Swift", "Kotlin", "Node.js", "Python", "Django", "AWS · GCP · Azure"],
         faq=[("Do we own the code?", "Yes. You own everything we build for you, and we hand over the code and documentation."),
              ("Can you take over an existing app?", "Yes. We start with a review of the code and a plan, then improve it step by step.")]),
    dict(slug="dedicated-engineers", group=BUILD, name="Dedicated Engineers", ill="people",
         promise="Senior engineers on your team.", short="Experienced engineers who join your team, work your hours and bring their AI agent workflow with them.",
         bullets=["Senior, vetted engineers", "Work in your tools and rituals", "Bring AI agents with them"],
         h1="Senior engineers, on your team.", intro="Add experienced engineers who join your stand-ups, work in your tools and bring the AI agent workflow we use every day, so they deliver more from week one.",
         flow=[("sys", "You tell us the skills you need", "And how your team works"), ("ai", "We introduce matched engineers", "You interview and choose"),
               ("ai", "They join your team", "Your tools, your rituals, your hours"), ("ai", "They bring their agents", "To speed up coding and testing"),
               ("p", "You lead the work", "They report to you"), ("ai", "Scale up or down", "As your roadmap changes")],
         cols=[("The problem", "Hiring is slow", "Good engineers are hard to find, and every month without them delays your roadmap."),
               ("What we provide", "Senior engineers, ready to work", "Vetted engineers across web, mobile, cloud, data and AI."),
               ("What changes", "More capacity, quickly", "Your team grows without the long hiring cycle.")],
         uses=["Frontend and backend", "Mobile (iOS, Android, Flutter)", "Cloud and DevOps", "Data and AI engineering", "QA and test automation", "Technical leads"],
         tools=["Your repositories", "Your project tools", "Slack", "Microsoft Teams", "Jira", "Linear"],
         faq=[("Which time zones do you cover?", "We have teams in India and North America, and engineers can overlap with your working day."),
              ("How quickly can someone start?", "After you choose an engineer, we agree a start date together. It's usually much faster than hiring.")]),
    dict(slug="agent-bootcamp", group=BUILD, name="Agent Team Bootcamp", ill="code",
         promise="Set up your own AI agent team.", short="A hands-on programme for founders and tech leads to set up and run their own AI development team.",
         bullets=["Small cohorts, hands-on", "Your own repository", "Rules and guardrails included"],
         h1="Set up your own AI agent team.", intro="A hands-on programme for founders, CTOs and tech leads. You set up an AI agent development team in your own repository, with the rules, tests and guardrails we use ourselves.",
         flow=[("sys", "Bring a real project", "Your own repository"), ("ai", "Set up the agent team", "Planning, building, testing, reviewing"),
               ("ai", "Write the rules", "What agents may and may not do"), ("ai", "Ship real work together", "In live sessions"),
               ("p", "You review every change", "And learn what to look for"), ("ai", "Leave with a working setup", "And a playbook for your team")],
         cols=[("Who it's for", "Founders and tech leads", "People who want their own team to build with AI agents, safely."),
               ("What you do", "Hands-on, in your code", "Set up, run and review an agent team on a real project."),
               ("What you leave with", "A working setup", "Agents, rules, tests and a playbook your team can keep using.")],
         uses=["Agent roles and prompts", "Rules and guardrails", "Testing and review habits", "Security and access", "Measuring output", "Rolling it out to your team"],
         tools=["Claude Code", "GitHub", "GitLab", "Your CI", "Your repositories"],
         faq=[("Do I need to be an engineer?", "You should be comfortable with code reviews. For non-technical founders, we recommend Agentic Development instead."),
              ("When is the next cohort?", "Cohorts are small and announced to our list first. Book a call and we'll tell you the next dates.")]),
]
SV = {s["slug"]: s for s in SERVICES}


def service_page(s):
    reset()
    others = [x for x in SERVICES if x["group"] == s["group"] and x["slug"] != s["slug"]][:3]
    copy = f'''<span class="label rv"><a href="/services" style="text-decoration:none">Services</a> · {s["group"]}</span>
<h1 class="h1 rv" style="font-size:clamp(40px,5.4vw,76px)">{s["h1"]}</h1>
<p class="lead rv">{s["intro"]}</p>
<div class="row rv"><a class="btn" href="{BOOK}" data-ev="cta_book">Book a strategy session {ARROW}</a><a class="tlink" href="#how-it-works">See an example {ARROW}</a></div>'''
    flow = '<div class="steps">' + "".join(f'<div class="step{" p" if k == "p" else ""}"><span class="mk {k}"></span><span><b>{t}</b><small>{d}</small></span></div>' for k, t, d in s["flow"]) + "</div>"
    vis = f'<div style="padding:20px;border-radius:28px;background:var(--alt)" id="how-it-works"><div class="row small muted" style="justify-content:space-between;padding:2px 4px 12px"><span>One piece of work, start to finish</span><span>Example</span></div>{flow}</div>'
    cols = '<div class="g3">' + "".join(f'<div class="rv" style="display:flex;flex-direction:column;gap:10px"><span class="small muted">{k}</span><h3 class="h3">{t}</h3><p>{d}</p></div>' for k, t, d in s["cols"]) + "</div>"
    uses = '<div class="g3">' + "".join(f'<div class="rv" style="display:flex;gap:14px;align-items:baseline;padding:18px 0;border-top:1px solid var(--line)"><span class="small muted">{i+1:02d}</span><span style="font-size:18px;color:var(--ink)">{u}</span></div>' for i, u in enumerate(s["uses"])) + "</div>"
    tools = '<div class="chips rv">' + "".join(f'<span class="chip out">{t}</span>' for t in s["tools"]) + "</div>"
    proof_block = ""
    proof_block_fn = proof_block_
    if s.get("proof"):
        proof_block = proof_block_fn("We build our own software this way.", "Our own HR and payroll platform is being built by a 13-agent team led by our engineers. Here's what that looks like.", cases=False)
    more = '<div class="g3">' + "".join(f'<a class="card rv" href="/services/{o["slug"]}"><span class="kick">{o["name"]}</span><h3 class="h3" style="font-size:24px">{o["promise"]}</h3><p>{o["short"]}</p><span class="tlink" style="align-self:flex-start;margin-top:auto">Learn more {ARROW}</span></a>' for o in others) + "</div>"
    body = (hero(copy, vis, sub=True) +
            tsec("See it", head("What changes for your team.") + f'<img class="pimg rv" src="{PH}service-{s["slug"]}.svg" alt="Illustration: {s["name"]} in action" width="1200" height="560" loading="lazy">' + cols, rail="See it", dark=True) +
            tsec("Where it helps", head("Common places to start.") + uses, rail="Examples", alt=True) +
            tsec("Works with", head("Works with the tools you already use.") + tools, rail="Your tools") +
            proof_block +
            tsec("How we work", head("Audit. Build. Evolve.", "Each step ends with something working, and you approve it before we move on.") + how_block(), rail="How we work", alt=True) +
            tsec("Questions", head("Questions we hear often.") + faqs(s["faq"]), rail="Questions") +
            tsec("Related", head("Works well with.") + more, rail="Related", alt=True) +
            finale(h="Start with one point.", sub=f"Tell us about one process or project. We'll show you what {s['name'].split(' &')[0]} could do for your team."))
    write(f"services/{s['slug']}/index.html", page(f"/services/{s['slug']}", f"{s['name']} | OnPoint Nexus", s["intro"], body, cur="/services"))


def services_hub():
    reset()
    copy = f'''<span class="label rv">Services</span><h1 class="h1 rv">Put AI to work, one service at a time.</h1>
<p class="lead rv">Build software with AI agents, set up an agent team of your own, automate routine work or let AI answer your calls. Start with one, and add the rest when you're ready.</p>
<div class="row rv"><a class="btn" href="{BOOK}" data-ev="cta_book">Book a strategy session {ARROW}</a><a class="tlink" href="/ai-readiness">Not sure where to start? {ARROW}</a></div>'''
    vis = hero_visual(tools=[("Automation", -150), ("Assistants", -95), ("Integration", -35), ("Dashboards", 35), ("Software", 95), ("Voice agents", 150)],
                      toasts=[("Run your business", 2, 59, False), ("Build your software", 58, 37, False), ("You approve what matters", 22, 93, True)], cap="ScaleOS connects them")
    grp = lambda g: '<div class="more wide">' + "".join(f'<a class="rv" href="/services/{x["slug"]}"><b>{x["name"]}</b><span>{x["short"]}</span></a>' for x in (SV[m[0]] for m in SVC_MENU) if x["group"] == g) + "</div>"
    body = (hero(copy, vis) +
            tsec("Build your software with AI", head("For founders, CTOs and agencies.", "Ship more with AI agents led by experienced engineers, or set up an agent team of your own.") + grp(BUILD), rail="Build your software") +
            tsec("Run your business on AI", head("For owners and operations teams.", "Save time on routine work and see your numbers live, without changing the tools you use.") + grp(RUN), rail="Run your business", alt=True) +
            tsec("The system behind it", head("Every service runs on ScaleOS.", "The same connections, guardrails and dashboards, growing with you as you add more.") + f'<div class="rv"><a class="btn ghost" href="/scaleos">Explore ScaleOS {ARROW}</a></div>', rail="ScaleOS") +
            finale())
    write("services/index.html", page("/services", "Services | AI automation, AI integration & agentic development | OnPoint Nexus", "Agentic development, agent team setup, automation workflows, AI assistants, integration, dashboards, voice agents, custom software and dedicated engineers.", body, cur="/services"))


# ======================================================================= SCALEOS
def scaleos():
    reset()
    copy = f'''<span class="label rv">ScaleOS™</span><h1 class="h1 rv">One system that connects your whole business.</h1>
<p class="lead rv">ScaleOS is how we put AI to work: your tools connected, routine work automated, live numbers for leaders, assistants for every team, and steady improvement as you grow.</p>
<div class="row rv"><a class="btn" href="{BOOK}" data-ev="cta_book">Book a strategy session {ARROW}</a><a class="tlink" href="#agentic">ScaleOS Agentic for software teams {ARROW}</a></div>'''
    vis = hero_visual(tools=[("Connect", -150), ("Automate", -90), ("See", -30), ("Assist", 30), ("Evolve", 90), ("Your team", 150)],
                      toasts=[("Tools connected", 2, 59, False), ("Workflows running", 60, 37, False), ("Changes approved by you", 22, 93, True)], cap="ScaleOS")
    parts = [("ScaleSync™", "Connect", "Your tools share one set of correct, up-to-date data."), ("ScaleFlow™", "Automate", "Routine work flows between them without manual steps."),
             ("ScaleVision™", "See", "Live dashboards and daily summaries for leadership."), ("ScaleAI™", "Assist", "Assistants and agents for sales, support, operations and HR."),
             ("ScaleMax™", "Evolve", "Regular tuning and new automations as your business grows.")]
    five = '<div class="g5">' + "".join(f'<div class="card rv" style="padding:24px;gap:10px"><span class="small muted">{i+1:02d} · {n}</span><b class="h3" style="font-size:26px">{t}</b><p class="small" style="font-size:15px">{d}</p></div>' for i, (n, t, d) in enumerate(parts)) + "</div>"
    roles = [("Planner", "Turns your request into a clear spec"), ("Analyst", "Checks the rules and edge cases"), ("Backend builders", "Write the server code and APIs"), ("Frontend builders", "Build the screens people use"),
             ("Testers", "Write and run tests on every change"), ("Reviewer", "Checks quality before a person does")]
    agentic = '<div class="g3">' + "".join(f'<div class="rv" style="display:flex;flex-direction:column;gap:6px;padding:20px 0;border-top:1px solid var(--line)"><b style="font-size:18px;font-weight:500;color:#fff;display:flex;gap:10px;align-items:center"><span class="mk ai" style="margin:0"></span>{t}</b><span>{d}</span></div>' for t, d in roles) + "</div>"
    guard = [("Your accounts", "We build in your cloud, with your keys and repositories."), ("People approve", "Releases, money and records always wait for a person."),
             ("Actions you can trace", "Each agent gets its own identity and a log you can review."), ("Test data only", "We set agents up to work with test data, not your customers' records.")]
    body = (hero(copy, vis) +
            tsec("What ScaleOS does", head("Five parts, one connected system.", "Start with the part that matters most to you. Each one makes the next easier.") + five, rail="Five parts") +
            tsec("How services connect", head("Every service plugs into the same system.", "Voice agents, automations, assistants, dashboards and software all share the same connections and guardrails, so nothing becomes another silo.") +
                 '<div class="g5">' + "".join(f'<a class="card rv" href="/services/{s}" style="padding:24px;gap:8px"><span class="kick">{n}</span><span>{d}</span></a>' for s, n, d, g in SVC_MENU if g == RUN) + "</div>", rail="Services", alt=True) +
            tsec("ScaleOS Agentic", head("For software teams: an AI agent team, installed.", "The same approach, applied to building software. Specialised agents plan, build and test; experienced engineers review and approve every release.") + agentic + '<div class="lb rv" data-live><div class="lb-top"><span class="live">Our agent team · live board</span><span>Illustration</span></div><div class="lb-cols"><div class="lb-col"><small>Agents building</small><div class="lb-list"></div></div><div class="lb-col rvw"><small>In review</small><div class="lb-list"></div></div><div class="lb-col done"><small>Merged</small><div class="lb-list"></div></div></div><p class="lb-foot"><b>13 agents, 531 pull requests merged</b> in the first ten days of building our own HR and payroll platform.</p></div>' +
                 f'<div class="row rv"><a class="btn ghost" href="/services/agentic-development">Agentic Development {ARROW}</a><a class="tlink" href="/services/agent-bootcamp">Set it up for your own team {ARROW}</a></div>', rail="ScaleOS Agentic", sid="agentic", dark=True) +
            tsec("Guardrails", head("Your data stays yours.") + '<div class="g4">' + "".join(f'<div class="rv" style="display:flex;flex-direction:column;gap:8px;padding-top:18px;border-top:1px solid var(--ink)"><b style="font-size:17px;font-weight:500;color:var(--ink)">{t}</b><span style="font-size:15px">{d}</span></div>' for t, d in guard) + "</div>", rail="Guardrails", alt=True) +
            tsec("How we work", head("Audit. Build. Evolve.") + how_block(), rail="How we work") +
            finale())
    write("scaleos/index.html", page("/scaleos", "ScaleOS | The AI operating system for your business | OnPoint Nexus", "ScaleOS connects your tools, automates routine work, gives leaders live numbers and adds AI assistants, with guardrails and people in charge.", body, cur="/scaleos"))


# ======================================================================= HOW WE WORK
def how_we_work():
    reset()
    copy = f'''<span class="label rv">How we work</span><h1 class="h1 rv">Simple steps. You're in control.</h1>
<p class="lead rv">Every project follows the same path: understand the work, build something real, then keep improving it. Nothing moves forward until you approve it.</p>
<div class="row rv"><a class="btn" href="{BOOK}" data-ev="cta_book">Book a strategy session {ARROW}</a></div>'''
    vis = hero_visual(tools=[("Audit", -150), ("Plan", -90), ("Build", -30), ("Test", 30), ("Launch", 90), ("Evolve", 150)],
                      toasts=[("Plan approved", 2, 59, True), ("Pilot running", 60, 37, False), ("Next step approved", 22, 93, True)], cap="Your project")
    stages = [("Audit", "Understand the work", ["We talk with the people who do the work", "We map where time and money go", "We pick the first, highest-value task"], "You get: a written plan with scope and cost", "You approve the plan"),
              ("Build", "Make one thing work, for real", ["We connect your tools securely", "We build the automation, assistant or feature", "We run real work through it with your team"], "You get: something working in your business", "You approve the result"),
              ("Evolve", "Keep improving", ["We tune what's running", "We add the next automation or feature", "We report what changed each month"], "You get: steady gains you can see", "You sign off each step")]
    st = "".join(f'''<div class="card rv" style="gap:14px"><span class="small muted">Step {i+1}</span><h3 class="h3" style="font-size:34px">{t}</h3><b style="font-weight:500;color:var(--ink)">{sub}</b>{ticks(bs)}<p class="small" style="font-size:15px;color:var(--ink)">{get}</p><span class="gate">{g}</span></div>''' for i, (t, sub, bs, get, g) in enumerate(stages))
    where = [("Your cloud", "AWS, Google Cloud or Azure, in your own account."), ("Your servers", "On your own hardware, for full control."), ("Fully private", "Private AI models that never leave your network, where needed.")]
    models = [("A project", "A clear scope and a fixed proposal. Ideal for a first automation or a new app."), ("Ongoing improvement", "A monthly plan to keep adding and tuning automations and features."), ("A dedicated team", "Engineers and agents working as part of your team, for as long as you need.")]
    body = (hero(copy, vis) +
            tsec("The steps", head("Audit. Build. Evolve.") + f'<div class="g3">{st}</div>', rail="The steps") +
            tsec("Guardrails", head("People stay in charge.", "AI does the busywork. Anything involving money, records, customers or releases waits for a person.") +
                 '<div class="g4">' + "".join(f'<div class="rv" style="display:flex;flex-direction:column;gap:8px;padding-top:18px;border-top:1px solid var(--ink)"><b style="font-size:17px;font-weight:500;color:var(--ink)">{t}</b><span style="font-size:15px">{d}</span></div>' for t, d in (("People approve", "Clear approval steps wherever it matters."), ("Actions you can review", "We set up logs, so you can see what happened and when."), ("Least access", "Each automation sees only what it needs."), ("Your rules, agreed first", "We settle which rules apply, such as HIPAA, GDPR or the DPDP Act, before we build."))) + "</div>", rail="Guardrails", alt=True) +
            tsec("Where it runs", head("Your data stays where you want it.") + '<div class="g3">' + "".join(f'<div class="card rv"><h3 class="h3">{t}</h3><p>{d}</p></div>' for t, d in where) + "</div>", rail="Where it runs") +
            tsec("Ways to work together", head("Start small or go big.", "We send a written proposal after the strategy session, so you know the scope and cost before anything starts.") + '<div class="g3">' + "".join(f'<div class="card tint rv"><h3 class="h3">{t}</h3><p>{d}</p></div>' for t, d in models) + "</div>", rail="Working together", alt=True) +
            tsec("Questions", head("Questions we hear often.") + faqs(HOW_FAQ), rail="Questions") +
            finale())
    write("how-we-work/index.html", page("/how-we-work", "How we work | Audit, Build, Evolve | OnPoint Nexus", "Audit, Build, Evolve: how OnPoint Nexus puts AI to work in your business, with guardrails and people in charge at every step.", body, cur="/how-we-work"))


# ======================================================================= DATA & SECURITY
def security():
    reset()
    copy = f'''<span class="label rv">Data &amp; security</span><h1 class="h1 rv">Your data, on your terms.</h1>
<p class="lead rv">Before we build anything, we agree with you in writing what the AI may see, what it may do and who approves it.</p>
<div class="row rv"><a class="btn" href="{BOOK}" data-ev="cta_book">Book a strategy session {ARROW}</a></div>'''
    vis = hero_visual(tools=[("Your data", -150), ("Your accounts", -90), ("Access", -30), ("Approvals", 30), ("Logs", 90), ("Your rules", 150)],
                      toasts=[("Access agreed", 2, 59, True), ("Change logged", 60, 37, False), ("Approved by your team", 22, 93, True)], cap="Agreed before we build")
    grid = lambda rows, n: f'<div class="{n}">' + "".join(f'<div class="rv" style="display:flex;flex-direction:column;gap:8px;padding-top:18px;border-top:1px solid var(--ink)"><b style="font-size:17px;font-weight:500;color:var(--ink)">{t}</b><span style="font-size:15px">{d}</span></div>' for t, d in rows) + "</div>"
    first = [("What data is used", "Which information each automation or agent needs, and what it must never see."), ("Where it runs", "Your own accounts wherever possible, or another setup that you choose."), ("Who approves", "The steps that always wait for a person on your team."),
             ("What is logged", "Which actions are recorded, and who can review them."), ("What is kept", "How long recordings, messages and logs stay, and when they're deleted."), ("Which rules apply", "Such as HIPAA, GDPR or India's DPDP Act, depending on your business.")]
    care = [("No clinical advice", "Agents handle bookings and simple questions. Clinical ones go to your staff."), ("Callers are told", "A voice agent says that it's AI, and callers can ask for a person."), ("Agreements first", "We settle the agreements your rules call for before any patient information is used.")]
    qs = [("Will our data train AI models?", "We choose AI services and settings with you, and use the options that keep your data out of model training where the provider offers them."),
          ("Can we see what the AI did?", "Yes. We set up logs with every automation, so you can review what happened and when."),
          ("Who on your team can see our data?", "Only the people working on your project, with the access you agree to. You can remove it at any time.")]
    body = (hero(copy, vis) +
            tsec("Before we build", head("Six things we agree first.", "They go into your proposal, so everyone works from the same page.") + grid(first, "g3"), rail="Before we build") +
            tsec("Healthcare", head("Extra care for patient information.") + grid(care, "g3") + f'<div class="rv"><a class="tlink" href="/services/voice-agents">Healthcare Voice Agents {ARROW}</a></div>', rail="Healthcare", alt=True) +
            tsec("Questions", head("Questions we hear often.") + faqs(qs), rail="Questions") +
            finale(h="Bring us your rules.", sub="Tell us what your business has to protect. We'll show you how we'd build around it."))
    write("security/index.html", page("/security", "Data & security | OnPoint Nexus", "What OnPoint Nexus agrees with you before building with AI: what data is used, where it runs, who approves, and what is logged and kept.", body))


# ======================================================================= WORK
def work():
    reset()
    copy = f'''<span class="label rv">Work</span><h1 class="h1 rv">130+ systems shipped since 2021.</h1>
<p class="lead rv">Healthcare, real estate, manufacturing, automotive, education and more. A few of the projects we're proud of.</p>
<div class="logos rv" style="border:0;padding:0">{"".join(f"<span>{l}</span>" for l in LOGOS[:6])}</div>'''
    vis = hero_visual(tools=[("Healthcare", -150), ("Real estate", -90), ("Manufacturing", -30), ("Automotive", 30), ("Education", 90), ("Cybersecurity", 150)],
                      toasts=[("130+ systems", 2, 59, False), ("Since 2021", 62, 37, False), ("Clients in USA, Europe, India", 18, 93, False)], cap="Our work")
    filt = '<div class="filters rv" role="group" aria-label="Filter projects"><button data-f="all" aria-pressed="true">All</button><button data-f="ai" aria-pressed="false">AI &amp; automation</button><button data-f="software" aria-pressed="false">Software &amp; apps</button></div>'
    body = (hero(copy, vis) +
            tsec("Case studies", head("Selected projects.") + filt + '<div class="grid-cases cases light" style="display:grid;grid-auto-flow:row;overflow:visible">' + "".join(case_card(c) for c in CASES) + "</div>", rail="Case studies") +
            proof_block_("In numbers.", "What we've shipped, and how our own AI agent team works.", rail="In numbers", cases=False) +
            finale(h="Your project could be next.", sub="Tell us what you want to build or automate. We'll show you how we'd approach it."))
    write("work/index.html", page("/work", "Work | Case studies | OnPoint Nexus", "Case studies from OnPoint Nexus: AI, automation, web and mobile platforms for healthcare, real estate, manufacturing, automotive and more.", body, cur="/work"))


# ======================================================================= NEW CASE STUDIES
STUDIES = [
    dict(slug="people-os", label="Our own product · HR and payroll", h1="How AI agents built our HR and payroll product.",
         intro="People OS is an HR and payroll product for companies in India. We took it from a written requirement to a working system with a team of AI agents, led by our engineers.",
         facts=[("13", "AI agents, in five roles"), ("216", "questions answered before the build began"), ("531", "changes merged in the first ten days")],
         idea=("One place for everything HR does.", "Leave in one tool, attendance in another, payroll in a spreadsheet. We wanted one system that covers an employee from the job offer to the final settlement, and gets Indian payroll right."),
         steps=[("sys", "We wrote down what HR needs", "Twelve areas, from leave to exit, in plain language"), ("p", "People answered the hard questions first", "216 decisions, recorded so that no agent has to guess"),
                ("ai", "Agents broke the work into small pieces", "Each with a clear test for when it's done"), ("ai", "Builder and testing agents worked side by side", "Payroll is checked against more than 50 worked examples"),
                ("p", "People approve what matters", "Every release, and every tax and statutory rate")],
         stitle="What we did, step by step.", rail="How we built it",
         ftitle="What People OS covers.", fsub="One login for HR, finance, managers and employees. Each sees only what they should.",
         feats=[("Hiring and onboarding", "Jobs, candidates, offers and a joining checklist."), ("People and organisation", "Employee records, departments, roles and permissions."), ("Leave and attendance", "Policies, balances, clock-in with a location check, and approvals."),
                ("Payroll", "Salary structures, monthly runs, payslips, loans and arrears."), ("Statutory and tax", "PF, ESI, professional tax, TDS and investment proofs."), ("Documents and letters", "Templates, signatures and letters issued to each employee."),
                ("Exits", "Resignation, clearance, and the full and final settlement."), ("Support and updates", "Helpdesk, complaints and company announcements."), ("Reports and audit", "Standard reports, and a record of who changed what.")],
         ctitle="What made it work.", cols=[("Clear rules", "Every agent knows its job", "One plans, one writes the specs, and the others build or test. Builders don't approve their own work."), ("Tests first", "Nothing moves without a check", "Every change is tested before it joins the product."), ("People in charge", "Our engineers make the calls", "Releases, access and payroll rates always wait for a person.")],
         now=("Where it is today", "OnPoint Nexus is a client itself, and two more organisations are onboarded. We keep adding to it."),
         fin=("Have a product in mind?", "Bring us the idea. We'll show you how an agent team would build it."),
         title="People OS case study | HR and payroll built with AI agents | OnPoint Nexus", desc="How OnPoint Nexus took People OS, an HR and payroll product for India, from requirement to working system with a team of 13 AI agents led by engineers."),
]


def study(s):
    reset()
    copy = f'''<span class="label rv"><a href="/work" style="text-decoration:none">Work</a> · {s["label"]}</span>
<h1 class="h1 rv" style="font-size:clamp(38px,4.4vw,60px)">{s["h1"]}</h1>
<p class="lead rv">{s["intro"]}</p>
<div class="row rv"><a class="btn" href="{BOOK}" data-ev="cta_book">Book a strategy session {ARROW}</a></div>'''
    vis = f'<img class="pimg rv" src="{PH}case-{s["slug"]}.svg" alt="Illustration with made-up data: {s["title"].split(" |")[0].replace(" case study", "")}" width="800" height="500">'
    facts = '<div class="counters three">' + "".join(f'<div class="counter rv"><b>{n}</b><span>{d}</span></div>' for n, d in s["facts"]) + "</div>"
    steps = '<div class="steps rv">' + "".join(f'<div class="step{" p" if k == "p" else ""}"><span class="mk {k}"></span><span><b>{t}</b><small>{d}</small></span></div>' for k, t, d in s["steps"]) + "</div>"
    feats = '<div class="g3">' + "".join(f'<div class="rv" style="display:flex;flex-direction:column;gap:8px;padding-top:18px;border-top:1px solid var(--ink)"><b style="font-size:18px;font-weight:500;color:var(--ink)">{t}</b><span style="font-size:15px">{d}</span></div>' for t, d in s["feats"]) + "</div>"
    cols = '<div class="g3">' + "".join(f'<div class="rv" style="display:flex;flex-direction:column;gap:10px"><span class="small muted">{k}</span><h3 class="h3">{t}</h3><p>{d}</p></div>' for k, t, d in s["cols"]) + "</div>"
    body = (hero(copy, vis, sub=True) +
            tsec("The idea", head(*s["idea"]) + facts, rail="The idea", dark=True) +
            tsec("How we built it", head(s["stitle"]) + steps, rail=s["rail"], alt=True) +
            tsec("What it does", head(s["ftitle"], s["fsub"]) + feats, rail="What it does") +
            tsec("Why it works", head(s["ctitle"]) + cols, rail="Why it works", alt=True) +
            tsec("Today", head(*s["now"]) + f'<div class="row rv"><a class="btn ghost" href="/services/agentic-development">Agentic development {ARROW}</a><a class="tlink" href="/work">All case studies {ARROW}</a></div>', rail="Today") +
            finale(h=s["fin"][0], sub=s["fin"][1]))
    write(f"work/{s['slug']}/index.html", page(f"/work/{s['slug']}", s["title"], s["desc"], body, cur="/work"))


# The bid page shows how agents hand work on, so it has its own layout. Keep it general: any business, any kind of bid.
def bid():
    reset()
    copy = f'''<span class="label rv"><a href="/work" style="text-decoration:none">Work</a> · Workflow automation · Working prototype</span>
<h1 class="h1 rv" style="font-size:clamp(38px,4.4vw,60px)">From a tender to a bid that's ready to approve.</h1>
<p class="lead rv">A good bid takes your best people away from their real work for days. We designed a team of AI agents that does the reading, research and paperwork, and leaves the judgement to your experts.</p>
<div class="row rv"><a class="btn" href="{BOOK}" data-ev="cta_book">Book a strategy session {ARROW}</a><a class="tlink" href="#flow">See how it works {ARROW}</a></div>'''
    vis = f'<img class="pimg rv" src="{PH}case-bid-process-automation.svg" alt="Illustration: AI agents read a tender and prepare a draft bid, and people decide" width="800" height="500">'
    phase = lambda t, how, ags: f'<li class="rv"><div class="ph"><div class="pt"><b>{t}</b><span>{how}</span></div><div class="ag">' + "".join(f'<div class="a"><b>{n}</b>{d}<small>Hands on: {h}</small></div>' for n, d, h in ags) + "</div></div></li>"
    you = lambda t, d: f'<li class="rv"><div class="you"><span class="mk p"></span><span><b>{t}</b><small>{d}</small></span></div></li>'
    flow = ('<ol class="orc">' +
            phase("Understand the tender", "One after another", [("Intake agent", "Collects every file and sorts it.", "one complete set"), ("Reading agent", "Finds each requirement, date and gap.", "a checklist with page numbers"), ("Research agent", "Looks up the closest past bids and how they ended.", "a one-page brief")]) +
            you("You decide: do we bid?", "Before anyone spends a day on it") +
            phase("Shape the offer", "At the same time", [("Facts agent", "Fills the gaps from your records and public data.", "facts, each with its source"), ("Solution agent", "Drafts what to offer, using your rules and past work.", "a proposed solution")]) +
            you("Your expert decides: is this the right offer?", "The agents wait here") +
            phase("Price it and test it", "Each checks the one before", [("Quantities agent", "Lists what the job needs.", "a full list of items"), ("Pricing agent", "Applies your rates, and flags any that are old or missing.", "a draft price"), ("Risk agent", "Reads the terms and every assumption made so far.", "risks, with a suggested answer")]) +
            phase("Build the bid pack", "From everything above", [("Document agent", "Writes and fills in each document in the customer's format.", "one pack, ready to review")]) +
            you("You decide: price and final sign-off", "Nothing is sent without this") +
            phase("Learn from the result", "After every bid", [("Memory agent", "Files the bid, the result and the reason.", "a better start for the next one")]) + "</ol>")
    srcs = [("The tender itself", "Requirements, dates and what's missing."), ("Your past bids", "What you offered, at what price, and whether you won."), ("Your rules and standards", "What you always do, and what you never accept."),
            ("Your price records", "Current rates, with old ones flagged."), ("Supplier quotes", "For anything your records don't cover."), ("Public data", "Background facts that the tender leaves out.")]
    rows = [("Furniture, 9 schools", "Won", 88, "Delivery was priced per school"), ("Furniture, 6 offices", "Lost", 74, "Cabinets were priced too high"), ("Lab benches, 3 colleges", "Didn't bid", 61, "The dates were too tight")]
    match = ('<div class="match rv"><div class="q"><span>Research agent</span><span>Example, made-up data</span></div><b>New tender: furniture for 14 schools</b>' +
             "".join(f'<div class="r"><div><b>{n}</b><span>{o}</span></div><small>{m}% alike. {w}.</small><div class="bar"><i style="width:{m}%"></i></div></div>' for n, o, m, w in rows) +
             "<p>Suggestion: price delivery per school again, and get a new quote for cabinets before pricing.</p></div>")
    tile = lambda t, d: f'<div class="rv" style="display:flex;flex-direction:column;gap:8px;padding-top:18px;border-top:1px solid var(--ink)"><b style="font-size:18px;font-weight:500;color:var(--ink)">{t}</b><span style="font-size:15px">{d}</span></div>'
    docs = [("Answer to every requirement", "Met, partly met or needs a question, line by line."), ("The proposal", "What you offer, how you'd do it and by when."), ("Quantities and price sheets", "In the customer's own format."),
            ("Questions for the customer", "Drafted early, while there's still time to ask."), ("Exceptions and terms", "What you'd change in the contract, and why."), ("Assumptions list", "Everything an agent had to assume, in one place.")]
    ba = lambda rs, on: "".join(f'<div class="ba{" on" if on else ""}"><i class="{"p" if on == 2 else ""}"></i>{t}</div>' for t in rs)
    hours = ('''<div class="g2 rv" style="gap:64px"><div><span class="small muted">AI agents take over</span>''' + ba(["Reading every page, and reading it again when it changes", "Searching old folders for a similar job", "Counting, copying and filling in forms", "Chasing missing rates", "Checking the pack against the requirements"], 1) +
             '''</div><div><span class="small muted">Your experts keep</span>''' + ba(["Whether the job is worth bidding for", "The solution, and what makes it better", "The unusual cases that no rule covers", "The price and the margin", "The customer relationship"], 2) + "</div></div>")
    hard = [("What if the tender changes?", "The requirements are checked again, so a late change doesn't slip through."), ("What if a fact is missing?", "The agent uses the closest record it has, says so, and adds it to the assumptions."), ("What if an agent gets it wrong?", "Your expert flags it with a note, and the agent redoes that step."),
            ("What if the same mistake returns?", "Repeated corrections become a suggested rule. A person approves it."), ("Can AI get the sums wrong?", "AI reads and drafts. Set rules and ordinary code do the calculating."), ("Where did this number come from?", "Every figure links to a page, a rule, a past bid or a person.")]
    body = (hero(copy, vis, sub=True) +
            tsec("How agents work together", head("Ten agents. Three decisions that stay with people.", "Each agent has one job, and passes on something the next one can check.") + flow, rail="How it works", sid="flow", alt=True) +
            tsec("Research", head("It learns from every bid you've made.", "Most of the answer is already in your own files. The agents find it before they write a word.") + '<div class="src"><dl class="rv">' + "".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in srcs) + f"</dl>{match}</div>", rail="Research") +
            tsec("The bid pack", head("Every document, built from the same facts.", "Nobody copies numbers from one file to another.") + '<div class="g3">' + "".join(tile(*x) for x in docs) + "</div>", rail="The bid pack", alt=True) +
            tsec("Your experts' time", head("Where the hours go.", "We haven't measured the saving yet, so we won't quote a number. This is the work that moves.") + hours, rail="Expert time", dark=True) +
            tsec("The hard questions", head("What we planned for.") + '<div class="g3">' + "".join(tile(*x) for x in hard) + "</div>", rail="Hard questions") +
            tsec("Today", head("Where it is today", "The flow above is our design for any kind of bid. Our working prototype follows the same approach with sample bids, from the first read to the final sign-off. A test on real work comes next, so we don't claim results yet.") + f'<div class="row rv"><a class="btn ghost" href="/services/ai-automation">Automation workflows {ARROW}</a><a class="tlink" href="/work">All case studies {ARROW}</a></div>', rail="Today", alt=True) +
            finale(h="Which work takes your experts' time?", sub="It doesn't have to be bids. Show us the process, and we'll show you how we'd break it down."))
    write("work/bid-process-automation/index.html", page("/work/bid-process-automation", "Bid process automation with AI agents | Case study | OnPoint Nexus", "How OnPoint Nexus designed bid process automation: ten AI agents read, research, price and prepare a bid, and three decisions stay with people.", body, cur="/work"))


# ======================================================================= ABOUT
def about():
    reset()
    copy = f'''<span class="label rv">About</span><h1 class="h1 rv">We connect people, tools and AI.</h1>
<p class="lead rv">OnPoint Nexus helps businesses put AI to work: saving time, cutting costs and giving their teams more room to do their best work. We run our own company the same way.</p>
<div class="row rv"><a class="btn" href="{BOOK}" data-ev="cta_book">Talk to our founder {ARROW}</a><a class="tlink" href="/careers">Careers {ARROW}</a></div>'''
    vis = '<div class="rv" style="border-radius:28px;overflow:hidden;aspect-ratio:4/5;max-width:440px;margin-left:auto;background:var(--alt)"><img src="/images/founder/vikas-portrait.webp" alt="Vikas Sawant, Founder and CEO of OnPoint Nexus" style="width:100%;height:100%;object-fit:cover"></div>'
    story = f'''<div class="g2" style="gap:64px;align-items:start"><blockquote class="rv" style="margin:0;font:500 clamp(26px,2.8vw,36px)/1.3 var(--h);letter-spacing:-.025em;color:var(--ink)">“Clients don't need more people managing projects. They need engineers who own the outcome, and now, AI that does the busywork.”<footer style="margin-top:20px;font:400 16px var(--b);color:var(--body)"><b style="font-weight:500;color:var(--ink)">Vikas Sawant</b> · Founder &amp; CEO</footer></blockquote>
<div class="rv" style="display:flex;flex-direction:column;gap:18px"><p>Vikas has spent more than 18 years building software, moving from mobile apps to web platforms, products and architecture before founding OnPoint Nexus in 2021.</p>
<p>The company began as OnPoint Software Services and has grown into a team of 35+ engineers, designers and AI specialists, shipping more than 130 systems for clients in the USA, Europe and India.</p>
<p>Today we build with AI agents ourselves: our own HR and payroll platform is being built by a 13-agent team led by our engineers. Everything we recommend to clients, we use first.</p></div></div>'''
    values = [("Own the outcome", "We measure ourselves by what works in your business, not by hours or tickets."), ("People stay in charge", "AI does the busywork; people make the decisions."),
              ("Plain language", "No jargon. If we can't explain it simply, we haven't understood it."), ("Use it first", "We run our own company on everything we sell.")]
    offices = [("Dallas", "Texas, USA"), ("Pointe-Claire", "Quebec, Canada"), ("Mumbai", "India"), ("Pune", "India"), ("Kolhapur", "India")]
    body = (hero(copy, vis, sub=True) +
            tsec("Our story", head("Built by engineers, for business owners.") + story, rail="Our story") +
            tsec("What we believe", head("Four things we hold to.") + '<div class="g4">' + "".join(f'<div class="rv" style="display:flex;flex-direction:column;gap:8px;padding-top:18px;border-top:1px solid var(--ink)"><b style="font-size:18px;font-weight:500;color:var(--ink)">{t}</b><span style="font-size:15px">{d}</span></div>' for t, d in values) + "</div>", rail="Values", alt=True) +
            tsec("Our team", head("35+ people across two continents.", "Engineering, mobile, QA, design and AI specialists, working with AI agents every day.") +
                 '<div class="g2"><img class="rv" src="/images/careers/team-anniversary-1200.webp" alt="The OnPoint Nexus team" loading="lazy" style="border-radius:24px;aspect-ratio:4/3;object-fit:cover;width:100%"><img class="rv" src="/images/careers/team-laptop-1200.webp" alt="OnPoint Nexus engineers at work" loading="lazy" style="border-radius:24px;aspect-ratio:4/3;object-fit:cover;width:100%"></div>' +
                 '<div class="g5">' + "".join(f'<div class="rv" style="padding-top:16px;border-top:1px solid var(--line)"><b style="display:block;font-weight:500;color:var(--ink)">{c}</b><span class="small">{r}</span></div>' for c, r in offices) + "</div>", rail="Team") +
            proof_block_("Trusted by teams like these.", rail="Clients", rid="cr-about") +
            finale(h="Let's grow together.", sub="Book a 30-minute call with our founder. Bring one process or one project."))
    write("about/index.html", page("/about", "About | OnPoint Nexus", "OnPoint Nexus connects people, tools and AI. Founded in 2021 by Vikas Sawant, 35+ people, 130+ systems shipped.", body, cur="/about"))


# ======================================================================= BOOK
def book():
    reset()
    expect = [("30 minutes with our founder", "A real conversation, not a sales script."), ("One process or one project", "We focus on the task that costs you the most time."), ("A clear next step", "If it's a fit, we send a written proposal with scope and cost.")]
    body = f'''<section class="t" data-rail="Book"><div class="t-line" aria-hidden="true"><i></i></div><div class="t-node" aria-hidden="true"></div><div class="t-branch" aria-hidden="true"><i></i></div>
<div class="wrap"><div class="stack"><span class="label">Book a strategy session</span>
<div class="t-head" style="margin-top:-28px"><h1 class="h1" style="font-size:clamp(40px,5vw,68px)">Let's find your first point.</h1><p class="lead">Pick a time that suits you. We'll look at where AI can save your team the most time, and what it would take.</p></div>
<div class="g3">{"".join(f'<div style="display:flex;flex-direction:column;gap:6px;padding-top:16px;border-top:1px solid var(--line)"><b style="font-weight:500;color:var(--ink)">{t}</b><span class="small" style="font-size:15px">{d}</span></div>' for t, d in expect)}</div>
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
<div class="t-head" style="margin-top:-28px"><h1 class="h1" style="font-size:clamp(40px,5vw,68px)">How ready is your business for AI?</h1><p class="lead">Eight quick questions, about two minutes. You'll get a score and a suggested first step. No email needed to see it.</p></div>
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
    body = f'''<section class="fin" style="padding-top:200px"><svg class="sweep" viewBox="0 0 1440 200" preserveAspectRatio="none" aria-hidden="true"><path d="M64 0 C 64 120, 720 40, 720 150" stroke="#8FD6E6" stroke-width="1.5" fill="none" stroke-dasharray="4 6" vector-effect="non-scaling-stroke"/></svg>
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
    scaleos(); how_we_work(); security(); work()
    for s in STUDIES:
        study(s)
    bid()
    about(); book(); readiness(); notfound(); sitemap()
    print("built")
