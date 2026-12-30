"""1:1 technical drawing of the Maggic-series auto pen (manufacturer drawing 2026-01-05),
with the Yezret label zone. Units: mm. Feature positions not dimensioned by the manufacturer
are measured from the drawing (marked 'ref.'). Colours, ribs and window shape follow the photos
of the real pen (2026-12-30)."""
from paths import HERE,ROOT
BLUE, MINT, RED, NAVY, INK, MUTE = '#2f6fd0', '#17b897', '#e0103a', '#1b3a8a', '#1d1d1f', '#6e6e73'
PENBLUE, CAPBLUE, KNOB, GREY = '#6c9fe0', '#6c9fe0', '#6396da', '#c4c5c5'
LBL_X0, LBL_LEN, LBL_AROUND = 64.0, 44.0, 52.0      # label: starts 64 mm from the cap tip, 44 mm long, 52 mm around
o = []
def txt(s, x, y, size=3.2, fill=INK, anchor='middle', weight=500, rot=0):
    r = f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="Manrope, Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{r}>{s}</text>'
def hdim(x1, x2, y, label, ext_from=None, size=3.0):
    s = [f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{INK}" stroke-width="0.18"/>',
         f'<path d="M{x1},{y} l2.2,-0.8 v1.6z M{x2},{y} l-2.2,-0.8 v1.6z" fill="{INK}"/>',
         txt(label, (x1 + x2) / 2, y - 1.2, size)]
    if ext_from is not None:
        for x in (x1, x2):
            s.append(f'<line x1="{x}" y1="{ext_from}" x2="{x}" y2="{y + (1.5 if y > ext_from else -1.5)}" stroke="{INK}" stroke-width="0.12"/>')
    return ''.join(s)
def vdim(x, y1, y2, label, ext_from=None, size=3.0):
    s = [f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{INK}" stroke-width="0.18"/>',
         f'<path d="M{x},{y1} l-0.8,2.2 h1.6z M{x},{y2} l-0.8,-2.2 h1.6z" fill="{INK}"/>',
         txt(label, x + 1.4, (y1 + y2) / 2 + 1.1, size, anchor='start')]
    if ext_from is not None:
        for y in (y1, y2):
            s.append(f'<line x1="{ext_from}" y1="{y}" x2="{x + 1.5}" y2="{y}" stroke="{INK}" stroke-width="0.12"/>')
    return ''.join(s)
def knurl(x1, x2, cy, r):
    s = [f'<rect x="{x1}" y="{cy - r}" width="{x2 - x1}" height="{2 * r}" fill="{KNOB}" stroke="{INK}" stroke-width="0.2"/>']
    yy = cy - r + 0.7
    while yy < cy + r - 0.4:
        s.append(f'<line x1="{x1}" y1="{yy:.2f}" x2="{x2}" y2="{yy:.2f}" stroke="#3f6cab" stroke-width="0.22"/>'); yy += 0.9
    return ''.join(s)
def body(x, cy, with_label=True):
    """pen body, left end at x (61.4 in the assembled view): 100.55 long"""
    r = 9.25; s = []
    s.append(f'<rect x="{x}" y="{cy - r}" width="77.6" height="{2 * r}" fill="{PENBLUE}" stroke="{INK}" stroke-width="0.25"/>')
    s.append(f'<path d="M{x},{cy - 1.4} h1.0 v2.8 h-1.0" fill="none" stroke="{INK}" stroke-width="0.2"/>')        # locating notch
    for yy in (cy - r, cy + r):                                                                               # snap grooves
        s.append(f'<path d="M{x + 29.4},{yy} q0.7,{0.5 if yy < cy else -0.5} 1.4,0" fill="none" stroke="{INK}" stroke-width="0.2"/>')
    if with_label:
        lx = x + (LBL_X0 - 61.4)
        s.append(f'<rect x="{lx}" y="{cy - r}" width="{LBL_LEN}" height="{2 * r}" fill="#fff" stroke="{INK}" stroke-width="0.2"/>')
        s.append(f'<svg x="{lx}" y="{cy - r}" width="{LBL_LEN}" height="{2 * r}" viewBox="0 11.5 44 29" preserveAspectRatio="none">{LABEL}</svg>')
        s.append(f'<rect x="{lx}" y="{cy - r}" width="{LBL_LEN}" height="{2 * r}" fill="url(#shade)"/>')
    wx = x + 51.1                                                                                              # dose window 51.1-70.9 from body end
    s.append(f'<rect x="{wx + 7.6}" y="{cy - 1.15}" width="7.9" height="2.3" rx="0.35" fill="#5d8fd2" stroke="{INK}" stroke-width="0.18"/>')   # pointer groove
    s.append(f'<rect x="{wx}" y="{cy - 5.2}" width="8.4" height="10.4" rx="1.7" fill="#5d8fd2" stroke="{INK}" stroke-width="0.25"/>')
    s.append(f'<rect x="{wx + 1.5}" y="{cy - 3.7}" width="5.5" height="7.4" rx="0.7" fill="#f1f1ee" stroke="{INK}" stroke-width="0.2"/>')
    s.append(txt('0', wx + 3.5, cy + 1.5, 4.2, INK, 'middle', 500) + f'<path d="M{wx + 5.3},{cy} h1.7" stroke="{INK}" stroke-width="0.3"/>')
    s.append(f'<rect x="{x + 77.6}" y="{cy - 9.5}" width="4.0" height="19" fill="{KNOB}" stroke="{INK}" stroke-width="0.2"/>')
    s.append(knurl(x + 81.6, x + 95.4, cy, 9.6))
    s.append(f'<path d="M{x + 95.4},{cy - 8.35} h4.6 q0.55,0 0.55,0.6 v15.5 q0,0.6 -0.55,0.6 h-4.6z" fill="{GREY}" stroke="{INK}" stroke-width="0.2"/>')
    return ''.join(s)
def cap(x, cy):
    r = 9.25
    return (f'<path d="M{x + 60},{cy - r} H{x + 2.2} Q{x},{cy - r} {x},{cy - r + 2.2} V{cy + r - 2.2} Q{x},{cy + r} {x + 2.2},{cy + r} H{x + 60}z" fill="{CAPBLUE}" stroke="{INK}" stroke-width="0.25"/>'
            f'<rect x="{x + 3.6}" y="{cy - 0.7}" width="4" height="1.4" rx="0.7" fill="#7badea" stroke="{INK}" stroke-width="0.15"/>')
def holder(x, cy, exposed=True):
    """cartridge holder, needle end at x, pointing left. 65.55 long; 6.7 of it sits inside the body"""
    s = [f'<rect x="{x}" y="{cy - 4.5}" width="7.4" height="9" fill="{GREY}" stroke="{INK}" stroke-width="0.2"/>']
    yy = x + 0.8
    while yy < x + 7.2:
        s.append(f'<line x1="{yy:.2f}" y1="{cy - 4.5}" x2="{yy + 0.4:.2f}" y2="{cy + 4.5}" stroke="#8a9099" stroke-width="0.15"/>'); yy += 0.8
    s.append(f'<path d="M{x + 7.4},{cy - 5.6} L{x + 9.1},{cy - 6.8} H{x + 57.5} V{cy + 6.8} H{x + 9.1} L{x + 7.4},{cy + 5.6}z" fill="#d3d4d4" stroke="{INK}" stroke-width="0.25"/>')
    s.append(f'<rect x="{x + 12.75}" y="{cy - 3.75}" width="39" height="7.5" rx="1.6" fill="#cfe0fb" stroke="{INK}" stroke-width="0.2"/>')   # inspection window
    s.append(f'<rect x="{x + 57.5}" y="{cy - 9.2}" width="1.4" height="18.4" fill="{GREY}" stroke="{INK}" stroke-width="0.2"/>')
    return ''.join(s)

W, H = 297, 210
LABEL = open(ROOT+'brand/pen-label-en.svg').read().split('>', 1)[1].rsplit('</svg>', 1)[0]
o.append('<defs><linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.16"/><stop offset="0.35" stop-color="#000" stop-opacity="0"/><stop offset="0.7" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity="0.22"/></linearGradient></defs>')
o.append(f'<rect width="{W}" height="{H}" fill="#fff"/>')
o.append(f'<rect x="5" y="5" width="{W - 10}" height="{H - 10}" fill="none" stroke="{INK}" stroke-width="0.35"/>')
o.append(txt('Yezret pen · Maggic-series 3 mL auto pen · dimensions', 12, 15, 5.2, INK, 'start', 800))
o.append(txt('Redrawn 1:1 from the manufacturer drawing of 2026-01-05; look from photos of the real pen, 2026-12-30. Dimensions in mm; ± values are the manufacturer\'s tolerances; "ref." = measured from the drawing.', 12, 21, 2.7, MUTE, 'start'))

# 1 · assembled with cap
X0, CY = 20, 52
o.append(txt('A  Assembled pen with cap', 12, 29, 3.4, NAVY, 'start', 700))
o.append(holder(X0 + 60 - 57.5 + 1.4, CY, False) if False else '')
o.append(cap(X0, CY)); o.append(f'<rect x="{X0 + 60}" y="{CY - 9.2}" width="1.4" height="18.4" fill="{GREY}" stroke="{INK}" stroke-width="0.2"/>')
o.append(body(X0 + 61.4, CY))
o.append(hdim(X0, X0 + 161.95, CY - 15, '161.95 ± 1.00', CY - 10))
o.append(hdim(X0, X0 + 60, CY + 15, 'cap 60.00 ± 0.60', CY + 10))
o.append(hdim(X0 + 61.4, X0 + 161.95, CY + 22, 'body 100.55 ± 1.00', CY + 10))
o.append(vdim(X0 + 166, CY - 9.6, CY + 9.6, 'Ø 18.86 ± 0.60 (max.)', X0 + 158))
o.append(hdim(X0 + 61.4 + 51.1, X0 + 61.4 + 66.6, CY - 22, 'dose window + pointer ref.', None, 2.4))
o.append(f'<line x1="{X0 + 112.5}" y1="{CY - 22}" x2="{X0 + 112.5}" y2="{CY - 4.5}" stroke="{INK}" stroke-width="0.1" stroke-dasharray="0.6 0.5"/><line x1="{X0 + 128.0}" y1="{CY - 22}" x2="{X0 + 128.0}" y2="{CY - 4.5}" stroke="{INK}" stroke-width="0.1" stroke-dasharray="0.6 0.5"/>')
o.append(hdim(X0 + LBL_X0, X0 + LBL_X0 + LBL_LEN, CY + 29, f'label zone {LBL_LEN:.0f} (64.0–108.0 from tip)', CY + 10, 2.6))

# 2 · without cap, holder exposed (needle thread at the left)
CY2 = 108; X2 = 20 + 2.55
o.append(txt('B  Pen without cap (cartridge holder exposed, needle end left)', 12, 86, 3.4, NAVY, 'start', 700))
o.append(holder(X2, CY2)); o.append(body(X2 + 58.85, CY2))
o.append(hdim(X2, X2 + 58.85 + 100.55, CY2 - 15, '159.40 ref. (100.55 + 65.55 − 6.70 inside the body)', CY2 - 10, 2.6))
o.append(hdim(X2, X2 + 58.85 + 6.7, CY2 + 14, 'cartridge holder 65.55 ± 0.60', CY2 + 7, 2.6))
o.append(hdim(X2 + 12.75, X2 + 51.75, CY2 + 21, 'inspection window ref. 39 × 7.5', CY2 + 4, 2.4))
o.append(txt('needle thread Ø 9 ref.', X2 - 1, CY2 + 9.5, 2.3, MUTE, 'start'))

# 3 · label, flat
LX, LY = 20, 143
o.append(txt(f'C  Pen label, flat: {LBL_LEN:.0f} × {LBL_AROUND:.0f} mm', 12, 137, 3.4, NAVY, 'start', 700))
_lab=open(ROOT+'brand/pen-label-en.svg').read().split('>',1)[1].rsplit('</svg>',1)[0]
o.append(f'<svg x="{LX}" y="{LY}" width="{LBL_LEN}" height="{LBL_AROUND}" viewBox="0 0 {LBL_LEN} {LBL_AROUND}">{_lab}</svg>')
o.append(f'<rect x="{LX}" y="{LY}" width="{LBL_LEN}" height="{LBL_AROUND}" fill="none" stroke="{INK}" stroke-width="0.2" stroke-dasharray="1 0.6"/>')
o.append(hdim(LX, LX + LBL_LEN, LY + LBL_AROUND + 5, f'{LBL_LEN:.0f} along the pen', LY + LBL_AROUND, 2.6))
o.append(vdim(LX + LBL_LEN + 4, LY, LY + LBL_AROUND, f'{LBL_AROUND:.0f} around', LX + LBL_LEN, 2.6))
notes = ['Body Ø 18.50 → circumference 58.1 mm. The label wraps 52 mm, leaving a 6 mm',
         'gap on the back; the front centre line runs through the dose window.',
         'Starts 2.6 mm after the cap ring and stops 4.5 mm before the dose window,',
         'so it never covers the window, the knob or the cap joint.',
         'Front band (visible from the front, ≈ 26 mm): name, INN, strength.',
         'Side bands: storage, Rx, lot and expiry, QR to yezret.eu/verify.',
         'Material: white PP film, permanent adhesive, 4-colour + varnish.',
         'Lot and expiry are printed on the line (thermal transfer or laser).',
         'Cap fitted on the cartridge holder: 68.10 ± 0.60.']
for i, n in enumerate(notes):
    o.append(txt(n, 92, LY + 6 + i * 4.6, 2.7, INK if i < 4 else MUTE, 'start'))

# 4 · parts
o.append(txt('D  Parts (1:1)', 205, 132, 3.4, NAVY, 'start', 700))
o.append(f'<g transform="translate(215,141) rotate(90)">{cap(0, 0)}</g>')
o.append(txt('cap', 215, 138.5, 2.6, MUTE)); o.append(txt('60.00 × Ø18.50', 226, 176, 2.3, MUTE, 'start', rot=-90))
o.append(f'<g transform="translate(255,140) rotate(90)">{holder(0, 0)}</g>')
o.append(txt('cartridge holder', 255, 138.5, 2.6, MUTE)); o.append(txt('65.55 × Ø18.50 · window 39 × 7.5', 266, 196, 2.3, MUTE, 'start', rot=-90))

svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}mm" height="{H}mm">{"".join(o)}</svg>\n'
open(ROOT+'brand/pen-drawing.svg', 'w').write(svg)
print('ok')
