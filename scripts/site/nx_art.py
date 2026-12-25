"""Placeholder illustrations for the v6 site.

Each image is a standalone, lightly animated SVG in images/placeholders/.
Replace any file with a real photo or render of the same name and aspect ratio
(or point the page at a .jpg/.webp) when final imagery is ready.
"""
import os, math, random

INK, BODY, MUTED, LINE, ALT = "#071C24", "#3E4E56", "#5B6B73", "#E3EAED", "#F4F8F9"
NODE, THREAD, ACC, AMBER, AMTXT, DARK = "#1ABADC", "#8FD6E6", "#0B7590", "#F5A524", "#8A5300", "#071C24"
FONT = "font-family=\"Inter,Segoe UI,Helvetica,Arial,sans-serif\""


def svg(w, h, body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">'
            f'<title>{label}</title>{body}</svg>\n')


def t(x, y, s, size=14, fill=INK, weight=400, anchor="start", op=1):
    s = str(s).replace("&", "&amp;").replace("<", "&lt;")
    return f'<text x="{x}" y="{y}" {FONT} font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" opacity="{op}">{s}</text>'


def rect(x, y, w, h, r=12, fill="#fff", stroke=LINE, sw=1, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def dot(x, y, r=5, fill=NODE):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}"/>'


def diamond(x, y, s=6, fill=AMBER):
    return f'<rect x="{x-s}" y="{y-s}" width="{2*s}" height="{2*s}" fill="{fill}" transform="rotate(45 {x} {y})"/>'


def blink(begin=0, dur=4, vals="0;1;1;0", kt="0;.15;.85;1"):
    return f'<animate attributeName="opacity" values="{vals}" keyTimes="{kt}" dur="{dur}s" begin="{begin}s" repeatCount="indefinite"/>'


def traveller(path, dur=3, begin=0, r=4, fill=NODE):
    return f'<circle r="{r}" fill="{fill}"><animateMotion dur="{dur}s" begin="{begin}s" repeatCount="indefinite" path="{path}"/></circle>'


def chip(x, y, label, kind="ai", begin=0, dur=5, w=None, dark=False):
    w = w or (len(label) * 7.4 + 40)
    mark = dot(x + 18, y + 18, 4.5) if kind == "ai" else diamond(x + 18, y + 18, 5) if kind == "p" else f'<rect x="{x+13}" y="{y+13}" width="10" height="10" rx="2" fill="none" stroke="{MUTED}" stroke-width="1.5"/>'
    bg, fg, st = ("#10303C", "#fff", "rgba(255,255,255,.12)") if dark else ("#fff", INK, LINE)
    return (f'<g opacity="0">{blink(begin, dur)}<rect x="{x}" y="{y}" width="{w}" height="36" rx="18" fill="{bg}" stroke="{st}" filter="url(#sh)"/>'
            f'{mark}{t(x + 32, y + 23, label, 13, fg)}</g>')


SHADOW = '<defs><filter id="sh" x="-20%" y="-40%" width="140%" height="180%"><feDropShadow dx="0" dy="6" stdDeviation="8" flood-color="#071C24" flood-opacity=".10"/></filter></defs>'


def network_bg(w, h, seed, n=14, color="#C9DCE2", hub=None, op=.7):
    r = random.Random(seed)
    pts = [(r.randint(20, w - 20), r.randint(20, h - 20)) for _ in range(n)]
    hub = hub or (w * .5, h * .5)
    s = "".join(f'<line x1="{hub[0]:.0f}" y1="{hub[1]:.0f}" x2="{x}" y2="{y}" stroke="{color}" stroke-width="1"/>' for x, y in pts)
    s += "".join(f'<circle cx="{x}" cy="{y}" r="3.5" fill="none" stroke="{color}" stroke-width="1.2"/>' for x, y in pts)
    return f'<g opacity="{op}">{s}</g>'


# ------------------------------------------------------------------ icons (drawn at 0,0, ~48px)
ICONS = {
    "health": f'<rect x="-8" y="-24" width="16" height="48" rx="3" fill="{NODE}"/><rect x="-24" y="-8" width="48" height="16" rx="3" fill="{NODE}"/>',
    "house": f'<path d="M-26 2 L0 -22 L26 2 V26 H-26 Z" fill="none" stroke="{NODE}" stroke-width="4" stroke-linejoin="round"/><rect x="-7" y="8" width="14" height="18" fill="{NODE}"/>',
    "cap": f'<path d="M-30 -6 L0 -20 L30 -6 L0 8 Z" fill="{NODE}"/><path d="M-18 0 V14 C-10 22 10 22 18 14 V0" fill="none" stroke="{NODE}" stroke-width="4"/>',
    "doc": f'<rect x="-20" y="-26" width="40" height="52" rx="5" fill="none" stroke="{NODE}" stroke-width="4"/><path d="M-10 -10 H10 M-10 0 H10 M-10 10 H4" stroke="{NODE}" stroke-width="4" stroke-linecap="round"/>',
    "code": f'<path d="M-10 -16 L-26 0 L-10 16 M10 -16 L26 0 L10 16" fill="none" stroke="{NODE}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round"/>',
}


# ------------------------------------------------------------------ industries (600x800, 3:4)
def industry(key, title, bg, icon, rows, chips_, seed):
    W, H = 600, 800
    s = SHADOW + f'<rect width="{W}" height="{H}" fill="{bg}"/>' + network_bg(W, H, seed, 16, op=.55, hub=(300, 300))
    # tablet card
    s += rect(110, 190, 380, 470, 28, "#fff", LINE, 1, 'filter="url(#sh)"')
    s += f'<g transform="translate(170 260)">{ICONS[icon]}</g>' + t(214, 252, title, 22, INK, 500) + t(214, 278, "Today", 14, MUTED)
    for i, (label, kind) in enumerate(rows):
        y = 330 + i * 64
        s += rect(140, y, 320, 50, 12, ALT if kind != "p" else "#FFF8EC", "none" if kind != "p" else "#F3D9A6")
        s += (dot(166, y + 25, 6) if kind == "ai" else diamond(166, y + 25, 6) if kind == "p" else f'<circle cx="166" cy="{y+25}" r="6" fill="none" stroke="{MUTED}" stroke-width="1.5"/>')
        s += t(186, y + 30, label, 15, INK)
        if kind == "ai":
            s += f'<path d="M430 {y+25} l6 6 l12 -13" fill="none" stroke="{ACC}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" opacity="0">{blink(i * .7, 4.2, "0;0;1;1", "0;.3;.4;1")}</path>'
    for i, (label, kind, x, y) in enumerate(chips_):
        s += chip(x, y, label, kind, begin=1.2 + i * 1.6, dur=5)
    s += traveller("M300 300 L500 120 L560 60", 4.5, 0) + traveller("M300 300 L60 720", 5.5, 1.2)
    return svg(W, H, s, f"Illustration: AI helping a {title.lower()} team")


INDUSTRIES = [
    ("healthcare", "Clinic", "#DDEFF4", "health", [("Intake: 18 new patients", "ai"), ("Reminders sent for tomorrow", "ai"), ("3 record changes to approve", "p"), ("Dashboard updated", "ai")],
     [("Appointment booked", "ai", 330, 120), ("Approved by front desk", "p", 40, 690)], 1),
    ("real-estate", "Agency", "#E6EEF1", "house", [("New leads routed to agents", "ai"), ("Viewing times offered", "ai"), ("Offer letter to review", "p"), ("Listings synced", "ai")],
     [("Viewing confirmed", "ai", 320, 120), ("Offer approved", "p", 60, 690)], 2),
    ("education", "Campus", "#E3F1F0", "cap", [("Enrolment forms checked", "ai"), ("Student questions answered", "ai"), ("Fee waiver to approve", "p"), ("Attendance report ready", "ai")],
     [("42 questions answered", "ai", 310, 120), ("Waiver approved", "p", 60, 690)], 3),
    ("professional-services", "Practice", "#EEF1EA", "doc", [("Quotes drafted from emails", "ai"), ("Meetings scheduled", "ai"), ("Invoice batch to approve", "p"), ("Payments reconciled", "ai")],
     [("Quote sent", "ai", 360, 120), ("Invoices approved", "p", 50, 690)], 4),
    ("software-teams", "Product team", "#E1E9F1", "code", [("Spec written for sign-up", "ai"), ("Tests passed: 48 of 48", "ai"), ("Release 1.4 to review", "p"), ("Docs updated", "ai")],
     [("Pull request merged", "ai", 320, 120), ("Release approved", "p", 60, 690)], 5),
]


# ------------------------------------------------------------------ problems (720x320)
def problem(key):
    W, H = 720, 320
    s = SHADOW + f'<rect width="{W}" height="{H}" fill="{ALT}"/>'
    if key == "copy":
        for i, (x, lbl) in enumerate(((60, "Email"), (290, "Spreadsheet"), (520, "CRM"))):
            s += rect(x, 70, 150, 180, 14, "#fff", LINE, 1, 'filter="url(#sh)"') + t(x + 18, 100, lbl, 14, INK, 500)
            for k in range(4):
                s += rect(x + 18, 118 + k * 28, 114 - (k % 2) * 30, 12, 6, "#E8EEF0", "none")
        for x1, x2 in ((210, 290), (440, 520)):
            s += f'<path d="M{x1+8} 160 H{x2-8}" stroke="#B5C4CA" stroke-width="1.5" stroke-dasharray="4 5"/>'
            s += f'<g opacity="0">{blink(0 if x1 == 210 else 1.4, 2.8)}{rect(x1 + 6, 140, 60, 22, 11, "#fff", "#B5C4CA")}{t(x1 + 36, 155, "copy", 11, MUTED, 400, "middle")}</g>'
        s += t(W / 2, 290, "The same details, typed three times", 13, MUTED, 400, "middle")
    elif key == "followups":
        s += rect(270, 30, 180, 260, 26, "#fff", LINE, 1, 'filter="url(#sh)"')
        for i, (lbl, late) in enumerate((("Call back: Mrs. Rao", False), ("Reply to quote request", True), ("Send reminder", True), ("Chase invoice #214", True))):
            y = 64 + i * 52
            s += f'<g opacity="0">{blink(i * .6, 4.8, "0;1;1;1", "0;.12;.9;1")}{rect(286, y, 148, 40, 10, "#FFF8EC" if late else ALT, "#F3D9A6" if late else "none")}{t(298, y + 25, lbl, 11.5, INK)}</g>'
        s += t(530, 120, "4 waiting", 22, INK, 500) + t(530, 146, "and counting", 14, MUTED)
        s += f'<circle cx="160" cy="160" r="44" fill="none" stroke="#B5C4CA" stroke-width="2"/><path d="M160 130 V160 L182 172" stroke="{AMBER}" stroke-width="3" stroke-linecap="round" fill="none"><animateTransform attributeName="transform" type="rotate" from="0 160 160" to="360 160 160" dur="6s" repeatCount="indefinite"/></path>'
    else:  # late
        s += rect(60, 50, 380, 220, 16, "#fff", LINE, 1, 'filter="url(#sh)"') + t(84, 84, "Weekly report", 15, INK, 500) + t(84, 106, "Built on Friday night", 12, MUTED)
        for k, hh in enumerate((40, 70, 55, 90, 64, 30)):
            s += rect(90 + k * 52, 240 - hh, 30, hh, 5, "#DCE5E8", "none")
        s += f'<path d="M100 220 L150 200 L200 210 L250 180 L300 190 L350 230" stroke="{MUTED}" stroke-width="1.5" fill="none" stroke-dasharray="4 4"/>'
        s += rect(480, 90, 180, 140, 16, "#fff", LINE, 1, 'filter="url(#sh)"')
        for r_ in range(3):
            for c in range(4):
                s += rect(498 + c * 38, 130 + r_ * 30, 28, 20, 5, ALT, "none")
        s += rect(498 + 3 * 38, 130 + 2 * 30, 28, 20, 5, "#FFE9C2", "none") + t(570, 116, "Mon  Tue  Wed  Thu", 10.5, MUTED, 400, "middle")
        s += f'<g opacity="0">{blink(.5, 4)}{rect(470, 246, 200, 34, 17, "#FFF8EC", "#F3D9A6")}{diamond(490, 263, 5)}{t(504, 268, "Decision made too late", 12, AMTXT)}</g>'
    return svg(W, H, s, {"copy": "Illustration: the same details copied between email, spreadsheet and CRM", "followups": "Illustration: follow-ups piling up", "late": "Illustration: a report that arrives after the decision"}[key])


# ------------------------------------------------------------------ case placeholders (800x500)
def case(key):
    W, H = 800, 500
    if key == "clinical-trac":
        s = SHADOW + f'<rect width="{W}" height="{H}" fill="#E3F1F0"/>' + network_bg(W, H, 11, 10, op=.5)
        s += rect(120, 70, 560, 360, 18, "#fff", LINE, 1, 'filter="url(#sh)"') + t(150, 112, "Respiratory therapy · Clinical rotations", 15, INK, 500)
        for i, (n, p) in enumerate((("Airway management", .92), ("Ventilator settings", .74), ("Patient assessment", .58), ("Pulmonary function", .36))):
            y = 150 + i * 60
            s += t(150, y + 12, n, 13, BODY) + rect(150, y + 22, 500, 10, 5, ALT, "none") + f'<rect x="150" y="{y+22}" width="0" height="10" rx="5" fill="{NODE}"><animate attributeName="width" values="0;{500*p:.0f};{500*p:.0f}" keyTimes="0;.4;1" dur="5s" begin="{i*.3}s" repeatCount="indefinite"/></rect>'
        label = "Illustration: a clinical education progress dashboard"
    elif key == "ontrack-agent":
        s = SHADOW + f'<rect width="{W}" height="{H}" fill="{DARK}"/>' + network_bg(W, H, 12, 12, "#1B4555", op=.8)
        s += rect(90, 80, 380, 340, 18, "#0D2C37", "rgba(255,255,255,.1)") + t(120, 120, "Monthly revenue", 14, "#A9BEC6") + t(120, 160, "2×", 40, "#fff", 500)
        s += f'<path d="M120 380 C 200 370, 240 340, 300 320 S 400 240, 440 200" stroke="{NODE}" stroke-width="3" fill="none" stroke-dasharray="420" stroke-dashoffset="420"><animate attributeName="stroke-dashoffset" values="420;0;0" keyTimes="0;.5;1" dur="5s" repeatCount="indefinite"/></path>'
        for i, lbl in enumerate(("New lead from Zillow", "Follow-up sent", "Viewing booked")):
            s += chip(500, 130 + i * 70, lbl, "ai", begin=i * 1.1, dur=4.4, dark=True)
        label = "Illustration: a real estate SaaS dashboard with revenue rising"
    elif key == "open-houses-direct":
        s = SHADOW + f'<rect width="{W}" height="{H}" fill="#E6EEF1"/>'
        for gx in range(0, W, 40):
            s += f'<line x1="{gx}" y1="0" x2="{gx}" y2="{H}" stroke="#D5E1E5" stroke-width="1"/>'
        for gy in range(0, H, 40):
            s += f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="#D5E1E5" stroke-width="1"/>'
        s += '<path d="M0 320 C 200 280, 300 380, 520 300 S 760 250, 800 260" stroke="#fff" stroke-width="14" fill="none"/>'
        for i, (x, y) in enumerate(((150, 150), (300, 230), (470, 140), (620, 210), (380, 360))):
            s += f'<g transform="translate({x} {y})"><path d="M0 0 C -14 -14 -14 -34 0 -34 C 14 -34 14 -14 0 0 Z" fill="{NODE if i != 2 else AMBER}"><animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="2.4s" begin="{i*.4}s" repeatCount="indefinite"/></path><circle cx="0" cy="-22" r="5" fill="#fff"/></g>'
        s += rect(540, 300, 200, 150, 18, "#fff", LINE, 1, 'filter="url(#sh)"') + t(560, 334, "Open house today", 14, INK, 500) + t(560, 356, "2:00 – 4:00 pm", 12, MUTED) + rect(560, 380, 160, 40, 20, DARK, "none") + t(640, 405, "Get directions", 13, "#fff", 500, "middle")
        label = "Illustration: open houses on a map with directions"
    elif key == "vidanta":
        s = SHADOW + f'<rect width="{W}" height="{H}" fill="#E3F1F0"/>'
        s += f'<circle cx="650" cy="120" r="46" fill="{AMBER}" opacity=".85"/><path d="M0 400 C 160 360, 300 430, 460 390 S 700 360, 800 392 V500 H0 Z" fill="#BFE0E4"/><path d="M0 440 C 180 410, 340 470, 520 436 S 720 420, 800 440 V500 H0 Z" fill="#8FD6E6"/>'
        s += rect(90, 80, 420, 290, 18, "#fff", LINE, 1, 'filter="url(#sh)"') + t(120, 122, "Your membership", 15, INK, 500)
        for i, (n, v) in enumerate((("Next stay", "Booked"), ("Rewards", "Updated"), ("Member record", "In sync"))):
            y = 146 + i * 68
            s += rect(120, y, 360, 54, 12, ALT, "none") + dot(144, y + 27) + t(162, y + 32, n, 13, INK) + f'<g opacity="0">{blink(i * .8, 5, "0;1;1;0", "0;.15;.9;1")}{t(460, y + 32, v, 13, MUTED, 400, "end")}</g>'
        label = "Illustration: a resort membership app with bookings and rewards"
    elif key == "people-os":
        s = SHADOW + f'<rect width="{W}" height="{H}" fill="#E1E9F1"/>'
        s += rect(70, 60, 660, 380, 18, "#fff", LINE, 1, 'filter="url(#sh)"') + rect(70, 60, 170, 380, 18, ALT, "none")
        for i, n in enumerate(("People", "Onboarding", "Leave", "Attendance", "Payroll", "Letters", "Exits")):
            s += rect(88, 86 + i * 46, 134, 34, 8, "#fff" if i == 4 else ALT, LINE if i == 4 else "none") + t(104, 108 + i * 46, n, 14, INK if i == 4 else BODY)
        s += t(268, 104, "Monthly payroll", 18, INK, 500) + t(700, 104, "Example", 12, MUTED, 400, "end")
        for i, (n, v) in enumerate((("Attendance locked", "Done"), ("Salaries worked out", "Done"), ("Payslips prepared", "Done"))):
            y = 128 + i * 64
            s += rect(268, y, 432, 52, 12, ALT, "none") + dot(292, y + 26) + t(312, y + 31, n, 15, INK) + f'<g opacity="0">{blink(i * .8, 5, "0;1;1;0", "0;.12;.92;1")}{t(680, y + 31, v, 14, MUTED, 400, "end")}</g>'
        s += rect(268, 336, 432, 74, 14, "#FFF8EC", "#F3D9A6") + diamond(292, 373, 6) + t(312, 368, "Release payslips", 15, INK, 500) + t(312, 390, "Waiting for a person to approve", 13, AMTXT)
        label = "Illustration with made-up data: a monthly payroll run that waits for a person to approve"
    elif key == "bid-process-automation":
        s = SHADOW + f'<rect width="{W}" height="{H}" fill="#E3F1F0"/>'
        s += rect(60, 90, 190, 320, 16, "#fff", LINE, 1, 'filter="url(#sh)"') + t(82, 126, "Tender", 16, INK, 500)
        for k in range(9):
            s += rect(82, 146 + k * 26, 146 if k % 3 else 110, 9, 4, "#DCE7EA", "none")
        s += f'<rect x="76" y="140" width="158" height="20" rx="6" fill="{NODE}" opacity=".22"><animate attributeName="y" values="140;350;140" dur="6s" repeatCount="indefinite"/></rect>'
        for i, n in enumerate(("Reads", "Checks", "Counts", "Prices", "Flags risks")):
            y = 96 + i * 64
            s += f'<path d="M250 250 C 290 250, 290 {y+24}, 322 {y+24}" stroke="{THREAD}" stroke-width="1.5" fill="none"/>' + rect(322, y, 160, 48, 24, "#fff", LINE) + dot(346, y + 24) + t(364, y + 29, n, 14, INK)
            s += f'<path d="M482 {y+24} C 520 {y+24}, 520 250, 548 250" stroke="{THREAD}" stroke-width="1.5" fill="none"/>'
        s += rect(548, 130, 192, 240, 16, "#fff", LINE, 1, 'filter="url(#sh)"') + t(570, 166, "Draft bid", 16, INK, 500)
        for k, n in enumerate(("Answers", "Quantities", "Price", "Risks")):
            s += dot(576, 194 + k * 28, 4) + t(590, 199 + k * 28, n, 14, BODY)
        s += rect(562, 312, 164, 42, 12, "#FFF8EC", "#F3D9A6") + diamond(580, 333, 5) + t(594, 338, "People decide", 13, AMTXT)
        label = "Illustration: agents read a tender and prepare a draft bid, and people decide"
    else:  # building-pulse
        s = SHADOW + f'<rect width="{W}" height="{H}" fill="#E1E9F1"/>'
        s += rect(70, 60, 660, 380, 18, "#fff", LINE, 1, 'filter="url(#sh)"') + rect(70, 60, 170, 380, 18, ALT, "none")
        for i, n in enumerate(("Attendance", "Leave", "Projects", "Payroll", "Assistant")):
            s += rect(88, 92 + i * 44, 134, 32, 8, "#fff" if i == 4 else ALT, LINE if i == 4 else "none") + t(104, 113 + i * 44, n, 13, INK if i == 4 else BODY)
        s += t(268, 102, "Ask your workspace", 15, INK, 500)
        s += rect(268, 126, 300, 40, 14, ALT, "none") + t(284, 151, "Who is on leave this Friday?", 13, INK)
        s += f'<g opacity="0">{blink(.8, 5, "0;1;1;0", "0;.1;.9;1")}{rect(330, 182, 370, 76, 14, DARK, "none")}{t(348, 210, "3 people: Asha, Rohan and Meera.", 13, "#fff")}{t(348, 234, "Coverage looks fine for the release.", 13, "#C3D3D9")}</g>'
        s += rect(268, 290, 432, 120, 14, "#fff", LINE) + t(288, 318, "This week", 13, MUTED)
        for k, hh in enumerate((50, 64, 58, 70, 40)):
            s += rect(300 + k * 76, 396 - hh, 40, hh, 6, NODE if k == 3 else "#D7E6EA", "none")
        label = "Illustration: a team workspace with an AI assistant"
    return svg(W, H, s, label)


# ------------------------------------------------------------------ video poster (1600x900, dark)
def video_poster():
    W, H = 1600, 900
    s = f'<rect width="{W}" height="{H}" fill="{DARK}"/>' + network_bg(W, H, 21, 26, "#1B4555", op=.9)
    s += f'<line x1="800" y1="90" x2="800" y2="810" stroke="rgba(255,255,255,.12)" stroke-width="2"/>'
    s += t(400, 150, "BEFORE", 18, "#8FA6AF", 500, "middle") + t(1200, 150, "AFTER", 18, "#9FDDEB", 500, "middle")
    for i, lbl in enumerate(("Type enquiry into CRM", "Copy to spreadsheet", "Call to confirm", "Send reminder", "Build Friday report")):
        y = 200 + i * 104
        s += f'<g opacity=".9"><rect x="190" y="{y}" width="420" height="76" rx="16" fill="#0D2C37" stroke="rgba(255,255,255,.08)"/><circle cx="232" cy="{y+38}" r="9" fill="none" stroke="#5B6B73" stroke-width="2"/>{t(260, y + 46, lbl, 22, "#C3D3D9")}<animateTransform attributeName="transform" type="translate" values="0 0;{(-1)**i*4} 0;0 0" dur="{1.2+i*.2}s" repeatCount="indefinite"/></g>'
    hub = (1200, 480)
    for i, (lbl, ang) in enumerate((("Enquiry received", -140), ("CRM updated", -70), ("Slot booked", 0), ("Reminder sent", 70), ("Report ready", 140))):
        a = math.radians(ang - 90)
        x, y = hub[0] + 250 * math.cos(a) * .9, hub[1] + 250 * math.sin(a)
        s += f'<line x1="{hub[0]}" y1="{hub[1]}" x2="{x:.0f}" y2="{y:.0f}" stroke="{THREAD}" stroke-width="2"/>' + traveller(f"M{x:.0f} {y:.0f} L{hub[0]} {hub[1]}", 2.6 + i * .3, i * .4, 5)
        s += f'<g opacity="0">{blink(.6 + i * .5, 5, "0;1;1;0", "0;.08;.92;1")}<rect x="{x-110:.0f}" y="{y-26:.0f}" width="220" height="52" rx="26" fill="#10303C" stroke="rgba(255,255,255,.14)"/><circle cx="{x-84:.0f}" cy="{y:.0f}" r="7" fill="{NODE}"/>{t(x - 66, y + 7, lbl, 18, "#fff")}</g>'
    s += f'<circle cx="{hub[0]}" cy="{hub[1]}" r="22" fill="{NODE}"><animate attributeName="r" values="22;30;22" dur="2.4s" repeatCount="indefinite"/></circle>'
    return svg(W, H, s, "Illustration: a clinic morning before and after AI")


# ------------------------------------------------------------------ service scenes (1200x560)
def scene(slug):
    W, H = 1200, 560
    s = SHADOW + f'<rect width="{W}" height="{H}" fill="{DARK}"/>' + network_bg(W, H, sum(map(ord, slug)) % 97, 22, "#1B4555", op=.85)
    card = lambda x, y, w, h: rect(x, y, w, h, 18, "#0D2C37", "rgba(255,255,255,.10)")
    lbl = lambda x, y, s_, size=15, c="#fff", wgt=400: t(x, y, s_, size, c, wgt)
    if slug == "ai-automation":
        boxes = [("New enquiry", 130), ("AI reads it", 370), ("CRM record", 610), ("Reply drafted", 850)]
        for i, (n, x) in enumerate(boxes):
            s += card(x, 230, 200, 100) + f'<circle cx="{x+30}" cy="{280}" r="8" fill="{NODE if i else "none"}" stroke="{NODE if i else "#5B6B73"}" stroke-width="2"/>' + lbl(x + 52, 286, n, 17)
            if i < 3:
                s += f'<line x1="{x+200}" y1="280" x2="{x+240}" y2="280" stroke="{THREAD}" stroke-width="2"/>' + traveller(f"M{x+200} 280 L{x+240} 280", 1.2, i * .4)
        s += chip(830, 380, "Approve & send", "p", 1.5, 4, dark=True) + chip(150, 150, "From WhatsApp, 11:42 pm", "sys", .3, 4, dark=True)
    elif slug == "ai-agents":
        s += card(450, 60, 300, 440)
        for i, (txt, ai) in enumerate((("Hi, can I move my appointment to Friday?", False), ("Of course. Friday 10:30 or 4:00?", True), ("10:30 please.", False), ("Done. Confirmation sent to your email.", True))):
            y = 100 + i * 96
            w = len(txt) * 6.6 + 30
            x = 730 - w if not ai else 470
            s += f'<g opacity="0">{blink(i * 1.1, 6, "0;1;1;0", "0;.06;.94;1")}<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="56" rx="16" fill="{"#1ABADC" if ai else "#16404D"}"/>{t(x + 15, y + 34, txt, 13, DARK if ai else "#fff")}</g>'
        s += chip(140, 200, "Answers 24/7", "ai", .5, 5, dark=True) + chip(840, 330, "Unusual request → your team", "p", 2.4, 5, dark=True)
    elif slug == "voice-agents":
        s += card(110, 90, 420, 380) + lbl(140, 132, "Incoming call", 15, "#9FDDEB") + lbl(140, 166, "Front desk closed · 7:40 pm", 20, "#fff", 500)
        for k, hh in enumerate((40, 74, 120, 88, 150, 104, 56, 128, 160, 96, 64, 112, 144, 80, 48)):
            s += f'<rect x="{144 + k*24}" y="{310-hh/2:.0f}" width="10" height="{hh}" rx="5" fill="{NODE}"><animate attributeName="height" values="{hh};{hh*.4:.0f};{hh}" dur="{1.2 + k%4*.25:.2f}s" repeatCount="indefinite"/><animate attributeName="y" values="{310-hh/2:.0f};{310-hh*.2:.0f};{310-hh/2:.0f}" dur="{1.2 + k%4*.25:.2f}s" repeatCount="indefinite"/></rect>'
        s += lbl(140, 440, "The agent says that it's AI", 14, "#8FA6AF")
        for i, (lb, kd) in enumerate((("Asks what the caller needs", "ai"), ("Books Thursday 9:30", "ai"), ("Sends a confirmation", "ai"), ("Clinical question to your staff", "p"))):
            s += chip(620, 120 + i * 86, lb, kd, i * 1.0, 5.5, dark=True)
    elif slug == "ai-integration":
        hub = (600, 280)
        for i, n in enumerate(("Gmail", "Sheets", "Tally", "Zoho CRM", "Slack", "Calendar", "Drive", "QuickBooks")):
            a = math.radians(i * 45 - 90)
            x, y = hub[0] + 380 * math.cos(a), hub[1] + 200 * math.sin(a)
            s += f'<line x1="{hub[0]}" y1="{hub[1]}" x2="{x:.0f}" y2="{y:.0f}" stroke="{THREAD}" stroke-width="1.6"/>' + traveller(f"M{x:.0f} {y:.0f} L{hub[0]} {hub[1]}", 2.4 + i % 3 * .4, i * .3)
            s += f'<rect x="{x-62:.0f}" y="{y-22:.0f}" width="124" height="44" rx="22" fill="#10303C" stroke="rgba(255,255,255,.14)"/>' + t(x, y + 6, n, 15, "#fff", 400, "middle")
        s += f'<circle cx="{hub[0]}" cy="{hub[1]}" r="20" fill="{NODE}"><animate attributeName="r" values="20;27;20" dur="2.4s" repeatCount="indefinite"/></circle>'
    elif slug == "data-dashboards":
        s += card(110, 70, 640, 420) + lbl(140, 112, "Leadership dashboard", 17, "#fff", 500) + lbl(140, 136, "Updated 7:00 am", 13, "#8FA6AF")
        for k, hh in enumerate((90, 130, 110, 170, 150, 210, 240)):
            s += f'<rect x="{160 + k*80}" y="{450-hh}" width="44" height="{hh}" rx="6" fill="{NODE if k == 6 else "#1B4555"}"><animate attributeName="height" values="0;{hh};{hh}" keyTimes="0;.35;1" dur="5s" repeatCount="indefinite"/><animate attributeName="y" values="450;{450-hh};{450-hh}" keyTimes="0;.35;1" dur="5s" repeatCount="indefinite"/></rect>'
        s += card(790, 70, 300, 200) + lbl(816, 110, "Morning summary", 15, "#9FDDEB", 500)
        for i, line in enumerate(("Bookings up on last week", "2 invoices overdue", "Busiest day: Thursday")):
            s += f'<g opacity="0">{blink(.5 + i * .7, 5, "0;1;1;0", "0;.08;.92;1")}{lbl(816, 150 + i * 32, "· " + line, 14, "#C3D3D9")}</g>'
        s += card(790, 290, 300, 200) + lbl(816, 330, "Cash collected", 14, "#8FA6AF") + lbl(816, 372, "On target", 30, "#fff", 500)
    elif slug == "agent-bootcamp":
        s += card(110, 70, 600, 420) + rect(110, 70, 600, 44, 18, "#16404D", "none") + t(140, 98, "your-repo — agent team setup", 13, "#8FA6AF")
        lines_ = [("$ ", "add agent planner --rules ./rules/plan.md", "#9FDDEB"), ("$ ", "add agent builder --scope backend,frontend", "#9FDDEB"), ("$ ", "add agent tester --require-tests", "#9FDDEB"),
                  ("", "✓ 3 agents ready · guardrails on", NODE), ("", "◆ every merge waits for a human review", AMBER)]
        for i, (pr, cmd, col) in enumerate(lines_):
            s += f'<g opacity="0">{blink(i * .8, 6.5, "0;1;1;0", "0;.05;.93;1")}{t(140, 160 + i * 52, pr + cmd, 16, col)}</g>'
        s += card(760, 70, 330, 420) + t(790, 112, "Live session · cohort", 15, "#fff", 500)
        for r_ in range(3):
            for c in range(3):
                x, y = 810 + c * 100, 170 + r_ * 100
                s += f'<circle cx="{x}" cy="{y}" r="30" fill="#16404D" stroke="{NODE if (r_ + c) % 3 == 0 else "#1B4555"}" stroke-width="2"/><circle cx="{x}" cy="{y-8}" r="9" fill="#9FDDEB"/><path d="M{x-16} {y+18} C {x-14} {y+2} {x+14} {y+2} {x+16} {y+18}" fill="#9FDDEB"/>'
    elif slug == "agentic-development":
        cols = [("Agents building", ["Login screen", "Booking API", "Attendance sync"]), ("You review", ["Payments flow"]), ("Live", ["Dashboard", "Reports", "Settings"])]
        for c, (name, items) in enumerate(cols):
            x = 110 + c * 330
            rv = c == 1
            s += rect(x, 70, 300, 420, 18, "#0D2C37", "rgba(245,165,36,.5)" if rv else "rgba(255,255,255,.10)") + t(x + 24, 106, name, 14, AMBER if rv else "#9FDDEB")
            for i, it in enumerate(items):
                y = 130 + i * 70
                s += f'<g>{rect(x + 20, y, 260, 54, 12, "#16404D" if not rv else "#3A2E12", "none")}{(dot(x + 44, y + 27, 6) if not rv else diamond(x + 44, y + 27, 6))}{t(x + 62, y + 33, it, 15, "#fff")}'
                if c == 0:
                    s += f'<rect x="{x+190}" y="{y+22}" width="70" height="10" rx="5" fill="#1B4555"/><rect x="{x+190}" y="{y+22}" width="0" height="10" rx="5" fill="{NODE}"><animate attributeName="width" values="0;70;70" keyTimes="0;.6;1" dur="{3+i}s" repeatCount="indefinite"/></rect>'
                s += "</g>"
    elif slug == "custom-software":
        s += card(140, 70, 620, 420) + rect(140, 70, 620, 44, 18, "#16404D", "none") + "".join(dot(170 + k * 20, 92, 5, c) for k, c in enumerate(("#5B6B73", "#5B6B73", "#5B6B73")))
        s += rect(170, 140, 260, 160, 14, "#16404D", "none") + rect(450, 140, 280, 70, 14, "#16404D", "none") + rect(450, 230, 280, 70, 14, "#16404D", "none") + rect(170, 320, 560, 140, 14, "#16404D", "none")
        s += f'<rect x="190" y="160" width="0" height="12" rx="6" fill="{NODE}"><animate attributeName="width" values="0;180;180" keyTimes="0;.5;1" dur="4s" repeatCount="indefinite"/></rect>'
        s += rect(820, 110, 220, 400, 34, "#0D2C37", "rgba(255,255,255,.14)") + rect(844, 150, 172, 120, 14, "#16404D", "none") + rect(844, 290, 172, 40, 20, NODE, "none") + t(930, 316, "Book now", 15, DARK, 500, "middle")
        s += "".join(rect(844, 350 + k * 40, 172 - k * 30, 24, 8, "#16404D", "none") for k in range(3))
    else:  # dedicated-engineers
        hub = (600, 290)
        for i in range(6):
            a = math.radians(i * 60 - 90)
            x, y = hub[0] + 360 * math.cos(a), hub[1] + 200 * math.sin(a)
            s += f'<line x1="{hub[0]}" y1="{hub[1]}" x2="{x:.0f}" y2="{y:.0f}" stroke="{THREAD}" stroke-width="1.5"/>' + f'<circle cx="{x:.0f}" cy="{y:.0f}" r="30" fill="#16404D" stroke="{NODE}" stroke-width="2"/><circle cx="{x:.0f}" cy="{y-8:.0f}" r="9" fill="#9FDDEB"/><path d="M{x-16:.0f} {y+18:.0f} C {x-14:.0f} {y+2:.0f} {x+14:.0f} {y+2:.0f} {x+16:.0f} {y+18:.0f}" fill="#9FDDEB"/>'
            s += traveller(f"M{x:.0f} {y:.0f} L{hub[0]} {hub[1]}", 2.6, i * .4)
        s += card(480, 220, 240, 150) + t(600, 290, "Your team", 17, "#fff", 500, "middle") + t(600, 316, "your tools · your hours", 13, "#8FA6AF", 400, "middle")
    return svg(W, H, s, f"Illustration: {slug.replace('-', ' ')}")


def build(root):
    out = os.path.join(root, "images", "placeholders")
    os.makedirs(out, exist_ok=True)
    files = {}
    for key, title, bg, icon, rows, chips_, seed in INDUSTRIES:
        files[f"industry-{key}.svg"] = industry(key, title, bg, icon, rows, chips_, seed)
    for k in ("copy", "followups", "late"):
        files[f"problem-{k}.svg"] = problem(k)
    for k in ("clinical-trac", "ontrack-agent", "open-houses-direct", "vidanta", "building-pulse", "people-os", "bid-process-automation"):
        files[f"case-{k}.svg"] = case(k)
    files["video-poster.svg"] = video_poster()
    for slug in ("voice-agents", "ai-automation", "ai-agents", "ai-integration", "data-dashboards", "agentic-development", "custom-software", "dedicated-engineers", "agent-bootcamp"):
        files[f"service-{slug}.svg"] = scene(slug)
    for f, c in files.items():
        open(os.path.join(out, f), "w").write(c)
    return sorted(files)


if __name__ == "__main__":
    print(build(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")))
