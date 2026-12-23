"""Mission briefing dossiers: redaction bars slide off line by line, then a DECLASSIFIED stamp lands."""
from hud_common import *

D = data()
FFV = D.get("funfibe_version") or ""

M = {
    "funfibe": dict(code="T01", name="FUNFIBE", status="LIVE",
        mission="Ad-free social entertainment for small friend groups, on free-tier infrastructure.",
        cols=[("OBJECTIVE", ["Co-listen to music, host watch", "parties, run study rooms and", "peer-to-peer group video calls,", "all in perfect sync."]),
              ("ARCHITECTURE", ["Control plane: Node, Express and", "Socket.io carry only sync, chat", "and signalling (kilobytes).", "Media plane never hits the server:", "camera and mic go phone to phone", "over a WebRTC mesh.", "Flutter client · MongoDB · Redis"]),
              ("OUTCOME", ["115+ users, zero paid promo.", f"Android build {FFV} shipped" if FFV else "Android builds shipped", "via GitHub Actions + Releases.", "Free tier is never the", "bottleneck, by design."])]),
    "sentrix": dict(code="T02", name="SENTRIX", status="LIVE",
        mission="Multi-tenant SaaS that automates compliance analysis, risk assessment and audits.",
        cols=[("OBJECTIVE", ["Orgs upload policies, controls", "and evidence. Sentrix maps them", "to framework controls and returns", "confidence-scored findings that", "a human reviews."]),
              ("ARCHITECTURE", ["Next.js 15 · NestJS API", "PostgreSQL via Prisma", "BullMQ on Redis for async analysis", "Gemini Flash extracts, Pro judges,", "behind a provider interface,", "strict JSON schema output.", "Puppeteer PDF reports · audit trail"]),
              ("OUTCOME", ["Policy reviews: hours to seconds.", "AI is advisory only. It never", "changes compliance state on", "its own.", "Live: sentrix-grc.vercel.app"])]),
    "investin": dict(code="T03", name="INVESTIN", status="LIVE",
        mission="Goal-based investing for India, on live AMFI mutual fund data.",
        cols=[("OBJECTIVE", ["Goal routes, fund research,", "portfolio health, tax-free gain", "harvesting, card rewards and", "calculators in one place."]),
              ("ARCHITECTURE", ["Next.js 15 · React 19 · TypeScript", "PostgreSQL, plain SQL migrations", "Zod on every API input", "AMFI NAVs daily + 5-year history", "Argon2id · hashed opaque sessions", "Lockout with exponential backoff", "Nonce CSP · CSRF origin checks"]),
              ("OUTCOME", ["Every query scoped per user,", "with tests proving isolation.", "DPDP: consent recorded at", "signup, full data export.", "Live: investin-theta.vercel.app"])]),
    "flowdesk": dict(code="T04", name="FLOWDESK", status="PRIVATE BETA",
        mission="Trading terminal for Indian markets. Educational analysis, never buy or sell advice.",
        cols=[("OBJECTIVE", ["Stocks, index and FII/DII views,", "scanners, order flow and", "signals on one screen."]),
              ("ARCHITECTURE", ["pnpm monorepo", "Next.js web app", "Feed worker on NATS + WebSockets", "Background workers", "PostgreSQL 16 via Prisma", "Live data shown only under", "a data licence"]),
              ("OUTCOME", ["In private beta.", "Access by invite while the", "live-data licence is", "finalised."])]),
    "termviewer": dict(code="T05", name="TERMVIEWER", status="LIVE",
        mission="Reads terms, privacy policies and contracts, and points out the risky clauses.",
        cols=[("OBJECTIVE", ["Paste a link, PDF or text.", "Get a safety score out of 100", "with every risky clause quoted", "word for word."]),
              ("ARCHITECTURE", ["React + Vite web app, Three.js", "Express API in TypeScript", "Drizzle ORM on Turso", "Groq API for the analysis", "Clerk sign-in · Upstash Redis", "Chrome extension for signup,", "checkout and terms pages"]),
              ("OUTCOME", ["Personal data is masked before", "any text reaches the AI.", "Flags that don't match the", "document are dropped.", "Live: term-viewer.vercel.app"])]),
}

H = 560
for key, m in M.items():
    col = AMBER if m["status"] != "LIVE" else HUD
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">', defs(H), frame_open(H)]
    o.append(f'<style>.stamp{{opacity:0;transform-origin:1010px 110px;animation:st .45s cubic-bezier(.3,1.6,.5,1) {{T}}s forwards}}@keyframes st{{0%{{opacity:0;transform:rotate(-14deg) scale(2.2)}}100%{{opacity:1;transform:rotate(-8deg) scale(1)}}}}</style>')
    p, _ = P(f"MISSION BRIEFING  //  FILE SKH-{m['code']}", 60, 52, "mono-bold", 14, AMBER, tracking=3); o.append(p)
    p, _ = P("EYES ONLY  ·  RECRUITERS CLEARED", 1140, 52, "mono-med", 12, HUD_DIM, anchor="end", tracking=1.5); o.append(p)
    o.append(f'<line x1="60" y1="66" x2="1140" y2="66" stroke="{HUD}" opacity=".2"/>')
    p, _ = P(m["name"], 60, 140, "sans-black", 64, TXT, tracking=4); o.append(f'<g filter="url(#glow)">{p}</g>')
    p, _ = P(m["mission"], 60, 178, "mono-med", 15, col); o.append(p)
    # redacted body
    t = .5
    xs = [60, 430, 830]
    widths = [330, 360, 310]
    for (title, lines), x, cw in zip(m["cols"], xs, widths):
        p, _ = P(title, x, 232, "mono-bold", 12, HUD_DIM, tracking=2.5); o.append(p)
        o.append(f'<line x1="{x}" y1="242" x2="{x+cw}" y2="242" stroke="{HUD}" opacity=".18"/>')
        for i, ln in enumerate(lines):
            y = 274 + i * 28
            p, lw = P(ln, x, y, "mono", 13.5, TXT); o.append(f'<g opacity=".9">{p}</g>')
            o.append(f'<rect x="{x-3}" y="{y-15}" width="{lw+6:.0f}" height="20" fill="#000"><animate attributeName="width" values="{lw+6:.0f};0" begin="{t:.2f}s" dur=".35s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".6 0 .3 1"/><animate attributeName="x" values="{x-3};{x+lw+3:.0f}" begin="{t:.2f}s" dur=".35s" fill="freeze" calcMode="spline" keyTimes="0;1" keySplines=".6 0 .3 1"/></rect>')
            t += .12
    # stamp
    st, sw = P("DECLASSIFIED", 0, 0, "mono-bold", 22, RED, tracking=4)
    stamp = (f'<g class="stamp"><rect x="{1010-sw/2-18:.0f}" y="88" width="{sw+36:.0f}" height="44" rx="4" fill="none" stroke="{RED}" stroke-width="3"/>'
             f'<g transform="translate({1010-sw/2:.0f},119)">{st}</g></g>')
    o[3] = o[3].replace("{T}", f"{t+.2:.2f}")
    o.append(stamp)
    p, sw2 = P(m["status"], 0, 0, "mono-bold", 12, SKY0, tracking=2)
    o.append(f'<rect x="{1140-sw2-20:.0f}" y="150" width="{sw2+20:.0f}" height="20" fill="{col}"/><g transform="translate({1140-sw2-10:.0f},164.5)">{p}</g>')
    p, _ = P("solo-built by Upmanyu Tripathi", 60, H - 34, "mono-med", 11, HUD_DIM, tracking=1.5); o.append(p)
    p, _ = P(f"CONTACT {m['code']}", 1140, H - 34, "mono-med", 11, HUD_DIM, anchor="end", tracking=1.5); o.append(p)
    o.append(frame_close(H)); o.append('</svg>')
    open(OUT + f'/dossier-{key}.svg', 'w').write("".join(o))
print("ok")
