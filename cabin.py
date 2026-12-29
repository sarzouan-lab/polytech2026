"""Illustrative cabin layout drawing (LOPA style). Not a customer configuration."""


def cabin_svg(title, callouts=(), weighing=False, sheet_label="LAYOUT, ILLUSTRATIVE"):
    W, H = 1200, 330
    LINE, DIM, GRID = "#8fa3b5", "#5f7487", "#1a3044"
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{title}" xmlns="http://www.w3.org/2000/svg" '
         f'font-family="Inter, Archivo, Arial, sans-serif">']
    o.append('<defs><pattern id="hatch" width="5" height="5" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
             '<line x1="0" y1="0" x2="0" y2="5" stroke="#5f7487" stroke-width="1.2"/></pattern>'
             '<clipPath id="sheet"><rect x="0" y="0" width="1200" height="330"/></clipPath></defs>')
    # drawing grid
    for x in range(0, W + 1, 40):
        o.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="{GRID}" stroke-width="1"/>')
    for y in range(10, H, 40):
        o.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="{GRID}" stroke-width="1"/>')
    g = ['<g clip-path="url(#sheet)">']
    # wing roots (run off the sheet)
    g.append(f'<path d="M520 88 L600 -40 L760 -40 L712 88Z M520 212 L600 370 L760 370 L712 212Z" fill="#14293b" stroke="{DIM}" stroke-width="1.2"/>')
    # fuselage: nose, constant section, tail taper
    g.append(f'<path d="M40 150 C46 118 110 88 210 86 L1010 86 C1090 88 1150 122 1178 150 C1150 178 1090 212 1010 214 L210 214 C110 212 46 182 40 150Z" fill="#0c1a27" stroke="{LINE}" stroke-width="2"/>')
    # flight deck
    g.append(f'<path d="M92 126 C120 108 160 98 196 96 L196 204 C160 202 120 192 92 174Z" fill="none" stroke="{DIM}" stroke-width="1.2"/>')
    g.append(f'<rect x="150" y="122" width="16" height="18" rx="3" fill="none" stroke="{DIM}"/><rect x="150" y="160" width="16" height="18" rx="3" fill="none" stroke="{DIM}"/>')
    g.append(f'<line x1="196" y1="96" x2="196" y2="204" stroke="{LINE}" stroke-width="1.5"/>')
    # centreline
    g.append(f'<line x1="20" y1="150" x2="1195" y2="150" stroke="{DIM}" stroke-width="0.8" stroke-dasharray="14 4 2 4"/>')

    def seat(x, y, w, h, fill):
        g.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{fill}"/>'
                 f'<rect x="{x + w - 3}" y="{y}" width="3" height="{h}" rx="1" fill="#0c1a27" opacity="0.45"/>')

    def block(x0, n, pitch, groups, w, h, fill):
        for r in range(n):
            for y0, k in groups:
                for s in range(k):
                    seat(x0 + r * pitch, y0 + s * (h + 2), w, h, fill)
        return x0 + n * pitch

    def monument(x, w, label):
        for y in (90, 180):
            g.append(f'<rect x="{x}" y="{y}" width="{w}" height="30" fill="url(#hatch)" stroke="{LINE}" stroke-width="1.2"/>')
        g.append(f'<text x="{x + w / 2}" y="154" text-anchor="middle" font-size="9" fill="{LINE}">{label}</text>')

    def door(x, n):
        g.append(f'<rect x="{x - 9}" y="83" width="18" height="6" fill="#10202e" stroke="{LINE}" stroke-width="1"/>'
                 f'<rect x="{x - 9}" y="211" width="18" height="6" fill="#10202e" stroke="{LINE}" stroke-width="1"/>'
                 f'<path d="M{x} 76 l-5 -8 h10z M{x} 224 l-5 8 h10z" fill="{LINE}"/>'
                 f'<text x="{x}" y="62" text-anchor="middle" font-size="9" fill="{LINE}">{n}L</text>'
                 f'<text x="{x}" y="246" text-anchor="middle" font-size="9" fill="{LINE}">{n}R</text>')

    def divider(x):
        g.append(f'<line x1="{x}" y1="89" x2="{x}" y2="121" stroke="#ffffff" stroke-width="2.4"/>'
                 f'<line x1="{x}" y1="133" x2="{x}" y2="167" stroke="#ffffff" stroke-width="2.4"/>'
                 f'<line x1="{x}" y1="179" x2="{x}" y2="211" stroke="#ffffff" stroke-width="2.4"/>')

    door(212, 1); monument(224, 22, "G1")
    xa0 = 256
    xa1 = block(xa0, 4, 26, [(92, 1), (131, 2), (192, 1)], 20, 16, "#b9c52f")
    divider(xa1 + 2)
    xb0 = xa1 + 10
    xb1 = block(xb0, 4, 19, [(90, 2), (131, 3), (184, 2)], 13, 11, "#6fa8e6")
    divider(xb1 + 1)
    monument(xb1 + 8, 22, "L"); door(xb1 + 19, 2)
    xc0 = xb1 + 38
    x = block(xc0, 13, 15, [(89, 2), (129, 4), (191, 2)], 10, 9, "#dfe6ec")
    monument(x + 3, 22, "L"); door(x + 14, 3)
    x = block(x + 33, 17, 15, [(89, 2), (129, 4), (191, 2)], 10, 9, "#dfe6ec")
    xc1 = x
    monument(x + 3, 24, "G4"); door(x + 15, 4)

    # zone dimensions
    def dim(x1, x2, label):
        g.append(f'<line x1="{x1}" y1="30" x2="{x2}" y2="30" stroke="{LINE}" stroke-width="1"/>'
                 f'<path d="M{x1} 24 v12 M{x2} 24 v12" stroke="{LINE}" stroke-width="1"/>'
                 f'<path d="M{x1} 30 l7 -3 v6z M{x2} 30 l-7 -3 v6z" fill="{LINE}"/>'
                 f'<line x1="{x1}" y1="36" x2="{x1}" y2="84" stroke="{DIM}" stroke-width="0.7" stroke-dasharray="3 3"/>'
                 f'<line x1="{x2}" y1="36" x2="{x2}" y2="84" stroke="{DIM}" stroke-width="0.7" stroke-dasharray="3 3"/>'
                 f'<rect x="{(x1 + x2) / 2 - len(label) * 3.3 - 6}" y="22" width="{len(label) * 6.6 + 12}" height="16" fill="#10202e"/>'
                 f'<text x="{(x1 + x2) / 2}" y="34" text-anchor="middle" font-size="10.5" font-weight="600" letter-spacing="0.6" fill="#dfe6ec">{label}</text>')
    dim(xa0 - 2, xa1, "ZONE A"); dim(xb0 - 2, xb1 - 2, "ZONE B"); dim(xc0 - 2, xc1 - 2, "ZONE C")

    # frame station ruler
    g.append(f'<line x1="200" y1="268" x2="1020" y2="268" stroke="{DIM}" stroke-width="1"/>')
    for i, x in enumerate(range(200, 1021, 20)):
        big = i % 5 == 0
        g.append(f'<line x1="{x}" y1="268" x2="{x}" y2="{276 if big else 272}" stroke="{DIM}" stroke-width="1"/>')
        if big:
            g.append(f'<text x="{x}" y="288" text-anchor="middle" font-size="8.5" fill="{DIM}">FR {10 + i * 2}</text>')

    if weighing:
        for (x, y) in ((118, 150), (640, 52), (640, 248)):
            g.append(f'<rect x="{x - 20}" y="{y - 13}" width="40" height="26" fill="#b9c52f" fill-opacity="0.18" stroke="#b9c52f" stroke-width="1.6"/>'
                     f'<path d="M{x - 8} {y} h16 M{x} {y - 6} v12" stroke="#b9c52f" stroke-width="1.6"/>')

    # callout balloons with leaders
    for n, (cx, cy, tx, ty) in enumerate(callouts, 1):
        g.append(f'<line x1="{cx}" y1="{cy}" x2="{tx}" y2="{ty}" stroke="#b9c52f" stroke-width="1.2"/>'
                 f'<circle cx="{tx}" cy="{ty}" r="2.6" fill="#b9c52f"/>'
                 f'<circle cx="{cx}" cy="{cy}" r="11" fill="#b9c52f"/>'
                 f'<text x="{cx}" y="{cy + 4}" text-anchor="middle" font-size="12" font-weight="700" fill="#10202e">{n}</text>')

    # title block
    g.append(f'<g font-size="8.5" fill="{LINE}"><rect x="1030" y="262" width="158" height="56" fill="#10202e" stroke="{LINE}" stroke-width="1.2"/>'
             f'<line x1="1030" y1="282" x2="1188" y2="282" stroke="{LINE}"/><line x1="1030" y1="300" x2="1188" y2="300" stroke="{LINE}"/><line x1="1120" y1="282" x2="1120" y2="318" stroke="{LINE}"/>'
             f'<text x="1036" y="276" font-weight="700" fill="#dfe6ec">{sheet_label}</text>'
             f'<text x="1036" y="295">POLYTECH AERO SUPPORT</text><text x="1126" y="295">DAO 08-Q-02</text>'
             f'<text x="1036" y="313">SCALE: NONE</text><text x="1126" y="313">SHEET 1 OF 1</text></g>')
    g.append('</g>')
    return "".join(o + g) + "</svg>"


def trend_svg(title=""):
    """Illustrative engine trend chart (not customer data)."""
    import math
    W, H = 1200, 330
    o = [f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{title}" xmlns="http://www.w3.org/2000/svg" font-family="Inter, Arial, sans-serif">']
    for x in range(0, W + 1, 40):
        o.append(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="#1a3044"/>')
    for y in range(10, H, 40):
        o.append(f'<line x1="0" y1="{y}" x2="{W}" y2="{y}" stroke="#1a3044"/>')
    o.append('<line x1="70" y1="290" x2="1150" y2="290" stroke="#8fa3b5" stroke-width="1.5"/><line x1="70" y1="30" x2="70" y2="290" stroke="#8fa3b5" stroke-width="1.5"/>')
    o.append('<line x1="70" y1="88" x2="1150" y2="88" stroke="#f5a623" stroke-width="1.5" stroke-dasharray="8 6"/><text x="1145" y="80" text-anchor="end" font-size="13" fill="#f5a623">ALERT LIMIT</text>')
    def line(col, base, slope, amp, ph, w=2.6):
        pts = []
        for i in range(0, 91):
            x = 70 + i * 12
            y = base - slope * i + amp * math.sin(i * 0.55 + ph) + amp * 0.5 * math.sin(i * 1.7 + ph * 2)
            pts.append(f"{x},{y:.1f}")
        o.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linejoin="round"/>')
    line("#6fa8e6", 250, 0.55, 7, 0.4); line("#b9c52f", 205, 1.15, 6, 1.9); line("#dfe6ec", 270, 0.2, 5, 3.1, 2)
    for x, lab in ((90, "EGT MARGIN"), (300, "FUEL FLOW"), (500, "VIBRATION")):
        pass
    o.append('<g font-size="13" fill="#dfe6ec"><rect x="92" y="40" width="14" height="4" fill="#b9c52f"/><text x="114" y="46">EGT DEVIATION</text><rect x="262" y="40" width="14" height="4" fill="#6fa8e6"/><text x="284" y="46">FUEL FLOW</text><rect x="402" y="40" width="14" height="4" fill="#dfe6ec"/><text x="424" y="46">VIBRATION</text></g>')
    o.append('<text x="610" y="316" text-anchor="middle" font-size="12" fill="#8fa3b5">FLIGHTS (ILLUSTRATIVE DATA)</text>')
    return "".join(o) + "</svg>"
