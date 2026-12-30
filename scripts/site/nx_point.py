"""Point, the assistant on the site: markup, styles, script and the prepared answers.
Every answer matches the site's own pages. OnPoint takes on any industry; the case studies are examples, never limits. Keep them in step when a page changes."""
import json

BOOK = "/book"
MAIL = "mailto:hello@onpointnexus.com"

# k: patterns (weight, regex) · a: answer · l: links · n: follow-up questions
KB = [
    dict(id="services", k=[(2, r"\bservices?\b"), (2, r"what (do|can) (you|onpoint|u)\b.*\b(do|offer|build|make|help|automate)"), (1, r"\boffer\b|\bhelp me\b")],
         a="We build software with AI agents, set up agent teams, automate workflows, and create AI assistants and voice agents. We do this for any industry, and we start by learning how your work is done.",
         l=[("All our services", "/services")], n=["What can you automate?", "What have you built?", "How does a project start?"]),
    dict(id="dev", k=[(3, r"agentic dev"), (2, r"\b(build|develop|make|create)\b.*\b(software|platform|saas|product|system|website)\b"), (2, r"\bsoftware\b|\bsaas\b|\bmvp\b"), (1, r"\bcoding\b|\bdevelopment\b")],
         a="Our engineers lead a team of AI agents that plan, write, test and review code, for any field or idea. An engineer approves every release. We build our own platforms this way.",
         l=[("Agentic Development", "/services/agentic-development")], n=["Do we own the code?", "What does it cost?", "What have you built?"]),
    dict(id="setup", k=[(3, r"agentic setup|boot ?camp|cohort"), (3, r"\b(own|my|our)\b.*\bagent team\b"), (2, r"\b(train|teach|set ?up)\b.*\b(team|agents?|developers?)\b")],
         a="In the Agent Team Bootcamp you set up an AI agent team in your own repository, with the rules, tests and guardrails we use ourselves. Cohorts are small, so book a call and we'll tell you the next dates.",
         l=[("Agent Team Bootcamp", "/services/agent-bootcamp"), ("Book a call", BOOK)], n=["What is agentic development?", "What does it cost?"]),
    dict(id="auto", k=[(3, r"automat|workflow"), (2, r"\b(follow.?ups?|reminders?|data entry|paperwork|invoices?|enquir|inquir|leads?|repetitive|routine)\b")],
         a="Any workflow, in any industry. If your team can show us how the work is done, we can train AI agents on it and build the workflow around your tools. Many teams start with enquiries, quotes or reports, but yours can be something else entirely.",
         l=[("AI Automation & Workflows", "/services/ai-automation")], n=["Do you work in my industry?", "Which task should we start with?", "Is our data safe?"]),
    dict(id="first", k=[(4, r"\b(which|what)\b.*\b(first|start with)\b"), (3, r"where (do|should) (we|i) (start|begin)")],
         a="Start with work that happens often, follows the same steps and takes real time. We list those tasks with you and pick the one with the biggest payoff.",
         l=[("Take the AI readiness check", "/ai-readiness"), ("Book a call", BOOK)], n=["How does a project start?", "What does it cost?"]),
    dict(id="voice", k=[(3, r"\bvoice\b|\bphone\b|\bcalls\b|receptionist|front desk"), (2, r"\b(clinic|patient|healthcare|doctor|dental|hospital)s?\b"), (1, r"answer.*\bcall")],
         a="A voice agent answers when your front desk is busy or closed, books and moves visits, and says that it's AI. Healthcare is our focus, where clinical questions always go to your staff, and we can train one for any business that takes calls.",
         l=[("Healthcare Voice Agents", "/services/voice-agents")], n=["Can I hear a voice agent?", "What about HIPAA?", "What does it cost?"]),
    dict(id="hear", k=[(5, r"\b(hear|listen|demo|sample|try)\b.*\b(it|voice|agent|call|bot)\b"), (4, r"\bdemo\b"), (6, r"talk to (it|a voice|the voice|your (voice|ai)|an ai)\b")],
         a="Yes, you can talk to one now. Our live demo takes about two minutes. It asks for your name and phone number, and sends you a code first.",
         l=[("Try the live demo", "https://ai.onpointnexus.com/"), ("Book a call", BOOK)], n=["How do voice agents work?", "What about HIPAA?"]),
    dict(id="assist", k=[(3, r"\bassistants?\b|chat ?bots?"), (2, r"\bwhatsapp\b|customer (support|service|questions)")],
         a="We build assistants that answer questions, book appointments, prepare documents and follow up. They use only your approved information and hand over to a person when unsure.",
         l=[("AI Assistants & Agents", "/services/ai-agents")], n=["Which tools do you work with?", "Is our data safe?"]),
    dict(id="tools", k=[(3, r"integrat|\bconnect\b"), (3, r"\btools?\b|\bcrm\b|\bzoho\b|\btally\b|quickbooks|gmail|google workspace|microsoft|office 365|\bslack\b|hubspot|salesforce"), (3, r"replace.*(software|tools?|systems?)")],
         a="We work with the tools you already use, such as Google Workspace, Microsoft 365, WhatsApp, your CRM, Zoho, Tally and QuickBooks. If yours isn't here, we'll look at how to connect it. You don't need to replace your software.",
         l=[("AI Integration", "/services/ai-integration")], n=["What can you automate?", "Is our data safe?"]),
    dict(id="dash", k=[(3, r"dash ?boards?|analytics|\breports?\b|\breporting\b|\bkpis?\b")],
         a="We bring the numbers from your tools into one dashboard that updates itself, with AI summaries of what changed and what needs attention.",
         l=[("Data & Dashboards", "/services/data-dashboards")], n=["What can you automate?", "What does it cost?"]),
    dict(id="apps", k=[(3, r"\bapps?\b|\bmobile\b|\bios\b|android|web platform"), (2, r"\bcustom\b"), (4, r"take over|existing app")],
         a="We design and build web platforms, SaaS products and mobile apps. We can also take over an existing app: we review the code first, then improve it step by step.",
         l=[("Custom Software & Mobile Apps", "/services/custom-software")], n=["Do we own the code?", "What does it cost?"]),
    dict(id="own", k=[(5, r"\bown\b.*\bcode\b|\bcode\b.*\bown|\bip\b|intellectual property|source code")],
         a="Yes. You own everything we build for you, and we hand over the code and documentation.",
         l=[("Custom Software & Mobile Apps", "/services/custom-software")], n=["What does it cost?", "How does a project start?"]),
    dict(id="staff", k=[(3, r"\b(dedicated|hire|outsourc\w*|staff aug\w*)\b"), (2, r"\b(engineers?|developers?)\b"), (3, r"time ?zones?")],
         a="Our engineers can join your team, work in your tools and overlap with your working day. You interview and choose who joins.",
         l=[("Dedicated Engineers", "/services/dedicated-engineers")], n=["What does it cost?", "How does a project start?"]),
    dict(id="price", k=[(5, r"\b(price|prices|pricing|cost|costs|charge|charges|fee|fees|rate|rates|budget|quote|expensive|cheap|how much)\b")],
         a="It depends on what we build. After a strategy session we send a written proposal with a fixed scope, so you know the cost before anything starts.",
         l=[("Book a strategy session", BOOK)], n=["How does a project start?", "What happens on the call?"]),
    dict(id="how", k=[(4, r"how (does|do|would|will|can) (a |the |it|this|we|you|your|our|my)?.*\b(project|process|start|begin|work together)\b|how (does|do) (it|this|you) work"), (3, r"\bprocess\b|\bsteps?\b|get(ting)? started")],
         a="Three steps. Audit: we find the first thing to fix. Build: we run one real piece of work through AI. Evolve: we add the next one. You approve each step before we move on.",
         l=[("How we work", "/how-we-work"), ("Book a call", BOOK)], n=["What happens on the call?", "What does it cost?"]),
    dict(id="call", k=[(4, r"\b(book|schedule|arrange)\b.*\b(call|meeting|session|time)\b"), (4, r"strategy session|happens? (on|in) (the|a) call"), (3, r"\b(talk|speak|meet|meeting)\b"), (2, r"\bbook\b|\bcalendar\b")],
         a="It's 30 minutes with our founder. We look at the task that costs you the most time. If it's a fit, we send a written proposal with scope and cost.",
         l=[("Pick a time", BOOK)], n=["What does it cost?", "How does a project start?"]),
    dict(id="safe", k=[(4, r"\b(safe|safety|secure|security|privacy|private|gdpr|dpdp|confidential)\b"), (2, r"\bdata\b"), (2, r"\blogs?\b")],
         a="Before we build, we agree with you in writing what data the AI may use, where it runs, what is logged and which rules apply, such as HIPAA, GDPR or India's DPDP Act.",
         l=[("Data & security", "/security")], n=["Will our data train AI models?", "Can it run on our own servers?"]),
    dict(id="hipaa", k=[(6, r"hipaa")],
         a="Before any patient information is used, we agree with you in writing which rules apply, which tools may handle it and what is recorded.",
         l=[("Data & security", "/security")], n=["How do voice agents work?", "Will our data train AI models?"]),
    dict(id="train", k=[(6, r"\btrain\w*\b.*\b(ai|models?|data)\b.*|\bdata\b.*\btrain")],
         a="We choose AI services and settings with you, and use the options that keep your data out of model training where the provider offers them.",
         l=[("Data & security", "/security")], n=["Can it run on our own servers?", "Who approves what the AI does?"]),
    dict(id="where", k=[(5, r"\b(own|private|on.?prem\w*|our|my)\b.*\b(servers?|cloud|network|hardware)\b"), (3, r"\baws\b|\bazure\b|google cloud|\bhosting\b|\bhosted\b")],
         a="Yes. It can run in your own AWS, Google Cloud or Azure account, or on your own servers. Where needed, we use private AI models that never leave your network.",
         l=[("How we work", "/how-we-work")], n=["Is our data safe?", "What does it cost?"]),
    dict(id="approve", k=[(5, r"\b(approve|approves|approval|in control|in charge|mistakes?|goes wrong|go wrong|wrong)\b")],
         a="A person on your team approves anything that involves money, records, customers or releases. We set up logs, so you can see what happened and when.",
         l=[("How we work", "/how-we-work")], n=["Is our data safe?", "Will AI replace my people?"]),
    dict(id="replace", k=[(5, r"replace.*(people|staff|team|jobs?|employees|humans?|us|me)\b|\b(lose|losing)\b.*\bjobs?\b")],
         a="No. AI takes the repetitive work, and a person approves anything important.",
         l=[("How we work", "/how-we-work")], n=["Who approves what the AI does?", "What can you automate?"]),
    dict(id="work", k=[(3, r"case stud|portfolio|\bexamples?\b|\bprojects\b|\bclients?\b|\bcustomers\b.*\bhave you|references?"), (4, r"\bhave you (built|made|done)|you('ve| have) built|past work|your work"), (2, r"\bexperience\b")],
         a="We've shipped more than 130 systems since 2021. Two recent ones: People OS, our own HR and payroll product built with AI agents, and a working prototype that takes a bid from tender to ready to approve. They're examples, not limits.",
         l=[("See our work", "/work")], n=["Do you work in my industry?", "Tell me about People OS", "Tell me about bid automation"]),
    dict(id="pos", k=[(6, r"people ?os"), (4, r"\bhr\b|\bhrms\b|payroll")],
         a="People OS is our own HR and payroll product for companies in India. A team of AI agents, led by our engineers, took it from a written requirement to a working system.",
         l=[("Read the case study", "/work/people-os")], n=["Tell me about bid automation", "What is agentic development?"]),
    dict(id="bid", k=[(6, r"\bbids?\b|\btenders?\b|\brfqs?\b|\brfps?\b")],
         a="It's a working prototype. Ten AI agents do the reading, research and paperwork for a bid, and three decisions stay with your people. The same way of working can be shaped to other work.",
         l=[("Read the case study", "/work/bid-process-automation")], n=["Tell me about People OS", "What does it cost?"]),
    dict(id="products", k=[(5, r"\bproducts?\b"), (6, r"dine ?point|pulse ?work|\bpulse\b|ad ?point")],
         a="Our own products are People OS for HR and payroll, DinePoint, an AI menu for restaurants, and PulseWork OS, one workspace for a team's day. AdPoint, for advertising, is on its way.",
         l=[("See our products", "/products")], n=["Tell me about People OS", "What have you built?"]),
    dict(id="exp", k=[(9, r"\b(have|had|did) you (ever )?(work\w*|built|done|made|help\w*)\b.*\b(in|for|with|a|an)\b|\b(experience|expertise|expert|experts|specialis\w*|specializ\w*)\b.*\b(in|with)\b")],
         a="Our Work page shows what we've built so far. If your field isn't there, that's no limit: we learn how your work is done, train AI agents on it and build what you need.",
         l=[("See our work", "/work"), ("Tell us about your work", BOOK)], n=["What can you automate?", "How does a project start?", "What does it cost?"]),
    dict(id="industry", k=[(4, r"\b(industry|industries|domains?|sectors?|niche|vertical|line of (work|business))\b"), (4, r"\b(work|working) (in|for)\b"), (4, r"\b(i|we) (run|own|manage|make|sell|am a|are a)\b|\bi'm a\b|\bwe're a\b"), (1, r"\b(my|our|any|every|other) (kind of |type of )?(business|company|firm|field|shop|store|factory)\b"),
                          (2, r"\b(logistics|transport|shipping|retail|e-?commerce|legal|law|lawyers?|accounting|accountants?|finance|banking|insurance|construction|builders?|architects?|education|schools?|colleges?|coaching|hospitality|hotels?|resorts?|restaurants?|farming|farms?|agriculture|travel|tourism|energy|solar|textiles?|garments?|fashion|pharma|pharmacy|ngo|non-?profits?|government|automotive|media|advertising|marketing|salons?|gyms?|fitness|shops?|stores?|factory|factories|manufacturing|warehouses?|real estate|property|telecom|mining|jewell?ery|bakery|food|events?|recruitment|sports|gaming|music)\b")],
         a="Yes. We build AI agents and automated workflows for any industry. We start by learning how your work is done, then train the agents on it. Our case studies are examples, not limits, and if your field is new to us, we'll tell you.",
         l=[("Tell us about your work", BOOK)], n=["What can you automate?", "How does a project start?", "What does it cost?"]),
    dict(id="scale", k=[(6, r"scale ?os")],
         a="ScaleOS is how we put AI to work across a business: your tools connected, routine work automated, live numbers for leaders and assistants for every team. You start with the part that matters most.",
         l=[("ScaleOS", "/scaleos")], n=["What can you automate?", "What does it cost?"]),
    dict(id="where_are", k=[(4, r"\b(where|which (city|country))\b.*\b(you|based|located|office|onpoint)\b"), (4, r"\boffices?\b|\blocation\b|\baddress\b")],
         a="We have offices in Dallas, Pointe-Claire, Mumbai, Pune and Kolhapur.",
         l=[("About us", "/about")], n=["Who runs OnPoint?", "How do I contact you?"]),
    dict(id="who", k=[(4, r"\bfounder\b|\bceo\b|\bvikas\b|who (runs|owns|started|leads|is behind)"), (5, r"how many (people|employees|engineers)|about (you|onpoint|the company)|who are you\b.*(company|onpoint)|how big|\bteam size\b")],
         a="Vikas Sawant founded OnPoint Nexus in 2021, after building software for years himself. The team is 35+ engineers, designers and AI specialists.",
         l=[("About us", "/about"), ("Book a call with our founder", BOOK)], n=["Where are your offices?", "What have you built?"]),
    dict(id="contact", k=[(5, r"\b(contact|email|e-mail|reach|mail)\b"), (4, r"(human|person|someone|real)\b.*\b(talk|speak|chat)|(talk|speak|chat)\b.*\b(human|person|someone)")],
         a="You can email hello@onpointnexus.com, or pick a time for a call with our founder.",
         l=[("Pick a time", BOOK), ("Email us", MAIL)], n=["What happens on the call?", "Where are your offices?"]),
    dict(id="jobs", k=[(6, r"\bwork (for|at) you\b"), (5, r"\b(career|careers|vacanc\w*|internship|hiring|job openings?|apply)\b"), (3, r"\bjobs?\b")],
         a="Our open roles are on the careers page.",
         l=[("Careers", "/careers")], n=["Who runs OnPoint?"]),
    dict(id="ready", k=[(5, r"\bready\b|readiness|\bquiz\b")],
         a="Take the AI readiness check. It's eight quick questions, about two minutes, and you'll get a score and a suggested first step.",
         l=[("Start the check", "/ai-readiness")], n=["Which task should we start with?", "How does a project start?"]),
    dict(id="bot", k=[(6, r"\bare you (a |an )?(real|human|person|robot|bot|ai|machine)|who (is|are) (point|you)\b|what are you\b|chatgpt|your name")],
         a="I'm Point, OnPoint's AI assistant. I'm not a person. I answer from prepared text taken from this site, and I can point you to a real person.",
         l=[("Book a call", BOOK)], n=["What can you automate?", "Who runs OnPoint?"]),
    dict(id="hi", k=[(1, r"^\s*(hi|hello|hey|namaste|good (morning|afternoon|evening))\b")],
         a="Hello! What would you like to know?", l=[], n=["What can you automate?", "How does a project start?", "What does it cost?"]),
    dict(id="thanks", k=[(3, r"\b(thanks|thank you|thank u|great|perfect)\b")],
         a="You're welcome. If you'd like to go further, a call with our founder is the best next step.", l=[("Pick a time", BOOK)], n=[]),
]
# asked often, but the site has no answer: say so rather than give a near match
KB.append(dict(id="unknown", k=[(9, r"how (long|soon|fast|quickly)|\btimeline\b|\bdeadline\b|\bdiscounts?\b|\brefunds?\b|\bguarantees?\b|\bemergency\b|free trial")], a="I don't have an answer to that, and I'd rather not guess. Our team can answer it on a call or by email.", l=[("Pick a time", BOOK), ("Email us", MAIL)], n=["What does it cost?", "How does a project start?"]))
MISS = dict(a="I don't have a prepared answer for that. If it's something you'd like built or automated, we'd like to hear about it: we take on work in any industry, and we start by learning how yours works.",
            l=[("Pick a time", BOOK), ("Email us", MAIL)], n=["What can you automate?", "Do you work in my industry?", "What does it cost?"])
START = ["What can you automate?", "Do you work in my industry?", "What have you built?", "Is our data safe?", "What does it cost?"]

EYES = '<span class="eyes" aria-hidden="true"><i></i><i></i></span>'


def head_img(cls=""):
    return f'<span class="bot-h {cls}" aria-hidden="true"><img src="/images/home/point-head.webp" alt="" width="200" height="220" loading="lazy">{EYES}</span>'


def body_img():
    return f'<img src="/images/home/point.webp" alt="" width="640" height="760" loading="lazy">{EYES}'


def ask_block():
    chips = "".join(f'<button type="button" data-q="{q}">{q}</button>' for q in START)
    return f'''<div class="ask rv" data-js hidden><form data-ask><label class="vh" for="ask-q">Ask Point a question</label><input id="ask-q" name="q" type="text" maxlength="200" autocomplete="off" placeholder="Ask Point a question"><button class="btn" type="submit">Ask</button></form><div class="qs">{chips}</div></div>'''


def widget():
    """The floating button and the chat. Both stay hidden until the script runs."""
    return f'''<button class="pt-btn" id="pt-btn" type="button" aria-label="Ask Point" aria-haspopup="dialog" aria-expanded="false" aria-controls="pt" data-ev="point_open" hidden>{head_img()}<span>Ask Point</span></button>
<section class="pt" id="pt" role="dialog" aria-labelledby="pt-t" hidden>
<div class="pt-top">{head_img("sm")}<div><b id="pt-t">Point</b><small>AI assistant, not a person</small></div><button type="button" class="pt-x" aria-label="Close the chat"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"/></svg></button></div>
<div class="pt-log" role="log" aria-live="polite" aria-label="Chat with Point" tabindex="0"></div>
<form class="pt-form"><label class="vh" for="pt-q">Your question</label><input id="pt-q" name="q" type="text" maxlength="200" autocomplete="off" placeholder="Type your question"><button type="submit" aria-label="Send"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg></button></form>
<p class="pt-note">These answers are prepared, and nothing you type leaves this page.</p>
</section>'''


CSS = r"""
/* Point, the assistant */
.vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
[hidden]{display:none!important}
.fin{padding:150px 0 110px;background:linear-gradient(#fff,#EDF6F9)}
.fin svg.sweep{height:150px}
.fin .big{font-size:clamp(34px,4.6vw,62px);width:100%;text-wrap:balance}
.fin .wrap{gap:22px}
.bot{position:relative;display:block;width:250px;margin:-14px 0 0;padding:0;border:0;background:none;cursor:pointer;color:inherit;font:inherit;transform:translateX(-7.8%)}
.bot::after{content:"";position:absolute;left:28%;right:28%;bottom:-20px;height:16px;border-radius:50%;background:radial-gradient(closest-side,rgba(7,28,36,.20),rgba(7,28,36,0))}
.bot .bd{display:block;position:relative;animation:bob 4.2s ease-in-out infinite}.bot img,.bot-h img{display:block;width:100%;height:auto}
.bot:hover .bd{animation-duration:1.6s}
.bot .hi{position:absolute;left:94%;top:14%;white-space:nowrap;background:#fff;border:1px solid var(--line);border-radius:18px 18px 18px 4px;padding:12px 18px;font-size:16px;color:var(--ink);box-shadow:0 14px 34px -18px rgba(7,28,36,.35)}
.bot:focus-visible,.pt-btn:focus-visible{outline:3px solid var(--accent);outline-offset:6px;border-radius:24px}
@keyframes bob{50%{transform:translateY(-9px)}}
.eyes{position:absolute;left:var(--ex);top:var(--ey);width:var(--ew);height:var(--eh);display:flex;justify-content:space-between;transform:translate(-50%,-50%);translate:var(--px,0) var(--py,0);transition:translate .18s ease-out}
.eyes i{width:27%;height:100%;border-radius:99px;background:#7FE6FA;box-shadow:0 0 10px rgba(127,230,250,.75);animation:blink 5s infinite}
.bot.talk .eyes i,.pt.busy .eyes i{animation:blink 1.1s infinite}
@keyframes blink{0%,94%,100%{transform:scaleY(1)}97%{transform:scaleY(.1)}}
.bot .eyes{--ex:54.7%;--ey:42.5%;--ew:25%;--eh:9.3%}
.bot-h{position:relative;display:block;width:56px;flex:none}.bot-h.sm{width:44px}.bot-h .eyes{--ex:50%;--ey:65.9%;--ew:32.4%;--eh:12.9%}
.ask{width:min(620px,100%)}
.ask form{display:flex;gap:8px;background:#fff;border:1px solid #CFDDE2;border-radius:999px;padding:6px 6px 6px 24px;box-shadow:0 18px 44px -26px rgba(7,28,36,.45)}
.ask form:focus-within,.pt-form:focus-within{border-color:var(--accent);box-shadow:0 0 0 3px rgba(11,117,144,.18)}
.ask input,.pt-form input{flex:1;min-width:0;border:0;background:none;font:inherit;font-size:16px;color:var(--ink);outline:0}
.ask .btn{padding:13px 26px}
.qs{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px;justify-content:center}
.qs button{font:inherit;font-size:14px;color:var(--accent);background:#fff;border:1px solid #BFDDE6;border-radius:999px;padding:9px 16px;cursor:pointer;min-height:40px}
.qs button:hover{background:#E5F5F9;border-color:var(--accent)}
.pt-btn{position:fixed;right:22px;bottom:22px;z-index:45;display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:7px 20px 7px 9px;font:inherit;font-size:15px;font-weight:500;color:var(--ink);cursor:pointer;box-shadow:0 14px 40px -14px rgba(7,28,36,.45);transition:opacity .2s,transform .2s,visibility .2s}
.pt-btn>span:last-child{white-space:nowrap}
.pt-btn:hover{transform:translateY(-3px)}
.pt-btn.away{opacity:0;visibility:hidden;transform:translateY(14px)}
.pt{position:fixed;right:22px;bottom:22px;z-index:70;width:392px;max-width:calc(100vw - 32px);height:min(620px,calc(100dvh - 110px));display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:26px;overflow:hidden;box-shadow:0 34px 90px -28px rgba(7,28,36,.55);animation:ptin .22s ease-out;text-align:left}
@keyframes ptin{from{opacity:0;transform:translateY(16px)}}
.pt-top{display:flex;align-items:center;gap:12px;padding:14px 16px;background:linear-gradient(#E9F6FA,#F6FBFC);border-bottom:1px solid var(--line)}
.pt-top b{display:block;font-weight:500;color:var(--ink);line-height:1.3}.pt-top small{font-size:13px;color:var(--muted)}
.pt-x{margin-left:auto;width:44px;height:44px;border:0;border-radius:50%;background:none;color:var(--ink);display:grid;place-items:center;cursor:pointer}.pt-x:hover{background:#DDEFF4}
.pt-log{flex:1;overflow:auto;padding:18px 16px;display:flex;flex-direction:column;gap:10px;overscroll-behavior:contain}
.pt-log p{margin:0;max-width:88%;padding:11px 15px;border-radius:18px;font-size:15px;line-height:1.5}
.pt-log .a{align-self:flex-start;background:#EFF6F8;color:var(--ink);border-bottom-left-radius:5px}
.pt-log .u{align-self:flex-end;background:var(--ink);color:#fff;border-bottom-right-radius:5px;overflow-wrap:anywhere}
.pt-log .go{display:flex;flex-wrap:wrap;gap:8px}.pt-log .go a{font-size:14px;font-weight:500;color:#fff;background:var(--accent);border-radius:999px;padding:10px 16px;text-decoration:none}.pt-log .go a:hover{background:var(--ink)}
.pt-log .qs{justify-content:flex-start;margin:2px 0 4px}
.pt-log .wait{display:flex;gap:5px;padding:15px}.pt-log .wait i{width:7px;height:7px;border-radius:50%;background:#7CA6B3;animation:bob 1s infinite}.pt-log .wait i:nth-child(2){animation-delay:.15s}.pt-log .wait i:nth-child(3){animation-delay:.3s}
.pt-form{display:flex;gap:8px;margin:0 14px;border:1px solid #CFDDE2;border-radius:999px;padding:4px 4px 4px 18px}
.pt-form button{width:44px;height:44px;flex:none;border:0;border-radius:50%;background:var(--ink);color:#fff;display:grid;place-items:center;cursor:pointer}
.pt-note{margin:0;padding:9px 20px 13px;font-size:12.5px;line-height:1.4;color:var(--muted);text-align:center}
/* footer */
.ft{border:0;background:var(--dark);color:#A9BDC5;padding:72px 0 34px}
.fin+*,.ft{position:relative}
.ftwrap{background:#EDF6F9}.ftwrap .ft{border-radius:36px 36px 0 0}
.ft .cols{grid-template-columns:1.5fr 1fr 1fr .9fr;gap:44px}
.ft b{color:#fff}.ft a:hover{color:#fff}
.ft .base{border-top-color:rgba(255,255,255,.13)}
.ft .mk2{width:168px;height:auto;margin-bottom:16px}
.ft p{max-width:330px}
.ft .ftbot{display:flex;align-items:center;gap:14px;margin-top:24px;padding:12px 20px 12px 14px;width:fit-content;max-width:100%;border:1px solid rgba(255,255,255,.18);border-radius:20px;background:rgba(255,255,255,.06);color:#A9BDC5;font:inherit;font-size:14px;text-align:left;cursor:pointer}
.ft .ftbot:hover{background:rgba(255,255,255,.12)}.ft .ftbot b{margin:0;font-size:15px}
.ft a:focus-visible,.ft button:focus-visible{outline:2px solid #7FE6FA;outline-offset:3px;border-radius:8px}
@media (max-width:760px){.fin{padding:120px 0 72px}.fin svg.sweep{height:120px}.bot{width:200px}.bot .hi{left:50%;top:auto;bottom:calc(100% - 8px);transform:translateX(-50%);display:none}.ask form{padding-left:18px}.ask .btn{padding:12px 20px}.pt-btn{right:14px;bottom:14px;padding:6px}.pt-btn>span:last-child{display:none}.pt{right:0;left:0;bottom:0;width:100%;max-width:none;height:min(640px,86dvh);border-radius:26px 26px 0 0}.ft .cols{grid-template-columns:1fr 1fr;gap:34px 24px}.ft .cols>div:first-child{grid-column:span 2}.ftwrap .ft{border-radius:28px 28px 0 0}.ft{padding:52px 0 96px}.ft a{padding:7px 0}}
@media (max-width:360px){.ft .cols{grid-template-columns:1fr}.ft .cols>div:first-child{grid-column:auto}}
"""

JS = r"""
/* Point, the assistant: prepared answers only, no network calls */
(function(){
var KB=__KB__,MISS=__MISS__,START=__START__;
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
"""


def js():
    return JS.replace("__KB__", json.dumps(KB, ensure_ascii=False)).replace("__MISS__", json.dumps(MISS, ensure_ascii=False)).replace("__START__", json.dumps(START))
