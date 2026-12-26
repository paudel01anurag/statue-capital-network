"""Draw the Statue Capital office and warehouse network as a light and a dark SVG.

It shows the cloud web servers, remote staff, the edge router, the two switches
and the eight VLANs with their devices, in the same style as the vulnerability
management lab's architecture diagram.

Writes  assets/network-light.svg
        assets/network-dark.svg

Run:   python scripts/make_network.py
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE.parent / "assets"

W, H = 1400, 1090
SANS = "-apple-system, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, 'Cascadia Code', Consolas, monospace"

THEMES = {
    "dark": dict(
        bg1="#0a0f1e", bg2="#0e1530", glow_a="#6366f1", glow_b="#22d3ee", glow_strength="0.20",
        dots="#ffffff", dots_opacity="0.045",
        card1="#141c33", card2="#101729", line="#2a3655", region="#0c1224",
        text="#eef2fb", muted="#93a0bd", eyebrow="#7f8db0",
        tunnel1="#34d399", tunnel2="#22d3ee", tunnel_text="#04121a",
        manage="#a78bfa", lookup="#93a0bd", block="#fb7185", allow="#34d399",
        linux="#fbbf24", windows="#60a5fa", pc="#818cf8", azure="#38bdf8",
        finance="#60a5fa", cs="#38bdf8", office="#818cf8", servers="#34d399",
        mgmt="#a78bfa", warehouse="#fbbf24", security="#fb7185", guest="#93a0bd",
        shadow="#000000", shadow_opacity="0.45",
    ),
    "light": dict(
        bg1="#f7f9fd", bg2="#eef2fb", glow_a="#6366f1", glow_b="#06b6d4", glow_strength="0.10",
        dots="#0f172a", dots_opacity="0.05",
        card1="#ffffff", card2="#fbfcff", line="#dbe2ef", region="#f4f7fc",
        text="#0f172a", muted="#5b6781", eyebrow="#73809c",
        tunnel1="#10b981", tunnel2="#06b6d4", tunnel_text="#ffffff",
        manage="#7c3aed", lookup="#5b6781", block="#e11d48", allow="#059669",
        linux="#d97706", windows="#2563eb", pc="#4f46e5", azure="#0284c7",
        finance="#2563eb", cs="#0284c7", office="#4f46e5", servers="#059669",
        mgmt="#7c3aed", warehouse="#d97706", security="#e11d48", guest="#5b6781",
        shadow="#1e293b", shadow_opacity="0.10",
    ),
}

# Line icons, each drawn inside a 20 x 20 box.
ICONS = {
    "monitor": '<rect x="2" y="3" width="16" height="11" rx="2"/><path d="M10 14v3M6.5 17h7"/>',
    "server": '<rect x="3" y="3" width="14" height="6" rx="1.6"/><rect x="3" y="11" width="14" height="6" rx="1.6"/><path d="M6 6h.01M6 14h.01"/>',
    "key": '<circle cx="6.8" cy="13.2" r="3.3"/><path d="M9.2 10.8L16.5 3.5M13.2 6.8l2.3 2.3"/>',
    "lock": '<rect x="4" y="9" width="12" height="9" rx="2"/><path d="M6.6 9V6.6a3.4 3.4 0 016.8 0V9"/>',
    "cloud": '<path d="M6 15.5a4 4 0 01.4-8 5 5 0 019.5 1.6 3.3 3.3 0 01-.6 6.4z"/>',
    "globe": '<circle cx="10" cy="10" r="7.2"/><ellipse cx="10" cy="10" rx="3" ry="7.2"/><path d="M2.8 10h14.4"/>',
    "check": '<path d="M4.5 10.5l3.6 3.6 7.4-7.6"/>',
    "block": '<circle cx="10" cy="10" r="7.2"/><path d="M5 15L15 5"/>',
    "router": '<rect x="2" y="9" width="16" height="7" rx="2"/><path d="M5.5 12.5h.01M8.5 12.5h.01M6 9V5M14 9V3.5"/>',
    "switch": '<rect x="2" y="5.5" width="16" height="9" rx="2"/><path d="M5 10h1.6M8.2 10h1.6M11.4 10h1.6M14.6 10h.4"/>',
    "users": '<circle cx="7.5" cy="7" r="2.8"/><path d="M2.5 16.5c.6-2.8 2.6-4.2 5-4.2s4.4 1.4 5 4.2"/><circle cx="14" cy="7.8" r="2.2"/><path d="M13.5 12.4c2 .2 3.4 1.5 4 4.1"/>',
    "box": '<path d="M10 2.8l6.5 3.4v7.6L10 17.2l-6.5-3.4V6.2z"/><path d="M3.5 6.2L10 9.6l6.5-3.4M10 9.6v7.6"/>',
    "camera": '<rect x="2" y="6" width="11" height="8" rx="2"/><path d="M13 9l5-2.5v7L13 11"/>',
    "wifi": '<path d="M2.5 8a11 11 0 0115 0M5 11a7.2 7.2 0 0110 0M7.5 14a3.4 3.4 0 015 0"/><circle cx="10" cy="16.6" r=".6"/>',
    "chart": '<path d="M3 17h14M5.5 14V9M10 14V5M14.5 14v-3"/>',
}

# The eight VLANs. Office ones hang off sw-core, warehouse ones off sw-wh.
OFFICE = [
    dict(vlan=10, name="Finance", icon="chart", col="finance",
         lines=["ws · Finance Mgr", "ws · Accountant"],
         reach=("check", "fin-01: full app"), size="/28 · 14 usable"),
    dict(vlan=20, name="Customer service", icon="users", col="cs",
         lines=["ws · CS Lead", "ws · CS rep ×2", "Talks to customers"],
         reach=("check", "fin-01: orders"), size="/28 · 14 usable"),
    dict(vlan=30, name="Office staff", icon="monitor", col="office",
         lines=["11 workstations:", "CEO (fixed address)", "HR · Sales", "Purchasing",
                "Marketing ×3", "Developers ×2", "IT Mgr + Tech", "Office printer",
                "Meeting-room display"],
         reach=("block", "No fin-01 access"), size="/27 · 30 usable"),
    dict(vlan=60, name="Servers", icon="server", col="servers", servers=True,
         reach=("lock", "3306: cloud + scan"), size="/28 · 14 usable"),
    dict(vlan=70, name="IT management", icon="key", col="mgmt",
         lines=["adm-01 · admin PC", "scan-01 · scanner", "Switch + router mgmt",
                "AP + controller mgmt"],
         reach=("check", "Only adm-01 SSH"), size="/27 · 30 usable"),
]
WAREHOUSE = [
    dict(vlan=40, name="Warehouse", icon="box", col="warehouse",
         lines=["ws · WH Lead", "ws · WH Associate", "Label printer ×2",
                "Handhelds ×4, Wi-Fi"],
         reach=("check", "fin-01, on site"), size="/27 · 30 usable"),
    dict(vlan=50, name="Security", icon="camera", col="security",
         lines=["IP camera ×8, PoE", "nvr-01 · recorder", "Badge controller",
                "On both switches"],
         reach=("block", "Only to nvr-01"), size="/27 · 30 usable"),
    dict(vlan=99, name="Guest Wi-Fi", icon="wifi", col="guest",
         lines=["Visitor phones", "SSID SC-Guest", "On 4 access points",
                "Own pool on rtr-01", "Public DNS"],
         reach=("block", "Internet only"), size="/26 · 62 usable"),
]


def build(c):
    out = []
    add = out.append

    def text(x, y, s, size=12, fill=None, weight="400", anchor="start", family=None, spacing=None):
        extra = f' font-family="{family}"' if family else ""
        extra += f' letter-spacing="{spacing}"' if spacing else ""
        add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill or c["text"]}" text-anchor="{anchor}"{extra}>{s}</text>')

    def eyebrow(x, y, s, fill=None, anchor="start"):
        text(x, y, s.upper(), 9.5, fill or c["eyebrow"], "700", anchor, spacing="1.3")

    def card(x, y, w, h, rx=14, shadow=True):
        f = ' filter="url(#shadow)"' if shadow else ""
        add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="url(#card)" '
            f'stroke="{c["line"]}"{f}/>')

    def accent(x, y, w, colour):
        add(f'<path d="M{x + 14} {y + 0.5}h{w - 28}" stroke="{colour}" stroke-width="3" '
            f'stroke-linecap="round"/>')

    def icon(name, x, y, colour, size=20, width=1.6):
        scale = size / 20
        add(f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{colour}" '
            f'stroke-width="{width / scale}" stroke-linecap="round" stroke-linejoin="round">'
            f'{ICONS[name]}</g>')

    def tile(name, x, y, colour, size=32):
        add(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{size * 0.28:.1f}" '
            f'fill="{colour}" fill-opacity="0.15" stroke="{colour}" stroke-opacity="0.35"/>')
        pad = (size - 18) / 2
        icon(name, x + pad, y + pad, colour, 18)

    def chip(x, y, s, colour):
        w = round(len(s) * 5.75 + 20)
        add(f'<rect x="{x}" y="{y}" width="{w}" height="21" rx="6" fill="{colour}" '
            f'fill-opacity="0.12" stroke="{colour}" stroke-opacity="0.30"/>')
        text(x + 10, y + 14.6, s, 11, c["text"], "500")
        return w

    def webhost(x, y, name, title, about):
        add(f'<rect x="{x}" y="{y}" width="188" height="104" rx="11" fill="{c["region"]}" '
            f'stroke="{c["line"]}"/>')
        accent(x, y, 188, c["linux"])
        tile("server", x + 12, y + 14, c["linux"], 28)
        text(x + 48, y + 33, name, 14, weight="700", family=MONO)
        text(x + 12, y + 62, title, 12.5, weight="600")
        text(x + 12, y + 79, about, 11.5, c["muted"])
        add(f'<circle cx="{x + 16}" cy="{y + 92}" r="3.2" fill="{c["linux"]}"/>')
        text(x + 25, y + 96, "Ubuntu Server", 11)

    def switch(x, y, name, role, chips):
        card(x, y, 300, 88)
        accent(x, y, 300, c["pc"])
        tile("switch", x + 14, y + 18, c["pc"])
        text(x + 56, y + 34, name, 14.5, weight="700", family=MONO)
        text(x + 56, y + 51, role, 11.5, c["muted"])
        cx = x + 56
        for s in chips:
            cx += chip(cx, y + 59, s, c["pc"]) + 6

    def vlan(x, y, w, v):
        col = c[v["col"]]
        h = 300
        card(x, y, w, h)
        accent(x, y, w, col)
        tile(v["icon"], x + 12, y + 16, col, 30)
        eyebrow(x + 50, y + 35, f'VLAN {v["vlan"]}', col)
        text(x + 12, y + 70, v["name"], 14, weight="700")
        if v.get("servers"):
            for i, (host, os_name, job) in enumerate(
                    [("fin-01", "Windows Server", "Finance + orders"),
                     ("dc-01", "Windows Server", "AD · DNS · DHCP")]):
                by = y + 82 + i * 64
                add(f'<rect x="{x + 10}" y="{by}" width="{w - 20}" height="56" rx="9" '
                    f'fill="{c["region"]}" stroke="{c["line"]}"/>')
                text(x + 20, by + 19, host, 13, weight="700", family=MONO)
                text(x + 20, by + 34, job, 11.5, c["muted"])
                add(f'<circle cx="{x + 24}" cy="{by + 45}" r="3" fill="{c["windows"]}"/>')
                text(x + 32, by + 49, os_name, 10.5)
            text(x + 12, y + 219, "Fixed addresses", 11.5, c["muted"])
        else:
            for i, line in enumerate(v["lines"]):
                weight = "600" if line.endswith(":") else "400"
                fill = c["text"] if line.endswith(":") else c["muted"]
                text(x + 12, y + 92 + 16 * i, line, 11.5, fill, weight)
        add(f'<path d="M{x + 12} {y + 228}h{w - 24}" stroke="{c["line"]}"/>')
        kind, label = v["reach"]
        rcol = c["block"] if kind == "block" else (c["servers"] if kind == "lock" else c["allow"])
        icon(kind, x + 12, y + 238, rcol, 14, 2)
        text(x + 31, y + 250, label, 11.5, rcol, "600")
        chip(x + 12, y + 264, v["size"], col)

    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" '
        f'height="{H}" font-family="{SANS}" role="img" '
        f'aria-label="Statue Capital Inc. office and warehouse network">')
    add('<title>Statue Capital Inc. office and warehouse network</title>')
    add(f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg1"]}"/><stop offset="1" stop-color="{c["bg2"]}"/></linearGradient>
<linearGradient id="card" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["card1"]}"/><stop offset="1" stop-color="{c["card2"]}"/></linearGradient>
<linearGradient id="tunnel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["tunnel1"]}"/><stop offset="1" stop-color="{c["tunnel2"]}"/></linearGradient>
<linearGradient id="flow" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c["tunnel1"]}"/><stop offset="1" stop-color="{c["tunnel2"]}"/></linearGradient>
<radialGradient id="glowA" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{c["glow_a"]}" stop-opacity="{c["glow_strength"]}"/><stop offset="1" stop-color="{c["glow_a"]}" stop-opacity="0"/></radialGradient>
<radialGradient id="glowB" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{c["glow_b"]}" stop-opacity="{c["glow_strength"]}"/><stop offset="1" stop-color="{c["glow_b"]}" stop-opacity="0"/></radialGradient>
<radialGradient id="halo" cx="0.5" cy="0.5" r="0.5"><stop offset="0.45" stop-color="{c["tunnel2"]}" stop-opacity="0.34"/><stop offset="1" stop-color="{c["tunnel2"]}" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1" fill="{c["dots"]}" fill-opacity="{c["dots_opacity"]}"/></pattern>
<filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="6" stdDeviation="9" flood-color="{c["shadow"]}" flood-opacity="{c["shadow_opacity"]}"/></filter>
<clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
<marker id="tip-flow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto"><path d="M1 1l8 4-8 4z" fill="{c["tunnel2"]}"/></marker>
<marker id="tip-manage" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto"><path d="M1 1l8 4-8 4z" fill="{c["manage"]}"/></marker>
<marker id="tip-lookup" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6.5" markerHeight="6.5" orient="auto"><path d="M1 1l8 4-8 4z" fill="{c["lookup"]}"/></marker>
</defs>
<style>
.flow{{stroke-dasharray:7 13;animation:run 1.5s linear infinite}}
.pulse{{animation:pulse 3.2s ease-in-out infinite;transform-origin:700px 420px}}
@keyframes run{{to{{stroke-dashoffset:-20}}}}
@keyframes pulse{{0%,100%{{opacity:.55;transform:scale(.94)}}50%{{opacity:1;transform:scale(1.06)}}}}
@media (prefers-reduced-motion:reduce){{.flow,.pulse{{animation:none}}}}
</style>''')

    # Background
    add('<g clip-path="url(#frame)">')
    add(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
    add('<circle cx="160" cy="60" r="460" fill="url(#glowA)"/>')
    add('<circle cx="1220" cy="1060" r="520" fill="url(#glowB)"/>')
    add(f'<rect width="{W}" height="{H}" fill="url(#dots)"/>')
    add('</g>')
    add(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" '
        f'stroke="{c["line"]}"/>')

    # Heading
    eyebrow(36, 42, "Statue Capital Inc. · office and warehouse network", c["tunnel2"])
    text(36, 76, "Network architecture", 27, weight="800", spacing="-0.4")
    text(36, 101, "Eight VLANs on two switches and one router. The web servers stay in the "
         "cloud and reach the finance server through a site-to-site VPN.", 13, c["muted"])
    eyebrow(1364, 42, "Design draft · 25 Dec 2026", anchor="end")

    # Cloud provider with the two web servers
    card(36, 130, 430, 200)
    tile("cloud", 54, 148, c["azure"], 34)
    eyebrow(100, 161, "Cloud provider")
    text(100, 179, "Rented · internet-facing", 13, weight="600")
    webhost(54, 206, "web-01", "Main web server", "Store and app API")
    webhost(258, 206, "web-02", "Peak-season server", "Copy of web-01")

    # The internet
    add(f'<path transform="translate(640 108)" d="M32 62C14 62 4 51 4 39C4 27 13 18 25 17'
        f'C29 7 40 2 52 2C66 2 77 9 82 20C85 19 88 18 92 18C106 18 116 28 116 40'
        f'C116 52 106 62 93 62Z" fill="url(#card)" stroke="{c["muted"]}" stroke-opacity="0.7" '
        f'stroke-width="1.4" filter="url(#shadow)"/>')
    icon("globe", 690, 121, c["muted"], 17, 1.5)
    text(699, 157, "Internet", 12.5, weight="700", anchor="middle")
    text(700, 196, "Customers shop on the web servers", 11.5, c["muted"], anchor="middle")
    add(f'<path d="M638 150H474" stroke="{c["lookup"]}" stroke-width="1.6" '
        f'stroke-dasharray="2 4" stroke-linecap="round" marker-end="url(#tip-lookup)"/>')
    text(556, 142, "HTTPS 443", 11, c["muted"], "600", "middle")

    # Remote staff
    card(934, 130, 430, 200)
    tile("users", 952, 148, c["manage"], 34)
    eyebrow(998, 161, "Remote staff")
    text(998, 179, "Laptops at home", 13, weight="600")
    text(952, 222, "VPN users only", 12.5, weight="600")
    text(952, 242, "CEO · Finance Mgr · Accountant", 11.5, c["muted"])
    text(952, 260, "Customer service · IT team", 11.5, c["muted"])
    chip(952, 284, "Design only, not built", c["manage"])
    add(f'<path d="M762 150H926" stroke="{c["lookup"]}" stroke-width="1.6" '
        f'stroke-dasharray="2 4" stroke-linecap="round" marker-end="url(#tip-lookup)"/>')
    text(844, 142, "Home internet", 11, c["muted"], "600", "middle")

    # Internet to router
    add(f'<path d="M700 212V362" stroke="{c["lookup"]}" stroke-width="1.8" stroke-linecap="round"/>')
    text(712, 262, "ISP handoff", 11.5, c["muted"], "600")
    text(712, 278, "1 public address · PAT", 11, c["muted"])

    # Site-to-site VPN from the cloud, and the staff VPN
    for d in ("M251 330C251 420 420 420 556 420",):
        add(f'<path d="{d}" fill="none" stroke="url(#flow)" stroke-width="5" '
            f'stroke-opacity="0.22" stroke-linecap="round"/>')
        add(f'<path class="flow" d="{d}" fill="none" stroke="{c["tunnel2"]}" '
            f'stroke-width="2.2" stroke-linecap="round" marker-end="url(#tip-flow)"/>')
    text(270, 452, "Site-to-site VPN", 12, c["tunnel2"], "700")
    text(270, 469, "Store sync · web → fin-01 · TCP 3306", 11, c["muted"])
    add(f'<path d="M1149 330C1149 420 980 420 844 420" fill="none" stroke="{c["manage"]}" '
        f'stroke-width="1.8" stroke-dasharray="6 6" stroke-linecap="round" '
        f'marker-end="url(#tip-manage)"/>')
    text(1130, 452, "Staff VPN", 12, c["manage"], "700", "end")
    text(1130, 469, "Design only", 11, c["muted"], anchor="end")

    # Router (the post office of the site)
    add('<circle class="pulse" cx="700" cy="420" r="112" fill="url(#halo)"/>')
    add('<rect x="560" y="368" width="280" height="104" rx="20" fill="url(#tunnel)" filter="url(#shadow)"/>')
    icon("router", 580, 384, c["tunnel_text"], 28, 2)
    text(620, 398, "rtr-01", 17, c["tunnel_text"], "800", family=MONO)
    text(620, 415, "Edge router", 11.5, c["tunnel_text"], "700")
    text(580, 442, "NAT · access rules · routing", 11, c["tunnel_text"], "600")
    text(580, 458, "between VLANs · DHCP relay", 11, c["tunnel_text"], "600")

    # Switches and trunks
    trunk = c["text"]
    add(f'<path d="M640 472C640 512 453 500 453 540" fill="none" stroke="{trunk}" '
        f'stroke-opacity="0.55" stroke-width="4" stroke-linecap="round"/>')
    text(662, 506, "802.1Q trunk · all VLANs", 11.5, c["muted"], "600")
    switch(303, 540, "sw-core", "Office switch", ["PoE", "STP", "24 ports"])
    add(f'<path d="M603 584H977" stroke="{trunk}" stroke-opacity="0.55" stroke-width="4" '
        f'stroke-linecap="round"/>')
    text(790, 574, "802.1Q trunk · VLANs 40, 50, 70, 99", 11.5, c["muted"], "600", "middle")
    switch(977, 540, "sw-wh", "Warehouse switch", ["PoE", "STP", "24 ports"])

    # Regions
    def region(x, w, name, count, cx):
        add(f'<path d="M{cx} 628V650" stroke="{c["line"]}" stroke-width="2"/>')
        add(f'<rect x="{x}" y="650" width="{w}" height="352" rx="12" fill="{c["region"]}" '
            f'fill-opacity="0.55" stroke="{c["line"]}" stroke-dasharray="5 5"/>')
        eyebrow(x + 16, 669, name, c["tunnel2"])
        eyebrow(x + w - 16, 669, count, anchor="end")

    region(36, 834, "Office · access ports on sw-core", "5 VLANs", 453)
    for i, v in enumerate(OFFICE):
        vlan(52 + i * 162, 684, 152, v)
    region(890, 474, "Warehouse · access ports on sw-wh", "3 VLANs", 1127)
    for i, v in enumerate(WAREHOUSE):
        vlan(906 + i * 151, 684, 140, v)

    # Legend
    y = 1044
    add(f'<path d="M36 {y}h44" stroke="{c["tunnel2"]}" stroke-width="2.2" class="flow" '
        f'stroke-linecap="round" marker-end="url(#tip-flow)"/>')
    text(92, y + 4, "Site-to-site VPN", 12, c["muted"])
    add(f'<path d="M236 {y}h44" stroke="{c["manage"]}" stroke-width="1.8" '
        f'stroke-dasharray="6 6" stroke-linecap="round" marker-end="url(#tip-manage)"/>')
    text(292, y + 4, "Staff VPN (design only)", 12, c["muted"])
    add(f'<path d="M476 {y}h44" stroke="{trunk}" stroke-opacity="0.55" stroke-width="4" '
        f'stroke-linecap="round"/>')
    text(532, y + 4, "802.1Q trunk", 12, c["muted"])
    icon("check", 640, y - 8, c["allow"], 15, 2)
    text(662, y + 4, "Allowed", 12, c["muted"])
    icon("block", 732, y - 8, c["block"], 15, 2)
    text(754, y + 4, "Blocked by access rules", 12, c["muted"])
    text(1364, y + 4, "Fictional company · to be simulated in Cisco Packet Tracer", 12,
         c["muted"], anchor="end")

    add('</svg>')
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    for name, colours in THEMES.items():
        path = OUT / f"network-{name}.svg"
        path.write_text(build(colours), encoding="utf-8", newline="\n")
        print(f"Wrote {path.name}")
