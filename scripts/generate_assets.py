"""Generate the SVG assets for the GitHub profile README.

Usage: python3 scripts/generate_assets.py assets
"""
import os, sys, html

OUT = sys.argv[1]
os.makedirs(OUT, exist_ok=True)

FONT = "'Segoe UI', 'Inter', -apple-system, BlinkMacSystemFont, 'Helvetica Neue', Arial, sans-serif"
AR_FONT = "'Segoe UI', 'Noto Kufi Arabic', 'Noto Sans Arabic', 'Geeza Pro', Tahoma, Arial, sans-serif"
MONO = "'JetBrains Mono', 'SFMono-Regular', Consolas, 'Liberation Mono', monospace"

GOLD = "#F5C451"
GOLD2 = "#E09A2D"
TEAL = "#2DD4BF"
BLUE = "#60A5FA"
TEXT = "#EEF2FA"
MUTED = "#93A0BC"
BG1 = "#060A16"
BG2 = "#0E1733"

e = html.escape


def write(name, svg):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(svg)


def defs_common(uid):
    return f"""
  <linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{BG1}"/><stop offset="1" stop-color="{BG2}"/>
  </linearGradient>
  <linearGradient id="gold{uid}" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#FFE29A"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="{GOLD2}"/>
  </linearGradient>
  <linearGradient id="edge{uid}" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="{GOLD}" stop-opacity=".75"/>
    <stop offset=".5" stop-color="{GOLD}" stop-opacity=".08"/>
    <stop offset="1" stop-color="{TEAL}" stop-opacity=".55"/>
  </linearGradient>
  <pattern id="grid{uid}" width="32" height="32" patternUnits="userSpaceOnUse">
    <path d="M32 0H0V32" fill="none" stroke="#FFFFFF" stroke-opacity=".035"/>
  </pattern>"""


# ---------------------------------------------------------------- banner
def banner():
    W, H = 1280, 440
    # neural-network motif on the right
    layers = [[(930, y) for y in (120, 200, 280, 360)],
              [(1040, y) for y in (90, 165, 240, 315, 390)],
              [(1150, y) for y in (150, 240, 330)]]
    edges = []
    k = 0
    for a, b in zip(layers, layers[1:]):
        for (x1, y1) in a:
            for (x2, y2) in b:
                k += 1
                dur = 2.4 + (k % 5) * .35
                edges.append(
                    f'<path d="M{x1} {y1} L{x2} {y2}" stroke="url(#edge0)" stroke-width="1.2" opacity=".55"/>'
                    f'<circle r="2.4" fill="{GOLD if k % 3 else TEAL}"><animateMotion dur="{dur:.2f}s" begin="{(k % 7) * .3:.1f}s" repeatCount="indefinite" path="M{x1} {y1} L{x2} {y2}"/>'
                    f'<animate attributeName="opacity" values="0;1;1;0" dur="{dur:.2f}s" begin="{(k % 7) * .3:.1f}s" repeatCount="indefinite"/></circle>')
    nodes = []
    i = 0
    for layer in layers:
        for (x, y) in layer:
            i += 1
            c = GOLD if i % 2 else TEAL
            nodes.append(
                f'<circle cx="{x}" cy="{y}" r="15" fill="{c}" opacity=".12"><animate attributeName="r" values="11;19;11" dur="{2.6 + i % 4 * .4:.1f}s" repeatCount="indefinite"/></circle>'
                f'<circle cx="{x}" cy="{y}" r="7.5" fill="{BG1}" stroke="{c}" stroke-width="2"/>'
                f'<circle cx="{x}" cy="{y}" r="3" fill="{c}"/>')

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Hisham Qalalwa: Founder, Chairman and CEO of BinX Tech. Software engineer in AI, robotics and deep tech.">
<defs>{defs_common(0)}
  <radialGradient id="orbA"><stop offset="0" stop-color="{GOLD}" stop-opacity=".30"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>
  <radialGradient id="orbB"><stop offset="0" stop-color="{TEAL}" stop-opacity=".22"/><stop offset="1" stop-color="{TEAL}" stop-opacity="0"/></radialGradient>
  <radialGradient id="orbC"><stop offset="0" stop-color="{BLUE}" stop-opacity=".20"/><stop offset="1" stop-color="{BLUE}" stop-opacity="0"/></radialGradient>
  <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="26"/></clipPath>
</defs>
<style>
  .fade {{ opacity: 0; animation: in 1s ease forwards; }}
  .d1 {{ animation-delay: .15s }} .d2 {{ animation-delay: .35s }} .d3 {{ animation-delay: .55s }} .d4 {{ animation-delay: .75s }} .d5 {{ animation-delay: .95s }}
  @keyframes in {{ from {{ opacity: 0; transform: translateY(10px) }} to {{ opacity: 1; transform: none }} }}
  @media (prefers-reduced-motion: reduce) {{ .fade {{ animation: none; opacity: 1 }} }}
</style>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="url(#bg0)"/>
  <rect width="{W}" height="{H}" fill="url(#grid0)"/>
  <circle cx="1040" cy="90" r="330" fill="url(#orbA)"><animate attributeName="cx" values="1040;980;1040" dur="14s" repeatCount="indefinite"/></circle>
  <circle cx="160" cy="430" r="360" fill="url(#orbB)"><animate attributeName="cy" values="430;380;430" dur="12s" repeatCount="indefinite"/></circle>
  <circle cx="620" cy="-40" r="300" fill="url(#orbC)"><animate attributeName="cx" values="620;700;620" dur="16s" repeatCount="indefinite"/></circle>
  {''.join(edges)}
  {''.join(nodes)}
  <rect x="-300" y="0" width="160" height="2" fill="url(#shine)" opacity=".6"><animate attributeName="x" values="-300;1400" dur="6s" repeatCount="indefinite"/></rect>
  <rect x="1400" y="{H-2}" width="160" height="2" fill="url(#shine)" opacity=".6"><animate attributeName="x" values="1400;-300" dur="7s" repeatCount="indefinite"/></rect>
</g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="25.5" fill="none" stroke="url(#edge0)" stroke-width="1.5"/>

<g font-family="{FONT}">
  <g class="fade d1">
    <rect x="72" y="70" width="296" height="34" rx="17" fill="{GOLD}" fill-opacity=".10" stroke="{GOLD}" stroke-opacity=".45"/>
    <circle cx="94" cy="87" r="5" fill="{GOLD}"><animate attributeName="opacity" values="1;.25;1" dur="1.8s" repeatCount="indefinite"/></circle>
    <text x="108" y="92.5" font-size="14" font-weight="700" letter-spacing="2.2" fill="{GOLD}">FOUNDER · CHAIRMAN · CEO</text>
  </g>
  <g class="fade d2">
    <text x="70" y="190" font-size="76" font-weight="800" fill="{TEXT}" letter-spacing="-1.5">Hisham <tspan fill="url(#gold0)">Qalalwa</tspan></text>
  </g>
  <g class="fade d3">
    <text x="72" y="236" font-size="22" font-weight="600" fill="{TEXT}" opacity=".92">Software Engineer <tspan fill="{GOLD}">·</tspan> AI, Robotics &amp; Deep Tech <tspan fill="{GOLD}">·</tspan> Researcher</text>
  </g>
  <g class="fade d4">
    <text x="72" y="272" font-size="17" fill="{MUTED}">Building <tspan fill="{TEAL}" font-weight="700">BinX Tech</tspan>, an AI-driven technology company from Palestine to the world.</text>
  </g>
  <g class="fade d5" font-size="14" font-weight="600">
    <rect x="72" y="314" width="236" height="40" rx="12" fill="#FFFFFF" fill-opacity=".04" stroke="#FFFFFF" stroke-opacity=".12"/>
    <text x="90" y="339" fill="{TEXT}"><tspan fill="{GOLD}" font-weight="800">#39</tspan> Worldwide · Deep Tech</text>
    <rect x="320" y="314" width="226" height="40" rx="12" fill="#FFFFFF" fill-opacity=".04" stroke="#FFFFFF" stroke-opacity=".12"/>
    <text x="338" y="339" fill="{TEXT}"><tspan fill="{GOLD}" font-weight="800">WRO</tspan> International Judge</text>
    <rect x="558" y="314" width="232" height="40" rx="12" fill="#FFFFFF" fill-opacity=".04" stroke="#FFFFFF" stroke-opacity=".12"/>
    <text x="576" y="339" fill="{TEXT}">Nablus · Ramallah · <tspan fill="{TEAL}">Palestine</tspan></text>
  </g>
  <text class="fade d5" x="72" y="400" font-family="{MONO}" font-size="13" fill="{MUTED}" opacity=".8">&gt; strategy · operations · engineering<tspan fill="{GOLD}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/>▍</tspan></text>
</g>
<text x="1208" y="414" text-anchor="end" font-family="{AR_FONT}" font-size="22" font-weight="700" fill="{GOLD}" opacity=".85">هشام قلالوة</text>
</svg>
"""
    write("banner.svg", svg)


# ---------------------------------------------------------------- highlights
def highlights():
    W, H = 1280, 190
    cards = [
        ("2,500+", "Students engaged", "workshops · bootcamps · programs", GOLD),
        ("#39", "Worldwide · Deep Tech", "Robotics & Deep Tech · Favikon 2026", TEAL),
        ("15+", "Startups incubated", "from 30+ applications", BLUE),
        ("100+", "University ambassadors", "selected from 200+ applicants", GOLD),
    ]
    cw, gap = 308, 16
    parts = []
    for i, (big, label, sub, c) in enumerate(cards):
        x = i * (cw + gap)
        parts.append(f"""
  <g class="fade" style="animation-delay:{.12 * i + .1:.2f}s">
    <rect x="{x + .75:.2f}" y=".75" width="{cw - 1.5}" height="{H - 1.5}" rx="20" fill="url(#bg1)" stroke="url(#edge1)" stroke-width="1.5"/>
    <rect x="{x + .75:.2f}" y=".75" width="{cw - 1.5}" height="{H - 1.5}" rx="20" fill="url(#grid1)"/>
    <rect x="{x + 28:.2f}" y="30" width="34" height="4" rx="2" fill="{c}"/>
    <text x="{x + 28:.2f}" y="98" font-size="52" font-weight="800" fill="{c}" letter-spacing="-1">{e(big)}</text>
    <text x="{x + 28:.2f}" y="132" font-size="16" font-weight="700" fill="{TEXT}">{e(label)}</text>
    <text x="{x + 28:.2f}" y="156" font-size="13" fill="{MUTED}">{e(sub)}</text>
  </g>""")
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="2,500+ students engaged; #39 worldwide in Robotics and Deep Tech; 15+ startups incubated; 100+ university ambassadors.">
<defs>{defs_common(1)}</defs>
<style>
  .fade {{ opacity: 0; animation: in .9s ease forwards; }}
  @keyframes in {{ from {{ opacity: 0; transform: translateY(8px) }} to {{ opacity: 1; transform: none }} }}
  @media (prefers-reduced-motion: reduce) {{ .fade {{ animation: none; opacity: 1 }} }}
</style>
<g font-family="{FONT}">{''.join(parts)}
</g>
</svg>
"""
    write("highlights.svg", svg)


# ---------------------------------------------------------------- section titles
def section(name, title, kicker):
    W, H = 1280, 76
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(title)}">
<defs>{defs_common(2)}
  <linearGradient id="line" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{GOLD}" stop-opacity=".9"/><stop offset="1" stop-color="{GOLD}" stop-opacity="0"/>
  </linearGradient>
</defs>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="18" fill="url(#bg2)" stroke="url(#edge2)" stroke-width="1.5"/>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="18" fill="url(#grid2)"/>
<rect x="28" y="22" width="5" height="32" rx="2.5" fill="url(#gold2)"/>
<g font-family="{FONT}">
  <text x="50" y="49" font-size="27" font-weight="800" fill="{TEXT}" letter-spacing="-.3">{e(title)}</text>
  <text x="{W - 30}" y="44" text-anchor="end" font-family="{MONO}" font-size="12.5" font-weight="700" letter-spacing="2.6" fill="{GOLD}">{e(kicker)}</text>
</g>
<rect x="50" y="{H - 2}" width="420" height="2" fill="url(#line)"><animate attributeName="width" values="120;520;120" dur="6s" repeatCount="indefinite"/></rect>
</svg>
"""
    write(f"title-{name}.svg", svg)


# ---------------------------------------------------------------- project card
def card(name, title, kicker, desc_lines, chips, footer, accent, glyph):
    W, H = 620, 300
    desc = "".join(
        f'<text x="32" y="{142 + i * 24}" font-size="15" fill="{MUTED}">{e(l)}</text>' for i, l in enumerate(desc_lines))
    cx, chip_svg = 32, []
    for c in chips:
        w = 22 + len(c) * 7.4
        chip_svg.append(
            f'<rect x="{cx:.1f}" y="226" width="{w:.1f}" height="26" rx="13" fill="{accent}" fill-opacity=".10" stroke="{accent}" stroke-opacity=".45"/>'
            f'<text x="{cx + w / 2:.1f}" y="243.5" text-anchor="middle" font-size="12.5" font-weight="600" fill="{accent}">{e(c)}</text>')
        cx += w + 8
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{e(title)}: {e(' '.join(desc_lines))}">
<defs>{defs_common(3)}
  <radialGradient id="glow"><stop offset="0" stop-color="{accent}" stop-opacity=".28"/><stop offset="1" stop-color="{accent}" stop-opacity="0"/></radialGradient>
  <clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath>
</defs>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="url(#bg3)"/>
  <rect width="{W}" height="{H}" fill="url(#grid3)"/>
  <circle cx="560" cy="40" r="170" fill="url(#glow)"><animate attributeName="r" values="150;190;150" dur="7s" repeatCount="indefinite"/></circle>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="21.5" fill="none" stroke="url(#edge3)" stroke-width="1.5"/>
<g font-family="{FONT}">
  <g transform="translate(520 34)">
    <rect width="64" height="64" rx="18" fill="{accent}" fill-opacity=".12" stroke="{accent}" stroke-opacity=".5"/>
    <g transform="translate(32 32)" fill="none" stroke="{accent}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round">{glyph}</g>
  </g>
  <text x="32" y="52" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="2.4" fill="{accent}">{e(kicker)}</text>
  <text x="32" y="98" font-size="32" font-weight="800" fill="{TEXT}" letter-spacing="-.5">{e(title)}</text>
  {desc}
  {''.join(chip_svg)}
  <text x="32" y="280" font-family="{MONO}" font-size="12.5" fill="{MUTED}">{footer}</text>
</g>
</svg>
"""
    write(f"project-{name}.svg", svg)


G = {
    # simple line glyphs centred on 0,0
    "os": '<rect x="-14" y="-14" width="12" height="12" rx="3"/><rect x="2" y="-14" width="12" height="12" rx="3"/><rect x="-14" y="2" width="12" height="12" rx="3"/><rect x="2" y="2" width="12" height="12" rx="3"/>',
    "food": '<path d="M-10 -14 V14 M-14 -14 V-4 a4 4 0 0 0 8 0 V-14"/><path d="M10 14 V-14 c-6 2 -8 10 -6 16 h6"/>',
    "cart": '<path d="M-16 -12 h5 l5 18 h16 l4 -13 H-8"/><circle cx="-3" cy="12" r="2.4"/><circle cx="9" cy="12" r="2.4"/>',
    "lab": '<path d="M-6 -15 h12 M-4 -15 v10 l-10 17 a2 2 0 0 0 2 3 h24 a2 2 0 0 0 2 -3 l-10 -17 v-10"/><path d="M-9 5 h18"/>',
    "erp": '<path d="M0 -15 L14 -7 V7 L0 15 L-14 7 V-7 Z"/><path d="M0 -15 V0 M0 0 L14 -7 M0 0 L-14 -7 M0 0 V15"/>',
    "home": '<path d="M-15 -1 L0 -14 L15 -1"/><path d="M-11 -4 V14 H11 V-4"/><path d="M-4 14 V4 H4 V14"/>',
    "robot": '<rect x="-12" y="-8" width="24" height="18" rx="5"/><circle cx="-5" cy="1" r="2.4"/><circle cx="5" cy="1" r="2.4"/><path d="M0 -8 V-14 M-3 -15 h6 M-16 0 v4 M16 0 v4"/>',
    "pulse": '<path d="M-16 2 h7 l4 -10 l6 18 l4 -10 h11"/>',
}


def projects():
    card("tadbeer", "Tadbeer", "BUSINESS OPERATING SYSTEM",
         ["Runs a whole company on one platform: CRM, projects,",
          "finance, HR, docs, OKRs. Client → deal → project → invoice,",
          "10 roles, audit trail, client portal, AR/EN · RTL/LTR."],
         ["Supabase", "PostgreSQL + RLS", "JavaScript", "Vercel Edge", "Multi-tenant"],
         "tadbeer.binxtech.com", GOLD, G["os"])
    card("lamma", "Lamma", "RESTAURANT OPERATING SYSTEM",
         ["Real-time platform linking guest, floor, kitchen, cashier,",
          "driver and owner: 6 screens, 7 roles, table-to-kitchen",
          "in under 1 second. QR ordering, POS, KDS, inventory."],
         ["Real-time", "Multi-tenant SaaS", "QR Ordering", "POS + KDS"],
         "lamma.binxtech.com", TEAL, G["food"])
    card("naseej", "Naseej Store", "E-COMMERCE PLATFORM",
         ["Multi-category marketplace with accounts, wishlist, cart,",
          "card / wallet / cash-on-delivery checkout, order tracking,",
          "returns and timed flash deals. Bilingual storefront."],
         ["E-commerce", "Payments", "Arabic / English", "Staff Portal"],
         "naseejstore.binxtech.com", BLUE, G["cart"])
    card("alrahma", "Al-Rahma LIS", "LABORATORY INFORMATION SYSTEM",
         ["End-to-end lab system: registration, test orders, sample",
          "tracking, result validation and automated medical reports,",
          "integrated directly with laboratory analyzer devices."],
         ["HealthTech", "Device Integration", "Reporting", "Audit-ready"],
         "Al-Rahma Medical Laboratory · production", TEAL, G["lab"])
    card("erp", "BinX Tech ERP", "ENTERPRISE RESOURCE PLANNING",
         ["Company-wide ERP across four divisions: org structure,",
          "positions, employees, RBAC, departmental workflows, task",
          "tracking and board-level management reporting."],
         ["ERP", "RBAC", "Workflows", "Reporting"],
         "internal · runs all BinX Tech divisions", GOLD, G["erp"])
    card("aqarak", "Aqarak", "REAL-ESTATE ERP & CRM",
         ["ERP and CRM for real-estate companies: property inventory,",
          "listings, leads, agent activity and the full transaction",
          "pipeline from first enquiry to closing."],
         ["CRM", "ERP", "Multi-company", "Pipelines"],
         "multi-company SaaS", BLUE, G["home"])
    card("wro", "Caesar · WRO", "AUTONOMOUS ROBOT · FUTURE ENGINEERS",
         ["Self-driving robot car designed, 3D-printed and coded for",
          "the World Robot Olympiad. 1st in Palestine 2023 & 2024,",
          "Top 30 worldwide at the Türkiye 2024 world finals."],
         ["Python", "OpenCV", "Raspberry Pi", "Arduino / ESP32", "3D Printing"],
         "github.com/Hisham-Qalalwa/World-Robot-Olympiad", GOLD, G["robot"])
    card("sleepmask", "AI Sleep Mask", "MEDICAL AI RESEARCH · ISEF",
         ["Comfort-first sleep mask that continuously monitors vital",
          "signs, with a mobile app and neural-network analysis of",
          "the physiological data for sleep-disorder diagnosis."],
         ["Neural Networks", "IoT", "Mobile App", "Biomedical Signals"],
         "github.com/Hisham-Qalalwa/AI-Yield-Assessment", TEAL, G["pulse"])


# ---------------------------------------------------------------- experience timeline
def timeline():
    items = [
        ("NOV 2025 — PRESENT", "Founder, Chairman & CEO", "BinX Tech · Nablus, Palestine & Cyprus",
         "4 divisions · 2 branches · first strategic investment · Strategic Plan 2027–2030", GOLD),
        ("OCT 2026 — PRESENT", "General Manager", "The Manager · Palestine & International",
         "Distributed team · web, desktop, mobile & AI products · Dubai investor relations", TEAL),
        ("JUL 2023 — PRESENT", "Robotics Engineer & International Judge", "World Robot Olympiad · Future Engineers",
         "1st in Palestine 2023 & 2024 · Top 30 worldwide · now judging the global rubric", BLUE),
        ("NOV 2023 — PRESENT", "Independent Scientific Researcher", "AI × Medicine · Google Scholar",
         "Neural networks for health monitoring, diagnostics and biomedical signals", GOLD),
        ("MAY — SEP 2024", "Machine Learning Researcher", "WSIS Process · World Summit on the Information Society",
         "Built and evaluated ML models for an international policy audience", TEAL),
        ("OCT 2025 — MAR 2026", "Head of Projects & Activities", "INJAZ Palestine Alumni · Ramallah",
         "Entrepreneurship, technology and youth-empowerment programs", BLUE),
    ]
    W, row = 1280, 96
    H = 56 + row * len(items)
    parts = [f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="24" fill="url(#bg4)" stroke="url(#edge4)" stroke-width="1.5"/>',
             f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="24" fill="url(#grid4)"/>',
             f'<path d="M230 44 V{H - 44}" stroke="url(#vline)" stroke-width="2"/>']
    for i, (when, role, org, line, c) in enumerate(items):
        y = 36 + i * row
        parts.append(f"""
  <g class="fade" style="animation-delay:{.1 * i + .1:.2f}s">
    <text x="204" y="{y + 26}" text-anchor="end" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="1.2" fill="{c}">{e(when)}</text>
    <circle cx="230" cy="{y + 21}" r="13" fill="{c}" opacity=".15"><animate attributeName="r" values="9;15;9" dur="{2.4 + i * .3:.1f}s" repeatCount="indefinite"/></circle>
    <circle cx="230" cy="{y + 21}" r="6" fill="{BG1}" stroke="{c}" stroke-width="2.5"/>
    <rect x="262" y="{y - 4}" width="{W - 290}" height="{row - 14}" rx="16" fill="#FFFFFF" fill-opacity=".025" stroke="#FFFFFF" stroke-opacity=".08"/>
    <text x="286" y="{y + 26}" font-size="20" font-weight="800" fill="{TEXT}">{e(role)} <tspan font-size="15" font-weight="600" fill="{c}">  {e(org)}</tspan></text>
    <text x="286" y="{y + 56}" font-size="14.5" fill="{MUTED}">{e(line)}</text>
  </g>""")
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Experience timeline">
<defs>{defs_common(4)}
  <linearGradient id="vline" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="{GOLD}"/><stop offset=".5" stop-color="{TEAL}"/><stop offset="1" stop-color="{BLUE}" stop-opacity=".2"/>
  </linearGradient>
</defs>
<style>
  .fade {{ opacity: 0; animation: in .8s ease forwards; }}
  @keyframes in {{ from {{ opacity: 0; transform: translateX(-8px) }} to {{ opacity: 1; transform: none }} }}
  @media (prefers-reduced-motion: reduce) {{ .fade {{ animation: none; opacity: 1 }} }}
</style>
<g font-family="{FONT}">{''.join(parts)}
</g>
</svg>
"""
    write("experience.svg", svg)


# ---------------------------------------------------------------- honors wall
def honors():
    items = [
        ("#39", "WORLDWIDE", "Favikon Top 200 · Robotics & Deep Tech", "July 2026 · #1 in Palestine", GOLD),
        ("TOP 30", "WORLD FINALS", "World Robot Olympiad · Türkiye 2024", "Future Engineers · raised the flag", TEAL),
        ("1ST", "PALESTINE ×2", "WRO Future Engineers 2023 & 2024", "Panama 2023 · Türkiye 2024", BLUE),
        ("2ND", "OF 300,000+", "Arab Reading Challenge 2024", "Represented Palestine in Dubai", GOLD),
        ("WINNER", "GIFTED ARABS 2023", "Computational thinking & logic", "2M+ students · 70+ countries", TEAL),
        ("3 YRS", "REGENERON ISEF", "National qualifier, three years running", "“AYA” research project", BLUE),
    ]
    W, cols = 1280, 3
    cw, ch, gap = (1280 - 2 * 20) / 3, 150, 20
    rows = (len(items) + cols - 1) // cols
    H = rows * ch + (rows - 1) * gap
    parts = []
    for i, (big, tag, title, sub, c) in enumerate(items):
        x = (i % cols) * (cw + gap)
        y = (i // cols) * (ch + gap)
        parts.append(f"""
  <g class="fade" style="animation-delay:{.08 * i + .1:.2f}s">
    <rect x="{x + .75:.1f}" y="{y + .75:.1f}" width="{cw - 1.5:.1f}" height="{ch - 1.5}" rx="18" fill="url(#bg5)" stroke="url(#edge5)" stroke-width="1.5"/>
    <text x="{x + 26:.1f}" y="{y + 62}" font-size="38" font-weight="800" fill="{c}" letter-spacing="-.5">{e(big)}</text>
    <text x="{x + cw - 26:.1f}" y="{y + 40}" text-anchor="end" font-family="{MONO}" font-size="11.5" font-weight="700" letter-spacing="1.6" fill="{c}" opacity=".9">{e(tag)}</text>
    <text x="{x + 26:.1f}" y="{y + 98}" font-size="16" font-weight="700" fill="{TEXT}">{e(title)}</text>
    <text x="{x + 26:.1f}" y="{y + 122}" font-size="13.5" fill="{MUTED}">{e(sub)}</text>
  </g>""")
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Rankings and awards">
<defs>{defs_common(5)}</defs>
<style>
  .fade {{ opacity: 0; animation: in .8s ease forwards; }}
  @keyframes in {{ from {{ opacity: 0; transform: translateY(8px) }} to {{ opacity: 1; transform: none }} }}
  @media (prefers-reduced-motion: reduce) {{ .fade {{ animation: none; opacity: 1 }} }}
</style>
<g font-family="{FONT}">{''.join(parts)}
</g>
</svg>
"""
    write("honors.svg", svg)


# ---------------------------------------------------------------- footer
def footer():
    W, H = 1280, 150
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="From Palestine to the world.">
<defs>{defs_common(6)}
  <linearGradient id="wave" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="{TEAL}" stop-opacity=".0"/><stop offset=".5" stop-color="{GOLD}" stop-opacity=".9"/><stop offset="1" stop-color="{TEAL}" stop-opacity=".0"/>
  </linearGradient>
</defs>
<path fill="none" stroke="url(#wave)" stroke-width="2" d="M0 40 C 200 10, 420 70, 640 40 S 1080 10, 1280 40">
  <animate attributeName="d" dur="8s" repeatCount="indefinite" values="M0 40 C 200 10, 420 70, 640 40 S 1080 10, 1280 40;M0 40 C 200 70, 420 10, 640 40 S 1080 70, 1280 40;M0 40 C 200 10, 420 70, 640 40 S 1080 10, 1280 40"/>
</path>
<g font-family="{FONT}" text-anchor="middle">
  <text x="640" y="98" font-size="26" font-weight="800" fill="url(#gold6)" letter-spacing="-.3">From Palestine to the world.</text>
  <text x="640" y="130" font-family="{AR_FONT}" font-size="18" font-weight="600" fill="{MUTED}" direction="rtl">من فلسطين إلى العالم</text>
</g>
</svg>
"""
    write("footer.svg", svg)


# ---------------------------------------------------------------- quick facts
def quickfacts():
    tiles = [
        ("BASED IN", "Nablus · Ramallah · Palestine", "International hub in Cyprus", GOLD),
        ("LEADS", "BinX Tech · The Manager", "Founder, Chairman & CEO · General Manager", TEAL),
        ("JUDGES", "World Robot Olympiad", "International judge · Future Engineers", BLUE),
        ("RESEARCHES", "AI × Medicine", "Neural networks for health monitoring", GOLD),
        ("BUILDS", "SaaS · ERP / CRM · AI", "and autonomous robots", TEAL),
        ("SPEAKS", "Arabic · English", "Native, published poet · Professional", BLUE),
    ]
    W, cols, gap, th = 1280, 3, 16, 118
    tw = (W - gap * (cols - 1)) / cols
    rows = len(tiles) // cols
    mission_y = rows * (th + gap)
    H = mission_y + 76
    parts = []
    for i, (k, v, sub, c) in enumerate(tiles):
        x = (i % cols) * (tw + gap)
        y = (i // cols) * (th + gap)
        parts.append(f"""
  <g class="fade" style="animation-delay:{.08 * i + .1:.2f}s">
    <rect x="{x + .75:.1f}" y="{y + .75:.1f}" width="{tw - 1.5:.1f}" height="{th - 1.5}" rx="18" fill="url(#bg7)" stroke="url(#edge7)" stroke-width="1.5"/>
    <rect x="{x + 24:.1f}" y="{y + 26}" width="4" height="66" rx="2" fill="{c}"/>
    <text x="{x + 42:.1f}" y="{y + 40}" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="2.4" fill="{c}">{e(k)}</text>
    <text x="{x + 42:.1f}" y="{y + 70}" font-size="21" font-weight="800" fill="{TEXT}">{e(v)}</text>
    <text x="{x + 42:.1f}" y="{y + 94}" font-size="14" fill="{MUTED}">{e(sub)}</text>
  </g>""")
    parts.append(f"""
  <g class="fade" style="animation-delay:.6s">
    <rect x=".75" y="{mission_y + .75}" width="{W - 1.5}" height="58.5" rx="18" fill="url(#bg7)" stroke="url(#edge7)" stroke-width="1.5"/>
    <text x="28" y="{mission_y + 36}" font-family="{MONO}" font-size="12" font-weight="700" letter-spacing="2.4" fill="{GOLD}">MISSION</text>
    <text x="140" y="{mission_y + 37}" font-size="19" font-weight="700" fill="{TEXT}">Build from Palestine, at a global standard. <tspan fill="{MUTED}" font-weight="500">Strategy · Operations · Engineering, every day.</tspan></text>
  </g>""")
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Quick facts: based in Nablus and Ramallah, Palestine, with a hub in Cyprus; leads BinX Tech and The Manager; WRO international judge; AI and medicine researcher; builds SaaS, ERP, CRM, AI and robots; speaks Arabic and English.">
<defs>{defs_common(7)}</defs>
<style>
  .fade {{ opacity: 0; animation: in .8s ease forwards; }}
  @keyframes in {{ from {{ opacity: 0; transform: translateY(8px) }} to {{ opacity: 1; transform: none }} }}
  @media (prefers-reduced-motion: reduce) {{ .fade {{ animation: none; opacity: 1 }} }}
</style>
<g font-family="{FONT}">{''.join(parts)}
</g>
</svg>
"""
    write("quickfacts.svg", svg)


banner()
quickfacts()
highlights()
section("about", "About Me", "01 // WHO I AM")
section("building", "What I'm Building", "02 // BINX TECH ECOSYSTEM")
section("projects", "Featured Products", "03 // SHIPPED TO PRODUCTION")
section("research", "Robotics & Research", "04 // DEEP TECH")
section("experience", "Experience", "05 // CAREER")
section("honors", "Rankings & Honors", "06 // RECOGNITION")
section("stack", "Tech Stack", "07 // TOOLS I SHIP WITH")
section("stats", "GitHub Activity", "08 // IN NUMBERS")
section("contact", "Let's Connect", "09 // CONTACT")
projects()
timeline()
honors()
footer()
print("ok", sorted(os.listdir(OUT)))
