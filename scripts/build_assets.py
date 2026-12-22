"""Build the static SVGs for the profile README (light + dark of each).

    python scripts/build_assets.py

The live numbers strip is made by scripts/stats.py instead (GitHub Action).
"""
from svgkit import (THEMES, card, chip, chips, document, esc, icon_path,
                    measure, save, text)

W = 840


# ----------------------------------------------------------------- header
TYPED = [
    "agents that say why a truck will miss its cut-off",
    "RAG that says “not found” instead of guessing",
    "SQL and dbt models from messy operations data",
    "staff plans with CP-SAT, checked against a baseline",
]


def typing_lines(x, y, t, size=14.5):
    n = len(TYPED)
    T = 5.5 * n
    win = T / n
    typ, hold, erase = 1.9, 2.6, 0.7
    out, css = [], []
    for i, line in enumerate(TYPED):
        L = measure(line, "m", size) + 2
        nch = len(line)
        s = i * win / T * 100
        e = (i + 1) * win / T * 100
        p1 = (i * win + typ) / T * 100
        p2 = (i * win + typ + hold) / T * 100
        p3 = (i * win + typ + hold + erase) / T * 100
        vis = (f"@keyframes v{i}{{0%{{opacity:{1 if i == 0 else 0}}}"
               + (f"{s:.2f}%{{opacity:0}}{s+0.01:.2f}%{{opacity:1}}" if i else "")
               + f"{e-0.01:.2f}%{{opacity:1}}{e:.2f}%,100%{{opacity:0}}}}")
        mv = (f"@keyframes c{i}{{0%,{s:.2f}%{{transform:translateX(0);animation-timing-function:steps({nch},end)}}"
              f"{p1:.2f}%{{transform:translateX({L:.1f}px)}}"
              f"{p2:.2f}%{{transform:translateX({L:.1f}px);animation-timing-function:steps({nch},end)}}"
              f"{p3:.2f}%,100%{{transform:translateX(0)}}}}")
        css += [vis, mv, f".v{i}{{animation:v{i} {T}s linear infinite}}.c{i}{{animation:c{i} {T}s linear infinite}}"]
        out.append(
            f'<g class="v{i}">'
            + text(x, y, line, "m", size, t["text"])
            + f'<g class="c{i}"><rect x="{x-1:.1f}" y="{y-size:.1f}" width="{L+12:.1f}" height="{size+8:.1f}" fill="{t["card"]}"/>'
            + f'<rect class="blink" x="{x:.1f}" y="{y-size+1:.1f}" width="2.2" height="{size+3:.1f}" fill="{t["clay"]}"/></g></g>'
        )
    css.append("@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}.blink{animation:blink 1s step-end infinite}")
    return "".join(out), "".join(css)


def node(cx, cy, label, t, w=150, h=28, stroke=None, fill=None, color=None, cls="m", extra=""):
    return (
        f'<g{extra}><rect x="{cx-w/2:.1f}" y="{cy-h/2:.1f}" width="{w}" height="{h}" rx="8" '
        f'fill="{fill or t["card"]}" stroke="{stroke or t["line"]}" stroke-width="1.5"/>'
        + text(cx, cy + 4.2, label, cls, 11.5, color or t["text"], anchor="middle") + "</g>"
    )


def header(t, mode):
    H = 300
    body = [card(W, H, t)]
    # dot grid on the right, fading towards the text
    body.append(
        f'<defs><pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse">'
        f'<circle cx="2" cy="2" r="1.1" fill="{t["grid"]}"/></pattern>'
        f'<linearGradient id="fade" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/>'
        f'<stop offset=".35" stop-color="#fff" stop-opacity="1"/></linearGradient>'
        f'<mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>'
        f'<clipPath id="cl"><rect x="1.5" y="1.5" width="{W-3}" height="{H-3}" rx="17"/></clipPath></defs>'
        f'<g clip-path="url(#cl)"><rect x="420" y="0" width="{W-420}" height="{H}" fill="url(#dots)" mask="url(#m)"/>'
        f'<circle cx="790" cy="20" r="120" fill="{t["clay"]}" opacity="{.10 if mode == "light" else .07}" class="blob"/></g>'
    )
    x = 38
    body.append(text(x, 54, "NARINTHON YANGNGAM  ·  CEDT, CHULALONGKORN UNIVERSITY", "m", 11.5, t["muted"], extra=' letter-spacing="1.2"'))
    body.append(text(x, 106, "AI tools for operations,", "d", 38, t["text"], extra=' letter-spacing="-.6"'))
    body.append(f'<text x="{x}" y="150" class="d" font-size="38" fill="{t["text"]}" letter-spacing="-.6">'
                f'<tspan fill="{t["clay"]}">measured</tspan> outside the demo.</text>')
    body.append(text(x, 196, "$", "mb", 14.5, t["clay"]))
    typed, tcss = typing_lines(x + 18, 196, t)
    body.append(typed)
    # status pill
    label = "Open to summer 2027 internships · Bangkok / Samut Prakan"
    pw = measure(label, "m", 11.5) + 40
    body.append(
        f'<rect x="{x}" y="226" width="{pw:.1f}" height="30" rx="15" fill="{t["tealsoft"]}"/>'
        f'<circle cx="{x+16}" cy="241" r="7" fill="{t["teal"]}" opacity=".25" class="ping"/>'
        f'<circle cx="{x+16}" cy="241" r="3.6" fill="{t["teal"]}"/>'
        + text(x + 29, 245.2, label, "m", 11.5, t["teal"])
    )

    # evidence-gate pipeline on the right
    cx = 692
    ys = [48, 96, 144, 192]
    labels = ["question · TH / EN", "hybrid retrieval", "rerank", "evidence gate"]
    ax, nx, by = 634, 760, 252
    lines = [f'<path d="M{cx} {ys[i]+14}V{ys[i+1]-14}" stroke="{t["line"]}" stroke-width="1.5"/>' for i in range(3)]
    lines.append(f'<path d="M{cx} {ys[3]+14}V{ys[3]+26}H{ax}V{by-14}M{cx} {ys[3]+26}H{nx}V{by-14}" stroke="{t["line"]}" stroke-width="1.5" fill="none"/>')
    body += lines
    for i, (y, lab) in enumerate(zip(ys, labels)):
        if i == 3:
            body.append(node(cx, y, lab, t, stroke=t["clay"], color=t["clay"], fill=t["card"], extra=' class="gate"'))
        else:
            body.append(node(cx, y, lab, t))
    body.append(node(ax, by, "answer + citation", t, w=128, stroke=t["teal"], fill=t["tealsoft"], color=t["teal"]))
    body.append(node(nx, by, "“not found”", t, w=104, stroke=t["amber"], fill=t["ambersoft"], color=t["amber"]))
    down = f"M{cx} {ys[0]+14}V{ys[3]+26}"
    pa = down + f"H{ax}V{by-14}"
    pb = down + f"H{nx}V{by-14}"
    dur = 7.5
    for k, (p, col) in enumerate([(pa, t["teal"]), (pb, t["amber"]), (pa, t["teal"])]):
        begin = k * dur / 3
        body.append(
            f'<circle r="4" fill="{col}" opacity="0"><animateMotion dur="{dur/3*1.6:.2f}s" begin="{begin:.2f}s;p{k}.end+{dur-dur/3*1.6:.2f}s" id="p{k}" path="{p}" fill="freeze"/>'
            f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.08;.9;1" dur="{dur/3*1.6:.2f}s" begin="{begin:.2f}s;p{k}.end+{dur-dur/3*1.6:.2f}s" fill="freeze"/></circle>'
        )
    style = tcss + (
        "@keyframes ping{0%{transform:scale(.6);opacity:.45}80%,100%{transform:scale(2.1);opacity:0}}"
        ".ping{transform-box:fill-box;transform-origin:center;animation:ping 2s ease-out infinite}"
        "@keyframes gate{0%,100%{opacity:1}50%{opacity:.55}}.gate{animation:gate 2.5s ease-in-out infinite}"
        "@keyframes blob{0%,100%{transform:translate(0,0)}50%{transform:translate(-14px,10px)}}"
        ".blob{animation:blob 9s ease-in-out infinite}"
    )
    return document(W, H, "".join(body), style,
                    "Narinthon Yangngam. AI tools for operations, measured outside the demo.")


# ------------------------------------------------------------ project cards
CARD_H = 260


def card_left(t, eyebrow, title, sub, chips_, metric_svg):
    x = 32
    out = [text(x, 46, eyebrow, "m", 11, t["muted"], extra=' letter-spacing="1"')]
    size = min(30, 450 / max(measure(title, "d", 1), 1))
    out.append(text(x, 84, title, "d", round(size, 1), t["text"], extra=' letter-spacing="-.4"'))
    for i, line in enumerate(sub):
        out.append(text(x, 110 + i * 20, line, "s", 15, t["muted"]))
    out.append(metric_svg)
    out.append(chips(x, CARD_H - 46, chips_, t, size=10.5, pad=8, h=22, maxw=470))
    return "".join(out)


def bar_metric(t, x, y, label, old, new, old_lab, new_lab, width=400):
    """Track with the old value and the new value growing past it."""
    ow, nw = width * old, width * new
    return (
        text(x, y, label, "m", 10.5, t["faint"], extra=' letter-spacing=".8"')
        + f'<rect x="{x}" y="{y+10}" width="{width}" height="10" rx="5" fill="{t["track"]}"/>'
        + f'<rect x="{x}" y="{y+10}" width="{nw:.1f}" height="10" rx="5" fill="{t["clay"]}" class="grow"/>'
        + f'<rect x="{x}" y="{y+10}" width="{ow:.1f}" height="10" rx="5" fill="{t["faint"]}" opacity=".55"/>'
        + text(x + ow - 2, y + 38, old_lab, "m", 11, t["muted"], anchor="end")
        + text(x + nw + 6, y + 38, new_lab, "mb", 12, t["clay"], anchor="start")
    )


GROW = ("@keyframes grow{0%{transform:scaleX(.79)}35%,100%{transform:scaleX(1)}}"
        ".grow{transform-box:fill-box;transform-origin:left;animation:grow 4s cubic-bezier(.2,.8,.2,1) infinite alternate}")


def sortdesk(t, mode):
    body = [card(W, CARD_H, t)]
    x = 32
    stats = [("89.0%", "on time, CP-SAT plan", ""),
             ("165/212", "late-truck causes right", ""),
             ("32/34", "evals, all 3 trials", "")]
    m = [text(x, 158, "MEASURED, NOT EYEBALLED", "m", 10.5, t["faint"], extra=' letter-spacing=".8"')]
    for i, (num, l1, l2) in enumerate(stats):
        sx = x + i * 152
        m.append(text(sx, 186, num, "d", 24, t["clay"] if i == 0 else t["text"]))
        m.append(text(sx, 201, l1, "m", 9.5, t["muted"]))
    body.append(card_left(
        t, "PERSONAL PROJECT · DEC 2026 · LIVE DEMO", "sortdesk",
        ["Shift-lead desk for a simulated parcel sort center:", "which truck will miss its cut-off, why, who to move."],
        ["PostgreSQL · dbt", "LangGraph · Gemini", "OR-Tools CP-SAT"], "".join(m)))
    # right: outbound board, the agent flags one truck, the lead confirms a move
    X0 = 520
    rows = [("ขอนแก่น", "21:15", .93), ("นครราชสีมา", "21:30", .86), ("เชียงใหม่", "21:45", .46),
            ("ลำปาง", "22:00", .71), ("พิษณุโลก", "22:10", .60)]
    body.append(text(X0, 34, "OUTBOUND", "m", 9.5, t["faint"], extra=' letter-spacing="1"')
                + text(808, 34, "CUT-OFF · LOADED", "m", 9.5, t["faint"], anchor="end", extra=' letter-spacing="1"'))
    bx, bw = 652, 140
    for i, (city, cut, v) in enumerate(rows):
        y = 50 + i * 24
        risk = i == 2
        if risk:
            body.append(f'<rect x="{X0-8}" y="{y-3}" width="{808-X0+16}" height="22" rx="7" fill="{t["ambersoft"]}" class="risk"/>')
        col = t["amber"] if risk else t["text"]
        body.append(text(X0, y + 12.5, city, "th", 12, col)
                    + text(604, y + 12.5, cut, "m", 11, t["amber"] if risk else t["muted"])
                    + f'<rect x="{bx}" y="{y+4}" width="{bw}" height="7" rx="3.5" fill="{t["track"]}"/>'
                    + f'<rect x="{bx}" y="{y+4}" width="{bw*v:.1f}" height="7" rx="3.5" fill="{t["amber"] if risk else t["faint"]}" '
                    f'class="ld" style="animation-delay:{i*.12:.2f}s"/>'
                    + f'<circle cx="{bx+bw+10}" cy="{y+7.5}" r="3" fill="{t["amber"] if risk else t["teal"]}"/>')
    # agent bubble
    by = 176
    body.append(
        f'<g class="msg"><rect x="{X0-8}" y="{by}" width="{808-X0+16}" height="62" rx="12" fill="{t["chip"]}"/>'
        + text(X0 + 4, by + 19, "เชียงใหม่ 21:45 is at risk", "th", 12, t["text"])
        + text(X0 + 4, by + 36, "sorter stopped 19:55–20:30 · induct 3 of 6", "m", 9.8, t["muted"])
        + text(X0 + 4, by + 53, "move 2 people to induct?", "m", 9.8, t["muted"])
        + f'<g class="b1"><rect x="732" y="{by+40}" width="70" height="18" rx="9" fill="{t["clay"]}"/>'
        + text(767, by + 52.5, "Confirm", "mb", 9.8, t["card"], anchor="middle") + "</g>"
        + f'<g class="b2"><rect x="732" y="{by+40}" width="70" height="18" rx="9" fill="{t["tealsoft"]}"/>'
        + text(767, by + 52.5, "queued ✓", "mb", 9.8, t["teal"], anchor="middle") + "</g></g>")
    T = 10
    style = (
        "@keyframes ld{0%{transform:scaleX(.15)}25%,100%{transform:scaleX(1)}}"
        f".ld{{transform-box:fill-box;transform-origin:left;animation:ld {T}s cubic-bezier(.2,.8,.2,1) infinite}}"
        "@keyframes risk{0%,26%{opacity:0}32%,94%{opacity:1}100%{opacity:0}}"
        f".risk{{opacity:0;animation:risk {T}s infinite}}"
        "@keyframes msg{0%,36%{opacity:0;transform:translateY(6px)}42%,94%{opacity:1;transform:translateY(0)}100%{opacity:0}}"
        f".msg{{opacity:0;animation:msg {T}s cubic-bezier(.2,.8,.2,1) infinite}}"
        "@keyframes b1{0%,68%{opacity:1}70%,100%{opacity:0}}"
        f".b1{{animation:b1 {T}s infinite}}"
        "@keyframes b2{0%,69%{opacity:0}71%,100%{opacity:1}}"
        f".b2{{opacity:0;animation:b2 {T}s infinite}}"
    )
    return document(W, CARD_H, "".join(body), style,
                    "sortdesk: 89.0% of parcels on time with the CP-SAT plan vs 87.7%, 165 of 212 late-truck causes right, 32 of 34 evals in all 3 trials")


def neochat(t, mode):
    body = [card(W, CARD_H, t)]
    metric = bar_metric(t, 32, 158, "ANSWER COVERAGE · 93-QUESTION TEST SET", .63, .80, "63% before", "80%")
    body.append(card_left(
        t, "CPF GROUP · MAY–JUL 2026 · SOLE ENGINEER", "Neo Chat",
        ["On-premise RAG for factory engineers, in production.", "Thai or English questions, English-only manuals."],
        ["bge-m3 + FTS", "RRF", "cross-encoder", "NLI gate", "Jetson AGX Orin"], metric))
    # right: question -> manuals -> answer / not found
    X = 520
    q = "ปั๊มเบอร์ 3 ต้องเปลี่ยนซีลทุกกี่ชั่วโมง?"
    qw = measure(q, "th", 13) + 26
    body.append(f'<rect x="{808-qw:.1f}" y="30" width="{qw:.1f}" height="32" rx="12" fill="{t["chip"]}"/>'
                + text(808 - 13, 51, q, "th", 13, t["text"], anchor="end"))
    # manual pages
    for i in range(4):
        px = X + 10 + i * 70
        body.append(f'<g><rect x="{px}" y="80" width="54" height="70" rx="5" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>')
        if i == 2:  # scanned wiring drawing
            body.append(f'<path d="M{px+8} 96h14v14h18M{px+8} 120h10v16h28M{px+30} 96v40" stroke="{t["faint"]}" stroke-width="1.3"/>'
                        f'<circle cx="{px+30}" cy="110" r="2.5" fill="{t["faint"]}"/>')
        else:
            for j in range(6):
                lw = [38, 30, 36, 24, 34, 28][(j + i) % 6]
                body.append(f'<rect x="{px+8}" y="{92+j*9}" width="{lw}" height="3" rx="1.5" fill="{t["track"]}"/>')
        body.append("</g>")
    # highlight sweeping across the pages
    body.append(f'<rect x="{X+10}" y="78" width="54" height="74" rx="6" fill="none" stroke="{t["clay"]}" stroke-width="2" class="scan"/>')
    body.append(f'<rect x="{X+18}" y="109" width="34" height="5" rx="2" fill="{t["clay"]}" opacity=".55" class="hit"/>')
    # alternating answers
    ans = "Every 4,000 run-hours"
    body.append(
        f'<g class="a1"><rect x="{X+10}" y="170" width="278" height="50" rx="12" fill="{t["tealsoft"]}"/>'
        + text(X + 24, 191, ans, "h", 14, t["teal"])
        + text(X + 24, 209, "source: pump manual, section 7.3", "m", 10.5, t["teal"]) + "</g>"
        f'<g class="a2"><rect x="{X+10}" y="170" width="278" height="50" rx="12" fill="{t["ambersoft"]}"/>'
        + text(X + 24, 191, "Not found in the manuals", "h", 14, t["amber"])
        + text(X + 24, 209, "no passage passed the evidence check", "m", 10.5, t["amber"]) + "</g>"
    )
    style = GROW + (
        "@keyframes scan{0%,8%{transform:translateX(0)}22%,30%{transform:translateX(70px)}44%,50%{transform:translateX(140px)}"
        "64%,72%{transform:translateX(210px)}86%,100%{transform:translateX(0)}}"
        ".scan{animation:scan 10s ease-in-out infinite}"
        "@keyframes hit{0%,14%{opacity:0}18%,40%{opacity:.6}44%,100%{opacity:0}}.hit{animation:hit 10s infinite}"
        "@keyframes a1{0%,20%{opacity:0}26%,46%{opacity:1}50%,100%{opacity:0}}.a1{opacity:0;animation:a1 10s infinite}"
        "@keyframes a2{0%,74%{opacity:0}78%,96%{opacity:1}100%{opacity:0}}.a2{opacity:0;animation:a2 10s infinite}"
    )
    return document(W, CARD_H, "".join(body), style, "Neo Chat: on-premise RAG at CPF, answer coverage 63% to 80%")


def bkk(t, mode):
    body = [card(W, CARD_H, t)]
    x = 32
    m = (text(x, 158, "FRAMES IN  →  CAMERA-HOURS OUT", "m", 10.5, t["faint"], extra=' letter-spacing=".8"')
         + text(x, 194, "61,319", "d", 30, t["text"]) + text(x + 122, 190, "→", "s", 22, t["clay"])
         + text(x + 152, 194, "11,200", "d", 30, t["clay"])
         + text(x + 268, 186, "88 tests, incl. a check that", "m", 10.5, t["muted"])
         + text(x + 268, 200, "the dashboard matches pandas", "m", 10.5, t["muted"]))
    body.append(card_left(
        t, "DSDE COURSE · 6-PERSON TEAM · PROJECT LEAD", "bkk-cctv-dsde",
        ["Bangkok traffic cameras turned into tested findings", "and a Thai/English BI dashboard."],
        ["5 scraped sources", "make pipeline", "YOLO", "pandas", "BI dashboard"], m))
    # camera wall
    X0, Y0 = 520, 30
    tw, th = 58, 38
    for r in range(3):
        for c in range(3):
            px, py = X0 + c * (tw + 6), Y0 + r * (th + 6)
            k = r * 3 + c
            body.append(f'<rect x="{px}" y="{py}" width="{tw}" height="{th}" rx="4" fill="{t["chip"]}" stroke="{t["line"]}"/>'
                        f'<path d="M{px+8} {py+th}L{px+24} {py+10}H{px+34}L{px+50} {py+th}" fill="{t["track"]}"/>'
                        f'<circle cx="{px+tw-7}" cy="{py+7}" r="2.2" fill="{t["clay"]}" class="rec r{k%3}"/>'
                        f'<rect x="{px+20}" y="{py+th-10}" width="7" height="5" rx="1.2" fill="{t["teal"]}" class="car k{k%4}"/>'
                        f'<rect x="{px+30}" y="{py+16}" width="5" height="4" rx="1" fill="{t["amber"]}" class="car k{(k+2)%4}"/>')
    # arrow and hourly bars
    body.append(f'<path d="M714 95h18m-6-6 6 6-6 6" stroke="{t["faint"]}" stroke-width="1.6" fill="none" stroke-linecap="round"/>')
    vals = [.25, .2, .3, .55, .95, .8, .6, .62, .7, .85, 1, .5]
    bx, base = 742, 150
    for i, v in enumerate(vals):
        h = 110 * v
        body.append(f'<rect x="{bx+i*5.6:.1f}" y="{base-h:.1f}" width="4" height="{h:.1f}" rx="1.5" fill="{t["clay"] if v >= .95 else t["faint"]}" '
                    f'class="bar" style="animation-delay:{i*.08:.2f}s"/>')
    body.append(text(775, 168, "vehicles / hour", "m", 9.5, t["faint"], anchor="middle"))
    body.append(chips(520, 178, ["rain", "PM2.5", "OpenStreetMap", "sunrise", "Traffy Fondue"], t, size=10, pad=7, h=20, maxw=290,
                      fill=t["card"], stroke=t["line"]))
    style = (
        "@keyframes rec{0%,60%{opacity:1}61%,100%{opacity:.15}}.rec{animation:rec 1.6s infinite}.r1{animation-delay:.5s}.r2{animation-delay:1s}"
        "@keyframes car{0%{transform:translateY(0)}100%{transform:translateY(-22px);opacity:0}}"
        ".car{animation:car 2.4s linear infinite}.k1{animation-delay:.6s}.k2{animation-delay:1.2s}.k3{animation-delay:1.8s}"
        "@keyframes bar{0%{transform:scaleY(.08)}30%,100%{transform:scaleY(1)}}"
        ".bar{transform-box:fill-box;transform-origin:bottom;animation:bar 5s cubic-bezier(.2,.8,.2,1) infinite alternate}"
    )
    return document(W, CARD_H, "".join(body), style, "bkk-cctv-dsde: 61,319 camera frames to 11,200 camera-hours")


def pmd(t, mode):
    body = [card(W, CARD_H, t)]
    x = 32
    lab = text(x, 158, "FORECAST ERROR · MINUTES TO ALARM", "m", 10.5, t["faint"], extra=' letter-spacing=".8"')
    sc = 400 / 15
    m = (lab
         + f'<rect x="{x}" y="168" width="{13.5*sc:.1f}" height="9" rx="4.5" fill="{t["faint"]}" opacity=".55"/>'
         + text(x + 13.5 * sc + 6, 176.5, "13.5 baseline", "m", 10.5, t["muted"])
         + f'<rect x="{x}" y="184" width="{5.4*sc:.1f}" height="9" rx="4.5" fill="{t["clay"]}" class="grow2"/>'
         + text(x + 5.4 * sc + 6, 192.5, "5.4 mine", "mb", 11, t["clay"]))
    body.append(card_left(
        t, "INDIVIDUAL STUDY · AUG–NOV 2026", "predictive-maintenance-dispatch",
        ["Predicts when a machine crosses its alarm line,", "then plans who fixes it."],
        ["OR-Tools CP-SAT", "7,800 simulated shifts", "1,763 tests", "139 ADRs"], m))
    # chart
    X0, X1, Y0, Y1 = 520, 808, 30, 128
    thr = 46
    body.append(f'<path d="M{X0} {Y1}H{X1}" stroke="{t["line"]}" stroke-width="1.5"/>'
                f'<path d="M{X0} {thr}H{X1}" stroke="{t["amber"]}" stroke-width="1.4" stroke-dasharray="5 4"/>'
                + text(X0, thr - 7, "alarm threshold", "m", 9.5, t["amber"]))
    import math
    pts = []
    for i in range(41):
        px = X0 + i * 4.4
        py = 122 - i * 0.8 - 4 * math.sin(i * .9) * (0.6 + i / 60) - (i / 40) ** 2 * 8
        pts.append((px, py))
    d = "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)
    body.append(f'<path d="{d}" stroke="{t["text"]}" stroke-width="1.8" fill="none" stroke-linejoin="round" pathLength="1" class="draw"/>')
    lx, ly = pts[-1]
    cxp = 760
    body.append(f'<path d="M{lx:.1f} {ly:.1f}Q{(lx+cxp)/2:.1f} {ly-8:.1f} {cxp} {thr}" stroke="{t["clay"]}" stroke-width="1.8" stroke-dasharray="4 4" fill="none" class="fc"/>'
                f'<circle cx="{cxp}" cy="{thr}" r="5" fill="{t["clay"]}" class="fc"/>'
                f'<circle cx="{cxp}" cy="{thr}" r="5" fill="{t["clay"]}" class="ping fc"/>'
                + f'<g class="fc">' + text(cxp - 12, thr - 8, "alarm in ~40 min", "mb", 10.5, t["clay"], anchor="end") + "</g>")
    # technician lanes
    lanes = ["tech A", "tech B", "tech C"]
    jobs = [[(0, 70), (80, 60)], [(30, 90)], [(0, 40), (50, 50), (110, 40)]]
    for i, ln in enumerate(lanes):
        y = 150 + i * 22
        body.append(text(X0, y + 11, ln, "m", 10, t["faint"]))
        body.append(f'<rect x="{X0+52}" y="{y}" width="236" height="15" rx="4" fill="{t["chip"]}"/>')
        for k, (s, w) in enumerate(jobs[i]):
            hot = i == 1 and k == 0
            body.append(f'<rect x="{X0+52+s+4}" y="{y+2.5}" width="{w}" height="10" rx="3" fill="{t["clay"] if hot else t["teal"]}" '
                        f'opacity="{1 if hot else .75}" class="job" style="animation-delay:{(i*2+k)*.18:.2f}s"/>')
    style = GROW.replace("grow", "grow2").replace(".79", ".2") + (
        "@keyframes draw{0%{stroke-dasharray:0 1}40%,100%{stroke-dasharray:1 0}}.draw{animation:draw 6s ease-out infinite}"
        "@keyframes fc{0%,40%{opacity:0}48%,92%{opacity:1}100%{opacity:0}}.fc{opacity:0;animation:fc 6s infinite}"
        "@keyframes ping{0%{transform:scale(.6);opacity:.5}80%,100%{transform:scale(2.4);opacity:0}}"
        ".ping{transform-box:fill-box;transform-origin:center;animation:ping 1.6s ease-out infinite,fc 6s infinite}"
        "@keyframes job{0%,8%{transform:translateX(-12px);opacity:0}20%,94%{transform:translateX(0);opacity:1}100%{opacity:0}}"
        ".job{animation:job 6s cubic-bezier(.2,.8,.2,1) infinite}"
    )
    return document(W, CARD_H, "".join(body), style, "predictive-maintenance-dispatch: forecast error 5.4 min vs 13.5 baseline")


def tamra(t, mode):
    body = [card(W, CARD_H, t)]
    x = 32
    m = (text(x, 158, "LOCAL MODEL, NO API", "m", 10.5, t["faint"], extra=' letter-spacing=".8"')
         + text(x, 190, "qwen2.5:3b", "d", 26, t["text"])
         + text(x + measure("qwen2.5:3b", "d", 26) + 14, 190, "on a laptop, with citations", "s", 15, t["muted"]))
    body.append(card_left(
        t, "V1.0.0 · DEC 2026", "tamra",
        ["Cited answers on Thai university regulations.", "Abstains when the evidence isn’t there."],
        ["hybrid retrieval", "relevance floor", "citation check", "eval set"], m))
    rings = [(76.3, "answer", "accuracy"), (91.4, "citations", "correct"), (92.5, "must-abstain", "refused")]
    r = 38
    circ = 2 * 3.14159 * r
    for i, (v, l1, l2) in enumerate(rings):
        cx, cy = 562 + i * 98, 100
        col = t["amber"] if i == 2 else (t["teal"] if i == 1 else t["clay"])
        body.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="{t["track"]}" stroke-width="9"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="{col}" stroke-width="9" stroke-linecap="round" '
            f'stroke-dasharray="{circ*v/100:.1f} {circ:.1f}" transform="rotate(-90 {cx} {cy})" class="ring" style="animation-delay:{i*.25}s"/>'
            + text(cx, cy + 6, f"{v}%", "h", 16, t["text"], anchor="middle")
            + text(cx, cy + r + 26, l1, "m", 10.5, t["muted"], anchor="middle")
            + text(cx, cy + r + 40, l2, "m", 10.5, t["muted"], anchor="middle"))
    style = (f"@keyframes ring{{0%{{stroke-dashoffset:{circ:.1f}}}35%,100%{{stroke-dashoffset:0}}}}"
             ".ring{animation:ring 6s cubic-bezier(.2,.8,.2,1) infinite alternate}")
    return document(W, CARD_H, "".join(body), style, "tamra: 76.3% accuracy, 91.4% citations correct, 92.5% must-abstain refused")


# -------------------------------------------------------------- ctx-burn term
TERM = [
    ("$ ", "npx ctx-burn", "cmd"),
    ("", "ctx-burn · Turn-0 Context Audit (200k window)", "hd"),
    ("", "─" * 54, "rule"),
    ("", "MCP servers", "sec"),
    ("", "  notion (24 tools)       ~17,500   8.8%  HEAVY", "heavy"),
    ("", "  playwright (25 tools)    ~4,717   2.4%", ""),
    ("", "  context7 (2 tools)       ~1,699   0.8%", ""),
    ("", "Rules & instructions", "sec"),
    ("", "  CLAUDE.md                    11   0.0%", ""),
    ("", "─" * 54, "rule"),
    ("", "TURN-0 TAX  ~23,939 tokens (12.0%)", "tax"),
    ("", "BAR", "bar"),
    ("", "Tip: disabling notion saves ~17,500 tokens/session", "tip"),
]


def terminal():
    w, h = 480, 270
    bg, fg, dim = "#0e1116", "#d7dde4", "#7d8590"
    clay, amber, teal = "#ff7a4d", "#e3b341", "#3ccfae"
    body = [f'<rect x=".75" y=".75" width="{w-1.5}" height="{h-1.5}" rx="12" fill="{bg}" stroke="#2a313c" stroke-width="1.5"/>',
            '<circle cx="20" cy="18" r="5" fill="#ff5f57"/><circle cx="37" cy="18" r="5" fill="#febc2e"/><circle cx="54" cy="18" r="5" fill="#28c840"/>',
            text(w / 2, 22, "~/my-project", "m", 10.5, dim, anchor="middle"),
            f'<path d="M1 34H{w-1}" stroke="#2a313c"/>']
    size, lh, x, y0 = 11, 16.2, 18, 56
    css = []
    T = 12.0
    cmd_len = len("npx ctx-burn")
    for i, (pre, s, kind) in enumerate(TERM):
        y = y0 + i * lh
        appear = 0 if i == 0 else 1.6 + i * 0.12
        pct = appear / T * 100
        cls = f"t{i}"
        if i > 0:
            css.append(f"@keyframes {cls}{{0%,{pct:.2f}%{{opacity:0}}{pct+0.5:.2f}%,94%{{opacity:1}}100%{{opacity:0}}}}"
                       f".{cls}{{opacity:0;animation:{cls} {T}s linear infinite}}")
        if kind == "cmd":
            cw = measure("npx ctx-burn", "m", size)
            body.append(text(x, y, "$", "mb", size, clay) + text(x + 14, y, s, "m", size, fg)
                        + f'<g class="tc"><rect x="{x+13}" y="{y-size}" width="{cw+12:.1f}" height="{size+5}" fill="{bg}"/>'
                        f'<rect x="{x+14}" y="{y-size+1}" width="6.6" height="{size+2}" fill="{clay}" opacity=".8"/></g>')
            css.append(f"@keyframes tc{{0%,4%{{transform:translateX(0);animation-timing-function:steps({cmd_len},end)}}"
                       f"11%,94%{{transform:translateX({cw+2:.1f}px)}}100%{{transform:translateX(0)}}}}"
                       f".tc{{animation:tc {T}s linear infinite}}")
            continue
        if kind == "bar":
            bw = 300
            body.append(f'<g class="{cls}"><rect x="{x}" y="{y-9}" width="{bw}" height="9" rx="2" fill="#1f262f"/>'
                        f'<rect x="{x}" y="{y-9}" width="{bw*.12:.1f}" height="9" rx="2" fill="{clay}" class="tb"/>'
                        + text(x + bw + 10, y, "12.0% burned", "m", size - .5, dim) + "</g>")
            css.append(f"@keyframes tb{{0%,{pct:.1f}%{{transform:scaleX(0)}}{pct+8:.1f}%,100%{{transform:scaleX(1)}}}}"
                       f".tb{{transform-box:fill-box;transform-origin:left;animation:tb {T}s ease-out infinite}}")
            continue
        color = {"hd": fg, "rule": "#2f3742", "sec": dim, "heavy": amber, "tax": clay, "tip": teal}.get(kind, fg)
        c = "mb" if kind in ("hd", "tax") else "m"
        if kind == "heavy":
            body.append(f'<g class="{cls}">' + text(x, y, s[:-5], "m", size, fg) + text(x + measure(s[:-5], "m", size), y, "HEAVY", "mb", size, amber) + "</g>")
        else:
            body.append(f'<g class="{cls}">' + text(x, y, s, c, size, color) + "</g>")
    return document(w, h, "".join(body), "".join(css), "npx ctx-burn terminal output: turn-0 tax 23,939 tokens, 12% of a 200k window")


# ------------------------------------------------------------------- stack
STACK = [
    ("DATA", [("python", "Python"), (None, "SQL"), ("postgresql", "PostgreSQL"), (None, "dbt"), ("pandas", "pandas")]),
    ("AI & RETRIEVAL", [("langgraph", "LangGraph"), ("googlegemini", "Gemini"), ("postgresql", "pgvector"), ("qdrant", "Qdrant"), ("ultralytics", "YOLO")]),
    ("AUTOMATION & APPS", [("n8n", "n8n"), ("googleappsscript", "Apps Script"), ("fastapi", "FastAPI"), ("nextdotjs", "Next.js · TypeScript"), ("claude", "Claude Code")]),
    ("SYSTEMS", [("google", "OR-Tools CP-SAT"), ("docker", "Docker"), ("githubactions", "GitHub Actions"), ("nvidia", "CUDA · Jetson"), ("cplusplus", "C++")]),
]


def stack(t, mode):
    H = 234
    body = [card(W, H, t)]
    colw = (W - 48) / 4
    for c, (head, items) in enumerate(STACK):
        x = 24 + c * colw + 8
        body.append(text(x, 40, head, "m", 10.5, t["faint"], extra=' letter-spacing="1"'))
        for i, (ic, lab) in enumerate(items):
            y = 54 + i * 34
            w = measure(lab, "h", 13) + 44
            body.append(f'<g class="st" style="animation-delay:{(c*4+i)*.05:.2f}s"><rect x="{x}" y="{y}" width="{w:.1f}" height="28" rx="8" fill="{t["chip"]}"/>')
            if ic:
                body.append(f'<g transform="translate({x+9} {y+6}) scale(.667)"><path d="{icon_path(ic)}" fill="{t["text"]}"/></g>')
            else:
                body.append(f'<rect x="{x+10}" y="{y+7}" width="14" height="14" rx="3" fill="none" stroke="{t["text"]}" stroke-width="1.6"/>'
                            f'<path d="M{x+13} {y+11.5}h8M{x+13} {y+14.5}h8M{x+13} {y+17.5}h5" stroke="{t["text"]}" stroke-width="1.2"/>')
            body.append(text(x + 33, y + 18.6, lab, "h", 13, t["text"]) + "</g>")
    style = ""
    names = "; ".join(f"{h.title()}: " + ", ".join(l for _, l in items) for h, items in STACK)
    return document(W, H, "".join(body), style, names)


# ------------------------------------------------------------------- pills
def pill(t, icon, label, mode):
    size = 13
    w = measure(label, "h", size) + 54
    h = 38
    body = (f'<rect x=".75" y=".75" width="{w-1.5:.1f}" height="{h-1.5}" rx="{(h-1.5)/2}" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
            + (f'<g transform="translate(17 {h/2-8}) scale(.667)"><path d="{icon_path(icon)}" fill="{t["clay"]}"/></g>' if icon else
               f'<g transform="translate(17 {h/2-8})"><rect x=".8" y="2.8" width="14.4" height="10.4" rx="2" stroke="{t["clay"]}" stroke-width="1.6"/>'
               f'<path d="M1.5 4l6.5 5 6.5-5" stroke="{t["clay"]}" stroke-width="1.6" fill="none"/></g>')
            + text(42, h / 2 + 4.6, label, "h", size, t["text"]))
    return document(round(w), h, body, "", label)


LINKEDIN = "M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433a2.062 2.062 0 1 1 0-4.125 2.062 2.062 0 0 1 0 4.125zM7.119 20.452H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"


def pill_li(t, mode):
    size = 13
    label = "LinkedIn"
    w = measure(label, "h", size) + 54
    h = 38
    body = (f'<rect x=".75" y=".75" width="{w-1.5:.1f}" height="{h-1.5}" rx="{(h-1.5)/2}" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
            f'<g transform="translate(17 {h/2-8}) scale(.667)"><path d="{LINKEDIN}" fill="{t["clay"]}"/></g>'
            + text(42, h / 2 + 4.6, label, "h", size, t["text"]))
    return document(round(w), h, body, "", label)


def main():
    for mode, t in THEMES.items():
        save(f"header-{mode}.svg", header(t, mode))
        save(f"sortdesk-{mode}.svg", sortdesk(t, mode))
        save(f"neo-chat-{mode}.svg", neochat(t, mode))
        save(f"bkk-cctv-{mode}.svg", bkk(t, mode))
        save(f"pm-dispatch-{mode}.svg", pmd(t, mode))
        save(f"tamra-{mode}.svg", tamra(t, mode))
        save(f"stack-{mode}.svg", stack(t, mode))
        save(f"email-{mode}.svg", pill(t, None, "narinthon.fw@gmail.com", mode))
        save(f"linkedin-{mode}.svg", pill_li(t, mode))
        save(f"npm-{mode}.svg", pill(t, "npm", "npm packages", mode))
    save("ctx-burn.svg", terminal())


if __name__ == "__main__":
    main()
