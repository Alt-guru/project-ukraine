"""Accurate side-view render of the Yezret pen (manufacturer dimensions), used as a reference
for image generation and on the verify page. Units: mm. Tip of the cap at x=0, knob at the right."""
from paths import HERE,ROOT
import sys
LABEL = open(ROOT+'brand/pen-label-en.svg').read().split('>', 1)[1].rsplit('</svg>', 1)[0]
R = 9.25
def cyl(id_, base, light, dark):
    return (f'<linearGradient id="{id_}" x1="0" y1="0" x2="0" y2="1">'
            f'<stop offset="0" stop-color="{dark}"/><stop offset="0.18" stop-color="{base}"/><stop offset="0.32" stop-color="{light}"/>'
            f'<stop offset="0.45" stop-color="{base}"/><stop offset="0.85" stop-color="{dark}"/><stop offset="1" stop-color="{dark}"/></linearGradient>')
DEFS = ('<defs>' + cyl('blue', '#2f6fd0', '#6f9fe6', '#1d4a9a') + cyl('grey', '#b8bcc2', '#e9ebee', '#7c828a')
        + cyl('greyl', '#c9ccd1', '#f2f3f5', '#8b9097') + cyl('clear', '#dfe6ee', '#ffffff', '#a9b3bf')
        + '<linearGradient id="shade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000" stop-opacity="0.30"/><stop offset="0.2" stop-color="#000" stop-opacity="0.04"/>'
          '<stop offset="0.32" stop-color="#fff" stop-opacity="0.35"/><stop offset="0.45" stop-color="#fff" stop-opacity="0"/><stop offset="0.8" stop-color="#000" stop-opacity="0.12"/><stop offset="1" stop-color="#000" stop-opacity="0.38"/></linearGradient>'
          '<linearGradient id="win" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c2a40"/><stop offset="1" stop-color="#46546b"/></linearGradient>'
          '<filter id="soft" x="-5%" y="-50%" width="110%" height="200%"><feGaussianBlur stdDeviation="1.2"/></filter></defs>')
def knurl(x1, x2, cy, r):
    s = [f'<rect x="{x1}" y="{cy - r}" width="{x2 - x1}" height="{2 * r}" fill="url(#grey)"/>']
    y = cy - r + 0.45
    while y < cy + r - 0.3:
        k = (y - (cy - r)) / (2 * r); op = 0.25 + 0.35 * abs(k - 0.32)
        s.append(f'<rect x="{x1}" y="{y:.2f}" width="{x2 - x1}" height="0.32" fill="#5d636b" fill-opacity="{op:.2f}"/>'); y += 0.82
    return ''.join(s)
def body(x, cy):
    s = [f'<rect x="{x}" y="{cy - R}" width="77.6" height="{2 * R}" fill="url(#blue)"/>']
    lx = 64.0 - 61.4 + x
    s.append(f'<svg x="{lx}" y="{cy - R}" width="44" height="{2 * R}" viewBox="0 11.5 44 29" preserveAspectRatio="none">{LABEL}</svg>')
    s.append(f'<rect x="{lx}" y="{cy - R}" width="44" height="{2 * R}" fill="url(#shade)"/>')
    wx = x + 51.1                                       # dose window: number window then embossed "mg" frame
    s.append(f'<rect x="{wx - 0.5}" y="{cy - 4.8}" width="20.8" height="9.6" rx="1.8" fill="none" stroke="#1a3f86" stroke-width="0.35" stroke-opacity="0.8"/>')
    s.append(f'<rect x="{wx}" y="{cy - 4.2}" width="5.4" height="8.4" rx="1.1" fill="url(#win)" stroke="#173a7c" stroke-width="0.3"/>')
    s.append(f'<text x="{wx + 2.7}" y="{cy + 1.9}" font-family="Arial, sans-serif" font-size="5.2" font-weight="700" fill="#fff" text-anchor="middle">0</text>')
    s.append(f'<path d="M{wx + 6.4},{cy} l1.6,-1.4 v2.8z" fill="#1a3f86" fill-opacity="0.8"/>')
    s.append(f'<rect x="{wx + 7.6}" y="{cy - 4.0}" width="12.2" height="8.0" rx="1.1" fill="#2a63c4" stroke="#173a7c" stroke-width="0.3"/>')
    s.append(f'<text x="{wx + 13.7}" y="{cy + 1.9}" font-family="Arial, sans-serif" font-size="5.6" fill="#173a7c" text-anchor="middle">mg</text>')
    s.append(f'<text x="{wx + 13.6}" y="{cy + 1.7}" font-family="Arial, sans-serif" font-size="5.6" fill="#6f9fe6" fill-opacity="0.75" text-anchor="middle">mg</text>')
    s.append(f'<rect x="{x + 77.6}" y="{cy - 9.5}" width="4.0" height="19" fill="url(#grey)"/>')
    s.append(knurl(x + 81.6, x + 95.0, cy, 9.6))
    s.append(f'<path d="M{x + 95.0},{cy - 8.4} h4.9 q0.65,0 0.65,1.2 v14.4 q0,1.2 -0.65,1.2 h-4.9z" fill="url(#greyl)"/>')
    return ''.join(s)
def ring(x, cy):
    return (f'<rect x="{x}" y="{cy - 9.3}" width="1.4" height="18.6" fill="url(#grey)"/>'
            f'<rect x="{x + 0.9}" y="{cy - 1.3}" width="1.6" height="2.6" rx="0.4" fill="url(#grey)" stroke="#7c828a" stroke-width="0.12"/>')
def cap(x, cy):
    return (f'<path d="M{x + 60},{cy - R} H{x + 2.6} Q{x},{cy - R} {x},{cy - R + 3} V{cy + R - 3} Q{x},{cy + R} {x + 2.6},{cy + R} H{x + 60}z" fill="url(#blue)"/>'
            f'<rect x="{x + 3.4}" y="{cy - 0.55}" width="4.2" height="1.1" rx="0.55" fill="#1d4a9a" fill-opacity="0.85"/>')
def holder(x, cy):
    s = [f'<rect x="{x}" y="{cy - 4.5}" width="7.4" height="9" fill="url(#grey)"/>']
    t = x + 0.5
    while t < x + 7.2:
        s.append(f'<rect x="{t:.2f}" y="{cy - 4.5}" width="0.3" height="9" fill="#6b7178" fill-opacity="0.5"/>'); t += 0.8
    s.append(f'<path d="M{x + 7.4},{cy - 5.6} L{x + 9.1},{cy - 6.8} H{x + 57.5} V{cy + 6.8} H{x + 9.1} L{x + 7.4},{cy + 5.6}z" fill="url(#greyl)"/>')
    s.append(f'<rect x="{x + 12.75}" y="{cy - 3.75}" width="39" height="7.5" rx="1.6" fill="url(#clear)" stroke="#7c828a" stroke-width="0.25"/>')
    s.append(f'<rect x="{x + 14.2}" y="{cy - 2.7}" width="30" height="5.4" rx="1" fill="#eef4fb" fill-opacity="0.9"/>')       # glass cartridge
    s.append(f'<rect x="{x + 44.2}" y="{cy - 2.9}" width="4.2" height="5.8" rx="0.6" fill="#3a3f47"/>')                          # plunger stopper
    s.append(f'<rect x="{x + 57.5}" y="{cy - 9.3}" width="1.4" height="18.6" fill="url(#grey)"/>')
    return ''.join(s)
def svg(capped):
    L = 161.95 if capped else 159.4
    W, H = L + 8, 2 * R + 10; cy = H / 2; o = [DEFS]
    o.append(f'<ellipse cx="{W / 2}" cy="{cy + R + 2.2}" rx="{L / 2}" ry="1.6" fill="#000" fill-opacity="0.18" filter="url(#soft)"/>')
    if capped: o += [cap(4, cy), ring(64, cy), body(65.4, cy)]
    else: o += [holder(4 + 2.55 - 2.55, cy), body(4 + 58.85, cy)]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W:.2f} {H:.2f}" width="{W:.2f}mm" height="{H:.2f}mm">{"".join(o)}</svg>\n'
for name, capped in (('pen-render-capped', True), ('pen-render-uncapped', False)):
    open(ROOT+f'brand/{name}.svg', 'w').write(svg(capped))
print('ok')
