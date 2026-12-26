"""Draw the Packet Tracer lab as a light and a dark SVG.

Every device, model, port and address comes from the lab file and the saved
configurations in configs/. The original Packet Tracer screenshot stays in
assets/lab-topology.png.

Writes  assets/lab-light.svg
        assets/lab-dark.svg

Run:   python scripts/make_lab.py
"""

from make_network import ICONS, MONO, OUT, SANS, THEMES

W, H = 1480, 830

ICONS = dict(ICONS)
ICONS["laptop"] = ('<rect x="4" y="4" width="12" height="8.5" rx="1.4"/>'
                   '<path d="M2 15.5h16l-1.2-2.4H3.2z"/>')

VLAN_COL = {10: "finance", 20: "cs", 30: "office", 40: "warehouse", 50: "security",
            60: "servers", 70: "mgmt", 99: "guest"}

# name, Packet Tracer model, icon, VLAN, address, how it got it, switch port
CORE = [
    ("ws-finance", "PC-PT", "monitor", 10, "172.20.0.195", "DHCP", "Fa0/1"),
    ("ws-cs", "PC-PT", "monitor", 20, "172.20.0.211", "DHCP", "Fa0/2"),
    ("ws-office", "PC-PT", "monitor", 30, "172.20.0.70", "DHCP", "Fa0/3"),
    ("ceo-laptop", "Laptop-PT", "laptop", 30, "172.20.0.67", "Fixed", "Fa0/7"),
    ("fin-01", "Server-PT", "server", 60, "172.20.0.226", "Fixed", "Fa0/4"),
    ("dc-01", "Server-PT", "server", 60, "172.20.0.227", "Fixed", "Fa0/5"),
    ("adm-01", "PC-PT", "monitor", 70, "172.20.0.162", "Fixed", "Fa0/6"),
    ("scan-01", "PC-PT", "monitor", 70, "172.20.0.163", "Fixed", "Fa0/8"),
]
WH = [
    ("ws-wh", "PC-PT", "monitor", 40, "172.20.0.100", "DHCP", "Fa0/1"),
    ("cam-test", "PC-PT", "camera", 50, "172.20.0.130", "Fixed", "Fa0/2"),
    ("guest-test", "PC-PT", "wifi", 99, "172.20.0.2", "DHCP, guest pool", "Fa0/3"),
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

    def card(x, y, w, h, rx=14):
        add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="url(#card)" '
            f'stroke="{c["line"]}" filter="url(#shadow)"/>')

    def accent(x, y, w, colour):
        add(f'<path d="M{x + 12} {y + 0.5}h{w - 24}" stroke="{colour}" stroke-width="3" '
            f'stroke-linecap="round"/>')

    def icon(name, x, y, colour, size=20, width=1.6):
        scale = size / 20
        add(f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{colour}" '
            f'stroke-width="{width / scale}" stroke-linecap="round" stroke-linejoin="round">'
            f'{ICONS[name]}</g>')

    def tile(name, x, y, colour, size=32):
        add(f'<rect x="{x}" y="{y}" width="{size}" height="{size}" rx="{size * 0.28:.1f}" '
            f'fill="{colour}" fill-opacity="0.15" stroke="{colour}" stroke-opacity="0.35"/>')
        pad = (size - size * 0.56) / 2
        icon(name, x + pad, y + pad, colour, size * 0.56)

    def chip(x, y, s, colour):
        w = round(len(s) * 5.75 + 20)
        add(f'<rect x="{x}" y="{y}" width="{w}" height="21" rx="6" fill="{colour}" '
            f'fill-opacity="0.12" stroke="{colour}" stroke-opacity="0.30"/>')
        text(x + 10, y + 14.6, s, 11, c["text"], "500")
        return w

    def link(d, kind):
        if kind == "trunk":
            add(f'<path d="{d}" fill="none" stroke="{c["text"]}" stroke-opacity="0.55" '
                f'stroke-width="4" stroke-linecap="round"/>')
        elif kind == "cross":
            add(f'<path d="{d}" fill="none" stroke="{c["muted"]}" stroke-width="2" '
                f'stroke-dasharray="7 5" stroke-linecap="round"/>')
        else:
            add(f'<path d="{d}" fill="none" stroke="{c["muted"]}" stroke-opacity="0.75" '
                f'stroke-width="1.6" stroke-linecap="round"/>')

    def router(x, y, w, name, model, lines, chips, colour, ports):
        card(x, y, w, 128)
        accent(x, y, w, colour)
        tile("router", x + 14, y + 16, colour, 34)
        text(x + 58, y + 34, name, 15, weight="700", family=MONO)
        text(x + 58, y + 51, model, 11.5, c["muted"])
        for i, s in enumerate(lines):
            text(x + 14, y + 74 + 15 * i, s, 11, c["muted"], family=MONO)
        cx = x + 14
        for s in chips:
            cx += chip(cx, y + 97, s, colour) + 6
        for px, py, s, anchor in ports:
            text(px, py, s, 10.5, c["eyebrow"], "600", anchor, MONO)

    def switch(x, y, w, name, model, chips, ports):
        card(x, y, w, 92)
        accent(x, y, w, c["pc"])
        tile("switch", x + 14, y + 16, c["pc"], 34)
        text(x + 58, y + 34, name, 15, weight="700", family=MONO)
        text(x + 58, y + 51, model, 11.5, c["muted"])
        cx = x + 58
        for s in chips:
            cx += chip(cx, y + 61, s, c["pc"]) + 6
        for px, py, s, anchor in ports:
            text(px, py, s, 10.5, c["eyebrow"], "600", anchor, MONO)

    def device(x, y, d, w=120, h=164):
        name, model, ic, vlan, ip, how, port = d
        col = c[VLAN_COL[vlan]]
        card(x, y, w, h, 12)
        accent(x, y, w, col)
        tile(ic, x + 10, y + 14, col, 28)
        eyebrow(x + 46, y + 32, f"VLAN {vlan}", col)
        text(x + 10, y + 64, name, 12.5, weight="700", family=MONO)
        text(x + 10, y + 80, model, 11, c["muted"])
        add(f'<path d="M{x + 10} {y + 92}h{w - 20}" stroke="{c["line"]}"/>')
        text(x + 10, y + 110, ip, 11, c["text"], "600", family=MONO)
        dot = c["allow"] if how.startswith("DHCP") else c["eyebrow"]
        add(f'<circle cx="{x + 14}" cy="{y + 124}" r="3" fill="{dot}"/>')
        text(x + 22, y + 128, how.split(",")[0], 11, c["muted"])
        text(x + 10, y + 150, port, 10.5, c["eyebrow"], "600", family=MONO)

    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" '
        f'height="{H}" font-family="{SANS}" role="img" '
        f'aria-label="Statue Capital lab topology, as built in Cisco Packet Tracer">')
    add('<title>Statue Capital lab topology, as built in Cisco Packet Tracer</title>')
    add(f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg1"]}"/><stop offset="1" stop-color="{c["bg2"]}"/></linearGradient>
<linearGradient id="card" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["card1"]}"/><stop offset="1" stop-color="{c["card2"]}"/></linearGradient>
<linearGradient id="tunnel" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["tunnel1"]}"/><stop offset="1" stop-color="{c["tunnel2"]}"/></linearGradient>
<radialGradient id="glowA" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{c["glow_a"]}" stop-opacity="{c["glow_strength"]}"/><stop offset="1" stop-color="{c["glow_a"]}" stop-opacity="0"/></radialGradient>
<radialGradient id="glowB" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{c["glow_b"]}" stop-opacity="{c["glow_strength"]}"/><stop offset="1" stop-color="{c["glow_b"]}" stop-opacity="0"/></radialGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r="1" fill="{c["dots"]}" fill-opacity="{c["dots_opacity"]}"/></pattern>
<filter id="shadow" x="-10%" y="-10%" width="120%" height="130%"><feDropShadow dx="0" dy="6" stdDeviation="9" flood-color="{c["shadow"]}" flood-opacity="{c["shadow_opacity"]}"/></filter>
<clipPath id="frame"><rect width="{W}" height="{H}" rx="18"/></clipPath>
</defs>''')

    # Background
    add('<g clip-path="url(#frame)">')
    add(f'<rect width="{W}" height="{H}" fill="url(#bg)"/>')
    add('<circle cx="160" cy="60" r="460" fill="url(#glowA)"/>')
    add(f'<circle cx="{W - 160}" cy="{H}" r="520" fill="url(#glowB)"/>')
    add(f'<rect width="{W}" height="{H}" fill="url(#dots)"/>')
    add('</g>')
    add(f'<rect x="0.5" y="0.5" width="{W - 1}" height="{H - 1}" rx="18" fill="none" '
        f'stroke="{c["line"]}"/>')

    # Heading and the Packet Tracer badge
    eyebrow(36, 42, "Statue Capital · the lab as built · 26 Dec 2026", c["tunnel2"])
    text(36, 76, "Lab topology", 27, weight="800", spacing="-0.4")
    text(36, 101, "Built in Cisco Packet Tracer: one test device per VLAN, two switches, the "
         "edge router, and a second router with a web server standing in for the internet.",
         13, c["muted"])
    bw = 300
    add(f'<rect x="{W - 36 - bw}" y="30" width="{bw}" height="52" rx="12" fill="url(#tunnel)" '
        f'filter="url(#shadow)"/>')
    icon("check", W - 36 - bw + 16, 46, c["tunnel_text"], 20, 2.2)
    text(W - 36 - bw + 46, 52, "Cisco Packet Tracer", 14, c["tunnel_text"], "800")
    text(W - 36 - bw + 46, 69, "Simulation · configured by hand in IOS", 11.5,
         c["tunnel_text"], "600")

    # Simulated internet region
    rx, ry, rw, rh = 990, 112, 454, 210
    add(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" rx="14" fill="{c["region"]}" '
        f'fill-opacity="0.6" stroke="{c["line"]}" stroke-dasharray="5 5"/>')
    eyebrow(rx + 16, ry + 22, "Simulated internet", c["tunnel2"])
    eyebrow(rx + rw - 16, ry + 22, "Documentation addresses", anchor="end")

    # Links first, so cards sit on top
    link("M820 214H1006", "cross")                 # rtr-01 G0/1 - isp-rtr G0/0
    text(913, 205, "203.0.113.0/30", 11, c["muted"], "600", "middle", MONO)
    link("M1206 214H1240", "cross")                # isp-rtr G0/1 - web-test
    link("M640 278C640 330 410 320 410 372", "trunk")  # rtr-01 G0/0 - sw-core G0/1
    text(548, 336, "802.1Q trunk · all VLANs", 11.5, c["muted"], "600")
    link("M570 418H1090", "trunk")                 # sw-core G0/2 - sw-wh G0/1
    text(830, 408, "802.1Q trunk · VLANs 40, 50, 70, 99", 11.5, c["muted"], "600", "middle")

    cy, card_w, gap = 560, 120, 10
    xs = [30 + i * (card_w + gap) for i in range(len(CORE) + len(WH))]
    for i in range(len(CORE)):
        sx = 266 + i * 41
        ex = xs[i] + card_w / 2
        link(f"M{sx} 464C{sx} 512 {ex} 512 {ex} {cy}", "access")
    for i in range(len(WH)):
        sx = 1170 + i * 60
        ex = xs[len(CORE) + i] + card_w / 2
        link(f"M{sx} 464C{sx} 512 {ex} 512 {ex} {cy}", "access")

    # Routers
    router(460, 150, 360, "rtr-01", "Cisco 2911 · edge router",
           ["G0/0 · 8 subinterfaces, one per VLAN"],
           ["Inter-VLAN", "DHCP relay", "6 ACLs", "NAT"], c["tunnel2"],
           [(812, 206, "G0/1", "end"), (650, 294, "G0/0", "start")])
    router(1006, 150, 200, "isp-rtr", "Cisco 2911 · the ISP",
           ["G0/0 203.0.113.1"], ["Simulated"], c["muted"], [])
    # web-test
    card(1240, 150, 188, 128)
    accent(1240, 150, 188, c["muted"])
    tile("server", 1254, 166, c["muted"], 34)
    text(1298, 184, "web-test", 15, weight="700", family=MONO)
    text(1298, 201, "Server-PT", 11.5, c["muted"])
    text(1254, 224, "198.51.100.10", 11, c["text"], "600", family=MONO)
    text(1254, 240, "A website out on the internet", 11, c["muted"])
    chip(1254, 247, "HTTP", c["muted"])

    # Switches
    switch(250, 372, 320, "sw-core", "Cisco 2960-24TT · office switch",
           ["8 access ports", "2 trunks"],
           [(418, 366, "G0/1", "start"), (562, 410, "G0/2", "end")])
    switch(1090, 372, 300, "sw-wh", "Cisco 2960-24TT · warehouse",
           ["3 access ports", "1 trunk"], [(1084, 410, "G0/1", "end")])

    # End devices
    for i, d in enumerate(CORE + WH):
        device(xs[i], cy, d, card_w)

    # Regions under the devices
    y = cy + 182
    add(f'<path d="M30 {y}H{xs[len(CORE) - 1] + card_w}" stroke="{c["line"]}" stroke-width="2"/>')
    eyebrow(30, y + 18, "Office · on sw-core", c["tunnel2"])
    add(f'<path d="M{xs[len(CORE)]} {y}H{xs[-1] + card_w}" stroke="{c["line"]}" stroke-width="2"/>')
    eyebrow(xs[len(CORE)], y + 18, "Warehouse · on sw-wh", c["tunnel2"])

    # Legend
    y = H - 34
    link(f"M36 {y}h44", "trunk")
    text(92, y + 4, "802.1Q trunk", 12, c["muted"])
    link(f"M200 {y}h44", "access")
    text(256, y + 4, "Access port, one VLAN", 12, c["muted"])
    link(f"M420 {y}h44", "cross")
    text(476, y + 4, "Copper cross-over (router to router, router to server)", 12, c["muted"])
    add(f'<circle cx="840" cy="{y}" r="3.5" fill="{c["allow"]}"/>')
    text(850, y + 4, "Address from DHCP", 12, c["muted"])
    add(f'<circle cx="988" cy="{y}" r="3.5" fill="{c["eyebrow"]}"/>')
    text(998, y + 4, "Fixed address", 12, c["muted"])
    text(W - 36, y + 4, "Fictional company · drawn from the lab file and configs/",
         12, c["muted"], anchor="end")

    add('</svg>')
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    for name, colours in THEMES.items():
        path = OUT / f"lab-{name}.svg"
        path.write_text(build(colours), encoding="utf-8", newline="\n")
        print(f"Wrote {path.name}")
