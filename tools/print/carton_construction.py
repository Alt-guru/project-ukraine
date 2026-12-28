"""Construction drawing for the 2-pen Yezret carton and its insert. 440 x 310 mm sheet, 1:1 except the 2:1 section."""
from paths import HERE,ROOT
INK, MUTE, BLUE, NAVY, MINT, RED = '#1d1d1f', '#6e6e73', '#2f6fd0', '#1b3a8a', '#17b897', '#e0103a'
CUT, CREASE, GLUE = INK, BLUE, '#f6c343'
# pen envelope (manufacturer max.) and chosen clearances
PEN_L, PEN_D = 162.95, 19.46
# carton panels (crease-to-crease), mm
G, D, W, H = 12, 26, 48.5, 171
TUCK, TONGUE, DUST = D, 13, 20
# insert: folded board tube, 170 long; base 48 | leg 9.7 | platform 48 | leg 9.7 | glue tab 10
IL, IB, ILEG, IGT = 170, 48, 9.73, 10
SLOT_W, SLOT_L, RIB = 19.9, 164, 3.2

o = []
def txt(s, x, y, size=3.0, fill=INK, anchor='start', weight=500, rot=0):
    r = f' transform="rotate({rot} {x} {y})"' if rot else ''
    return f'<text x="{x:.2f}" y="{y:.2f}" font-family="Manrope, Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}"{r}>{s}</text>'
def cut(d): return f'<path d="{d}" fill="none" stroke="{CUT}" stroke-width="0.3" stroke-linejoin="round"/>'
def crease(x1, y1, x2, y2): return f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" stroke="{CREASE}" stroke-width="0.3" stroke-dasharray="2 1.2"/>'
def hdim(x1, x2, y, label, size=2.6):
    return (f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{INK}" stroke-width="0.15"/>'
            f'<path d="M{x1},{y} l1.8,-0.7 v1.4z M{x2},{y} l-1.8,-0.7 v1.4z" fill="{INK}"/>' + txt(label, (x1 + x2) / 2, y - 1, size, anchor='middle'))
def vdim(x, y1, y2, label, size=2.6):
    return (f'<line x1="{x}" y1="{y1}" x2="{x}" y2="{y2}" stroke="{INK}" stroke-width="0.15"/>'
            f'<path d="M{x},{y1} l-0.7,1.8 h1.4z M{x},{y2} l-0.7,-1.8 h1.4z" fill="{INK}"/>' + txt(label, x - 1, (y1 + y2) / 2, size, anchor='middle', rot=-90))

SW, SH = 440, 310
o.append(f'<rect width="{SW}" height="{SH}" fill="#fff"/><rect x="5" y="5" width="{SW - 10}" height="{SH - 10}" fill="none" stroke="{INK}" stroke-width="0.35"/>')
o.append(txt('Yezret carton for 2 pens + instruction booklet · construction', 12, 15, 5.2, INK, weight=800))
o.append(txt('Straight tuck end carton with a folded insert. 1:1 unless marked. Cut lines black, creases blue dashed, glue yellow. Dimensions in mm, crease to crease.', 12, 21, 2.7, MUTE))

# ---------- carton dieline ----------
X, Y = 20, 34                       # top-left of the flat
xs = [X, X + G, X + G + D, X + G + D + W, X + G + 2 * D + W, X + G + 2 * D + 2 * W]
gl, sa, fr, sb, bk, end = xs
top, bot = Y + TUCK + TONGUE, Y + TUCK + TONGUE + H
o.append(txt('1  Carton dieline (outside view)', X - 8, 30, 3.4, NAVY, weight=700))
o.append(f'<path d="M{gl},{top + 6} L{sa},{top} V{bot} L{gl},{bot - 6}z" fill="{GLUE}" fill-opacity="0.45"/>')
outline = [f'M{gl},{top + 6}', f'L{sa},{top}',
           f'L{sa},{top - DUST + 6} L{sa + 4},{top - DUST} L{fr - 1},{top - DUST} L{fr},{top - 4}',     # dust flap A top
           f'L{fr},{top - TUCK}', f'L{fr},{Y + 4} Q{fr},{Y} {fr + 4},{Y} L{sb - 4},{Y} Q{sb},{Y} {sb},{Y + 4} L{sb},{top - TUCK}',   # tuck + tongue
           f'L{sb},{top - 4} L{sb + 1},{top - DUST} L{bk - 4},{top - DUST} L{bk},{top - DUST + 6} L{bk},{top}',  # dust flap B top
           f'L{end},{top} L{end},{bot} L{bk},{bot}',
           f'L{bk},{bot + DUST - 6} L{bk - 4},{bot + DUST} L{sb + 1},{bot + DUST} L{sb},{bot + 4}',
           f'L{sb},{bot + TUCK} L{sb},{bot + TUCK + TONGUE - 4} Q{sb},{bot + TUCK + TONGUE} {sb - 4},{bot + TUCK + TONGUE} L{fr + 4},{bot + TUCK + TONGUE} Q{fr},{bot + TUCK + TONGUE} {fr},{bot + TUCK + TONGUE - 4} L{fr},{bot + TUCK}',
           f'L{fr},{bot + 4} L{fr - 1},{bot + DUST} L{sa + 4},{bot + DUST} L{sa},{bot + DUST - 6} L{sa},{bot}',
           f'L{gl},{bot - 6}z']
o.append(cut(' '.join(outline)))
for x in (sa, fr, sb, bk): o.append(crease(x, top, x, bot))
for x1, x2 in ((sa, fr), (fr, sb), (sb, bk)): o.append(crease(x1, top, x2, top)); o.append(crease(x1, bot, x2, bot))
o.append(crease(fr, top - TUCK, sb, top - TUCK)); o.append(crease(fr, bot + TUCK, sb, bot + TUCK))
for x1, x2, name in ((gl, sa, 'glue'), (sa, fr, 'side'), (fr, sb, 'FRONT'), (sb, bk, 'side · codes'), (bk, end, 'BACK')):
    o.append(txt(name, (x1 + x2) / 2, (top + bot) / 2, 3.2 if name.isupper() else 2.5, MUTE, 'middle', 700 if name.isupper() else 500, -90 if x2 - x1 < 30 else 0))
o.append(txt('tuck flap', (fr + sb) / 2, top - TUCK / 2, 2.5, MUTE, 'middle')); o.append(txt('tongue', (fr + sb) / 2, Y + 8, 2.5, MUTE, 'middle'))
o.append(txt('dust flap', (sa + fr) / 2, top - 9, 2.2, MUTE, 'middle')); o.append(txt('dust flap', (sb + bk) / 2, top - 9, 2.2, MUTE, 'middle'))
o.append(txt('tuck flap', (fr + sb) / 2, bot + TUCK / 2 + 1, 2.5, MUTE, 'middle'))
dy = bot + TUCK + TONGUE + 6
o.append(hdim(gl, sa, dy, '12')); o.append(hdim(sa, fr, dy, '26')); o.append(hdim(fr, sb, dy, '48.5')); o.append(hdim(sb, bk, dy, '26')); o.append(hdim(bk, end, dy, '48.5'))
o.append(hdim(gl, end, dy + 6, f'flat width {G + 2 * D + 2 * W:.1f}'))
o.append(vdim(end + 7, top, bot, f'{H}')); o.append(vdim(end + 7, top - TUCK, top, f'{TUCK}')); o.append(vdim(end + 7, Y, top - TUCK, f'{TONGUE}'))
o.append(vdim(end + 14, Y, bot + TUCK + TONGUE, f'flat height {H + 2 * (TUCK + TONGUE)}'))

# ---------- insert flat ----------
IX, IY = 207, 34
o.append(txt('2  Insert, flat (inside view)', IX, 30, 3.4, NAVY, weight=700))
ix = [IX, IX + IGT, IX + IGT + IB, IX + IGT + IB + ILEG, IX + IGT + 2 * IB + ILEG, IX + IGT + 2 * IB + 2 * ILEG]
iw = ix[-1] - IX
o.append(f'<path d="M{IX},{IY + 4} L{ix[1]},{IY} V{IY + IL} L{IX},{IY + IL - 4}z" fill="{GLUE}" fill-opacity="0.45"/>')
o.append(cut(f'M{IX},{IY + 4} L{ix[1]},{IY} H{ix[5]} V{IY + IL} H{ix[1]} L{IX},{IY + IL - 4}z'))
for x in ix[1:5]: o.append(crease(x, IY, x, IY + IL))
px0 = ix[3]; m = (IB - 2 * SLOT_W - RIB) / 2; sy0 = IY + (IL - SLOT_L) / 2
for k in range(2):
    sx = px0 + m + k * (SLOT_W + RIB)
    o.append(cut(f'M{sx + 3},{sy0} H{sx + SLOT_W - 3} Q{sx + SLOT_W},{sy0} {sx + SLOT_W},{sy0 + 3} V{sy0 + SLOT_L - 3} Q{sx + SLOT_W},{sy0 + SLOT_L} {sx + SLOT_W - 3},{sy0 + SLOT_L} H{sx + 3} Q{sx},{sy0 + SLOT_L} {sx},{sy0 + SLOT_L - 3} V{sy0 + 3} Q{sx},{sy0} {sx + 3},{sy0}z'))
    o.append(txt(f'pen slot {k + 1}', sx + SLOT_W / 2, IY + IL / 2, 2.4, MUTE, 'middle', rot=-90))
for x1, x2, name in ((ix[0], ix[1], 'glue tab'), (ix[1], ix[2], 'BASE (pens rest here)'), (ix[2], ix[3], 'leg'), (ix[4], ix[5], 'leg')):
    o.append(txt(name, (x1 + x2) / 2, IY + IL / 2, 2.4 if x2 - x1 < 20 else 2.8, MUTE, 'middle', 600, -90))
o.append(txt('PLATFORM', px0 + IB / 2, IY + 6, 2.8, MUTE, 'middle', 700))
iy2 = IY + IL + 6
o.append(hdim(ix[0], ix[1], iy2, '10')); o.append(hdim(ix[1], ix[2], iy2, '48')); o.append(hdim(ix[2], ix[3], iy2, '9.7'))
o.append(hdim(ix[3], ix[4], iy2, '48')); o.append(hdim(ix[4], ix[5], iy2, '9.7')); o.append(hdim(ix[0], ix[5], iy2 + 6, f'flat {iw:.1f}'))
o.append(vdim(ix[5] + 6, IY, IY + IL, f'{IL}')); o.append(vdim(ix[5] + 12, sy0, sy0 + SLOT_L, f'slot {SLOT_L} × {SLOT_W}'))
o.append(txt(f'slot margins {m:.1f} · rib {RIB} · ends {(IL - SLOT_L) / 2:.0f}', px0 + IB / 2, iy2 + 12, 2.4, MUTE, 'middle'))
o.append(txt('Folds into a tube: legs up, platform on top, glue tab glued inside the far leg.', IX, iy2 + 15, 2.6, INK))
o.append(txt('Pens drop through the slots onto the base; the slot edges hold them at mid-height.', IX, iy2 + 19.5, 2.6, INK))

# ---------- section 2:1 ----------
SX, SY, S = 214, 244, 2.0
o.append(txt('3  Section through the closed carton (2:1), front at the top', IX, 236, 3.4, NAVY, weight=700))
t_b = 0.5; inner_w, inner_d = 48, 25.5
def R(x, y, w, h, fill, stroke=INK, sw=0.25, op=1):
    return f'<rect x="{SX + x * S:.2f}" y="{SY + y * S:.2f}" width="{w * S:.2f}" height="{h * S:.2f}" fill="{fill}" fill-opacity="{op}" stroke="{stroke}" stroke-width="{sw}"/>'
o.append(R(-t_b, -t_b, inner_w + 2 * t_b, inner_d + 2 * t_b, '#e8ecf3'))
o.append(R(0, 0, inner_w, inner_d, '#fff', sw=0.15))
book = 4.0
o.append(R(0.5, inner_d - book, inner_w - 1, book - 0.1, '#fdf1c8', sw=0.2))                          # booklet against the back panel
o.append(txt('instruction booklet ≤ 4 mm', SX + inner_w * S / 2, SY + (inner_d - book / 2) * S + 1, 2.4, INK, 'middle'))
base_y = inner_d - book - 0.55
o.append(R(0, base_y, inner_w, 0.55, '#c9b48a', sw=0.15))                                            # insert base
plat_y = base_y - ILEG
o.append(R(0, plat_y, 0.55, ILEG, '#c9b48a', sw=0.15)); o.append(R(inner_w - 0.55, plat_y, 0.55, ILEG, '#c9b48a', sw=0.15))
for x0p, x1p in ((0, m), (m + SLOT_W, m + SLOT_W + RIB), (m + 2 * SLOT_W + RIB, inner_w)):
    o.append(R(x0p, plat_y - 0.55, x1p - x0p, 0.55, '#c9b48a', sw=0.15))
for k in range(2):
    cx = m + SLOT_W / 2 + k * (SLOT_W + RIB); cy = base_y - PEN_D / 2
    o.append(f'<circle cx="{SX + cx * S:.2f}" cy="{SY + cy * S:.2f}" r="{PEN_D / 2 * S:.2f}" fill="{BLUE}" fill-opacity="0.85" stroke="{INK}" stroke-width="0.25"/>')
    o.append(txt(f'pen Ø{PEN_D}', SX + cx * S, SY + cy * S + 1, 2.4, '#fff', 'middle', 700))
o.append(txt('FRONT', SX + inner_w * S / 2, SY - 2.5, 2.4, MUTE, 'middle', 700))
o.append(hdim(SX, SX + inner_w * S, SY + inner_d * S + 7, 'inner 48'))
o.append(vdim(SX + inner_w * S + 7, SY, SY + inner_d * S, 'inner 25.5'))

# ---------- table ----------
TX, TY = 357, 34
o.append(txt('4  Key dimensions', TX, 30, 3.4, NAVY, weight=700))
rows = [('Pen, max. (with cap)', f'{PEN_L} × Ø{PEN_D}'), ('Inner cavity', '48 × 25.5 × 170'), ('Panels (crease)', 'front/back 48.5 · side 26'),
        ('Panel height', '171'), ('Tuck flap + tongue', '26 + 13'), ('Glue flap', '12'), ('Carton outside, approx.', '49.5 × 27 × 172'),
        ('Flat carton', f'{G + 2 * D + 2 * W:.0f} × {H + 2 * (TUCK + TONGUE)}'), ('Insert flat', f'{iw:.1f} × {IL}'), ('Pen slot', f'{SLOT_L} × {SLOT_W}, r 3'),
        ('Play per pen', 'length 1.0 · width 0.45/side'), ('Booklet, folded', '≤ 160 × 44, ≤ 4 thick'),
        ('Carton board', 'GC1 350 g/m² (≈ 0.45–0.5)'), ('Insert board', 'GC2 400 g/m² (≈ 0.55), unprinted'),
        ('Order inside, front→back', 'pens · insert · booklet')]
for i, (k, v) in enumerate(rows):
    y = TY + 6 + i * 7.2
    o.append(txt(k, TX, y, 2.6, MUTE)); o.append(txt(v, TX, y + 3.3, 2.9, INK, weight=600))
    o.append(f'<line x1="{TX}" y1="{y + 5}" x2="{SW - 12}" y2="{y + 5}" stroke="#d2d2d7" stroke-width="0.15"/>')
ny = TY + 6 + len(rows) * 7.2 + 4
for i, n in enumerate(['The carton printer makes the final cutting die', 'from these sizes in their CAD, adjusting for', 'the exact board caliper. Approve a white', 'sample with two real pens before printing.']):
    o.append(txt(n, TX, ny + i * 4.2, 2.6, INK))

svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {SW} {SH}" width="{SW}mm" height="{SH}mm">{"".join(o)}</svg>\n'
open(ROOT+'brand/carton-2pen-construction.svg', 'w').write(svg)
print('ok', 'flat', G + 2 * D + 2 * W, H + 2 * (TUCK + TONGUE), 'insert', iw)
