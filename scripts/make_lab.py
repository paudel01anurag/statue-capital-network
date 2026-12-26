"""Draw the Packet Tracer lab as a light and a dark SVG, in a blueprint style.

Every device, model, port and address comes from the lab file and the saved
configurations in configs/. The Packet Tracer screenshot itself is
assets/lab-topology.png.

Writes  assets/lab-light.svg
        assets/lab-dark.svg

Run:   python scripts/make_lab.py
"""

from make_network import ICONS, MONO, OUT, SANS

W, H = 1480, 840

ICONS = dict(ICONS)
ICONS["laptop"] = ('<rect x="4" y="4" width="12" height="8.5" rx="1.4"/>'
                   '<path d="M2 15.5h16l-1.2-2.4H3.2z"/>')

THEMES = {
    "light": dict(
        bg="#f4f7fb", grid="#e2e9f2", grid2="#cdd9e7", card="#ffffff", head="#0b3a5e",
        border="#2b4c6f", line="#b7c6d8", text="#0d2238", muted="#4f6680", faint="#6b819a",
        accent="#0284c7", on_head="#ffffff", on_vlan="#ffffff", link="#2b4c6f",
        cross="#0284c7", dhcp="#15803d", fixed="#6b819a",
        finance="#2563eb", cs="#0891b2", office="#4f46e5", servers="#059669",
        mgmt="#7c3aed", warehouse="#d97706", security="#e11d48", guest="#64748b",
    ),
    "dark": dict(
        bg="#0a2342", grid="#0f2d52", grid2="#173b68", card="#0d2a4c", head="#049fd9",
        border="#5d8cc4", line="#2c5283", text="#eaf2fc", muted="#a9c0dc", faint="#7fa0c6",
        accent="#38bdf8", on_head="#03192e", on_vlan="#03192e", link="#a9c0dc",
        cross="#38bdf8", dhcp="#4ade80", fixed="#7fa0c6",
        finance="#60a5fa", cs="#22d3ee", office="#a5b4fc", servers="#34d399",
        mgmt="#c4b5fd", warehouse="#fbbf24", security="#fb7185", guest="#94a3b8",
    ),
}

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
    ("guest-test", "PC-PT", "wifi", 99, "172.20.0.2", "DHCP", "Fa0/3"),
]


def build(c):
    out = []
    add = out.append

    def text(x, y, s, size=12, fill=None, weight="400", anchor="start", family=None, spacing=None):
        extra = f' font-family="{family}"' if family else ""
        extra += f' letter-spacing="{spacing}"' if spacing else ""
        add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill or c["text"]}" text-anchor="{anchor}"{extra}>{s}</text>')

    def label(x, y, s, fill=None, anchor="start", size=10):
        text(x, y, s.upper(), size, fill or c["faint"], "700", anchor, MONO, "1")

    def icon(name, x, y, colour, size=20, width=1.6):
        scale = size / 20
        add(f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{colour}" '
            f'stroke-width="{width / scale}" stroke-linecap="round" stroke-linejoin="round">'
            f'{ICONS[name]}</g>')

    def box(x, y, w, h, head_col, head_h=30):
        add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{c["card"]}" '
            f'stroke="{c["border"]}" stroke-width="1.4"/>')
        add(f'<path d="M{x} {y + 3}a3 3 0 013-3h{w - 6}a3 3 0 013 3v{head_h - 3}h-{w}z" '
            f'fill="{head_col}"/>')
        # Corner ticks, like an engineering drawing
        for cx, cy, dx, dy in ((x - 5, y - 5, 1, 1), (x + w + 5, y - 5, -1, 1),
                               (x - 5, y + h + 5, 1, -1), (x + w + 5, y + h + 5, -1, -1)):
            add(f'<path d="M{cx} {cy + 7 * dy}V{cy}H{cx + 7 * dx}" fill="none" '
                f'stroke="{c["faint"]}" stroke-width="1"/>')

    def tag(x, y, s, colour):
        w = round(len(s) * 6.6 + 14)
        add(f'<rect x="{x}" y="{y}" width="{w}" height="19" rx="2" fill="none" '
            f'stroke="{colour}" stroke-width="1.1"/>')
        text(x + 7, y + 13.5, s, 10.5, colour, "600", family=MONO)
        return w

    def link(d, kind):
        if kind == "trunk":
            add(f'<path d="{d}" fill="none" stroke="{c["link"]}" stroke-width="4.5"/>')
            add(f'<path d="{d}" fill="none" stroke="{c["bg"]}" stroke-width="1.4"/>')
        elif kind == "cross":
            add(f'<path d="{d}" fill="none" stroke="{c["cross"]}" stroke-width="2" '
                f'stroke-dasharray="8 5"/>')
        else:
            add(f'<path d="{d}" fill="none" stroke="{c["link"]}" stroke-opacity="0.8" '
                f'stroke-width="1.5"/>')

    def port(x, y, s, anchor="start"):
        tw = len(s) * 6.4 + 8
        bx = x if anchor == "start" else x - tw
        add(f'<rect x="{bx}" y="{y - 11}" width="{tw}" height="15" fill="{c["bg"]}" '
            f'stroke="{c["line"]}"/>')
        text(bx + 4, y, s, 10, c["muted"], "700", family=MONO)

    def node(x, y, w, h, name, model, ic, head_col, lines, tags):
        box(x, y, w, h, head_col, 32)
        icon(ic, x + 10, y + 7, c["on_head"], 18, 1.8)
        text(x + 36, y + 21, name, 14, c["on_head"], "700", family=MONO)
        text(x + w - 10, y + 21, model, 11, c["on_head"], "600", "end", MONO)
        for i, s in enumerate(lines):
            text(x + 12, y + 52 + 16 * i, s, 11, c["muted"], family=MONO)
        tx = x + 12
        for s in tags:
            tx += tag(tx, y + h - 28, s, c["accent"]) + 6

    def device(x, y, d, w=120, h=150):
        name, model, ic, vlan, ip, how, p = d
        col = c[VLAN_COL[vlan]]
        box(x, y, w, h, col, 26)
        icon(ic, x + 8, y + 5, c["on_vlan"], 16, 1.8)
        text(x + w - 8, y + 18, f"VLAN {vlan}", 10.5, c["on_vlan"], "700", "end", MONO)
        text(x + 10, y + 48, name, 12.5, weight="700", family=MONO)
        text(x + 10, y + 64, model, 10.5, c["faint"], family=MONO)
        add(f'<path d="M{x + 10} {y + 75}h{w - 20}" stroke="{c["line"]}" '
            f'stroke-dasharray="2 3"/>')
        text(x + 10, y + 93, ip, 11, c["text"], "600", family=MONO)
        dot = c["dhcp"] if how == "DHCP" else c["fixed"]
        add(f'<rect x="{x + 10}" y="{y + 102}" width="7" height="7" fill="{dot}"/>')
        text(x + 22, y + 109, how, 10.5, c["muted"], family=MONO)
        text(x + 10, y + 135, p, 10.5, c["faint"], "700", family=MONO)

    add(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" '
        f'height="{H}" font-family="{SANS}" role="img" '
        f'aria-label="Statue Capital Inc. lab topology, as built in Cisco Packet Tracer">')
    add('<title>Statue Capital Inc. lab topology, as built in Cisco Packet Tracer</title>')
    add(f'''<defs>
<pattern id="g1" width="20" height="20" patternUnits="userSpaceOnUse"><path d="M20 0H0V20" fill="none" stroke="{c["grid"]}" stroke-width="1"/></pattern>
<pattern id="g2" width="100" height="100" patternUnits="userSpaceOnUse"><rect width="100" height="100" fill="url(#g1)"/><path d="M100 0H0V100" fill="none" stroke="{c["grid2"]}" stroke-width="1"/></pattern>
</defs>''')

    # Background: drawing sheet with a grid and a double frame
    add(f'<rect width="{W}" height="{H}" fill="{c["bg"]}"/>')
    add(f'<rect width="{W}" height="{H}" fill="url(#g2)"/>')
    add(f'<rect x="10" y="10" width="{W - 20}" height="{H - 20}" fill="none" '
        f'stroke="{c["border"]}" stroke-width="1.6"/>')
    add(f'<rect x="16" y="16" width="{W - 32}" height="{H - 32}" fill="none" '
        f'stroke="{c["border"]}" stroke-width="0.6"/>')

    # Title block
    add(f'<rect x="16" y="16" width="{W - 32}" height="96" fill="{c["bg"]}" '
        f'stroke="{c["border"]}" stroke-width="0.6"/>')
    label(36, 42, "Statue Capital Inc.  /  lab topology  /  as built 26 Dec 2026", c["accent"])
    text(36, 74, "LAB TOPOLOGY", 26, weight="800", family=MONO, spacing="2")
    text(36, 98, "One test device per VLAN, two switches, the edge router, and a second router "
         "with a web server standing in for the internet.", 12.5, c["muted"])
    bx = W - 16 - 330
    add(f'<rect x="{bx}" y="16" width="330" height="96" fill="{c["head"]}"/>')
    label(bx + 20, 42, "Built in", c["on_head"])
    text(bx + 20, 70, "Cisco Packet Tracer", 21, c["on_head"], "800")
    text(bx + 20, 94, "Simulation · configured by hand in IOS", 12, c["on_head"], "600")

    # Simulated internet region
    rx, ry, rw, rh = 990, 132, 454, 186
    add(f'<rect x="{rx}" y="{ry}" width="{rw}" height="{rh}" fill="none" '
        f'stroke="{c["cross"]}" stroke-width="1.2" stroke-dasharray="10 6"/>')
    add(f'<rect x="{rx + 12}" y="{ry - 9}" width="236" height="18" fill="{c["bg"]}"/>')
    label(rx + 18, ry + 4, "Simulated internet · RFC 5737", c["cross"])

    # Links first, so boxes sit on top
    link("M820 214H1006", "cross")
    text(913, 204, "203.0.113.0/30", 11, c["muted"], "700", "middle", MONO)
    link("M1206 214H1240", "cross")
    link("M640 270V322H410V372", "trunk")
    text(660, 316, "802.1Q TRUNK · ALL VLANS", 10.5, c["muted"], "700", family=MONO)
    link("M570 418H1090", "trunk")
    text(830, 408, "802.1Q TRUNK · VLANS 40 50 70 99", 10.5, c["muted"], "700", "middle", MONO)

    cy, card_w, gap = 556, 120, 10
    xs = [30 + i * (card_w + gap) for i in range(len(CORE) + len(WH))]
    for i in range(len(CORE)):
        sx = 266 + i * 41
        ex = xs[i] + card_w / 2
        link(f"M{sx} 464V{528 - i * 7 if ex > sx else 486 + i * 7}H{ex}V{cy}", "access")
    for i in range(len(WH)):
        sx = 1170 + i * 60
        ex = xs[len(CORE) + i] + card_w / 2
        link(f"M{sx} 464V{486 + i * 14}H{ex}V{cy}", "access")

    # Routers and the internet server
    node(460, 150, 360, 120, "rtr-01", "Cisco 2911", "router", c["head"],
         ["G0/0  8 subinterfaces, one per VLAN", "G0/1  203.0.113.2  (public)"],
         ["INTER-VLAN", "DHCP RELAY", "6 ACLS", "NAT"])
    node(1006, 150, 200, 120, "isp-rtr", "2911", "router", c["faint"],
         ["G0/0  203.0.113.1", "G0/1  198.51.100.1"], ["SIMULATED"])
    node(1240, 150, 188, 120, "web-test", "Server-PT", "server", c["faint"],
         ["198.51.100.10", "a website"], ["HTTP"])

    # Switches
    node(250, 372, 320, 92, "sw-core", "2960-24TT", "switch", c["head"],
         ["office switch"], ["8 ACCESS", "2 TRUNKS"])
    node(1090, 372, 300, 92, "sw-wh", "2960-24TT", "switch", c["head"],
         ["warehouse switch"], ["3 ACCESS", "1 TRUNK"])

    # Port labels on top of the links
    port(812, 208, "G0/1", "end")
    port(648, 292, "G0/0")
    port(418, 362, "G0/1")
    port(578, 412, "G0/2")
    port(1082, 412, "G0/1", "end")

    # End devices
    for i, d in enumerate(CORE + WH):
        device(xs[i], cy, d, card_w)

    # Group rules under the devices
    y = cy + 168
    add(f'<path d="M30 {y}H{xs[len(CORE) - 1] + card_w}" stroke="{c["border"]}" stroke-width="1.2"/>')
    label(30, y + 18, "Office · access ports on sw-core", c["accent"])
    add(f'<path d="M{xs[len(CORE)]} {y}H{xs[-1] + card_w}" stroke="{c["border"]}" stroke-width="1.2"/>')
    label(xs[len(CORE)], y + 18, "Warehouse · on sw-wh", c["accent"])

    # Legend strip
    y = H - 40
    add(f'<path d="M16 {y - 22}H{W - 16}" stroke="{c["border"]}" stroke-width="0.6"/>')
    link(f"M36 {y}h44", "trunk")
    text(92, y + 4, "802.1Q trunk", 11.5, c["muted"], family=MONO)
    link(f"M212 {y}h44", "access")
    text(268, y + 4, "Access port", 11.5, c["muted"], family=MONO)
    link(f"M380 {y}h44", "cross")
    text(436, y + 4, "Copper cross-over", 11.5, c["muted"], family=MONO)
    add(f'<rect x="596" y="{y - 4}" width="8" height="8" fill="{c["dhcp"]}"/>')
    text(612, y + 4, "DHCP address", 11.5, c["muted"], family=MONO)
    add(f'<rect x="726" y="{y - 4}" width="8" height="8" fill="{c["fixed"]}"/>')
    text(742, y + 4, "Fixed address", 11.5, c["muted"], family=MONO)
    text(W - 36, y + 4, "Fictional company · drawn from the lab file and configs/", 11.5,
         c["muted"], anchor="end", family=MONO)

    add('</svg>')
    return "\n".join(out) + "\n"


if __name__ == "__main__":
    for name, colours in THEMES.items():
        path = OUT / f"lab-{name}.svg"
        path.write_text(build(colours), encoding="utf-8", newline="\n")
        print(f"Wrote {path.name}")
