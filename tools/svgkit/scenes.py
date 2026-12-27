import math
from kit import *

def handshake():
    o = [room("office")]
    o.append('<rect x="60" y="205" width="22" height="30" rx="3" fill="#8A5F3C"/><g fill="#5F8F5A"><ellipse cx="71" cy="190" rx="9" ry="18"/><ellipse cx="62" cy="198" rx="7" ry="14"/><ellipse cx="80" cy="198" rx="7" ry="14"/></g>')
    o.append(person(148, 235, shirt="#F2F2F5", pants="#2E3A57", tie="#B0384B", hair="#3A2A22", hands=[(0, -60), (47, -86)], arm_bend=(1, -1), lean=2, feet=[(-7, -1), (7, -1)]))
    o.append(person(252, 235, flip=True, shirt="#4A5A7A", pants="#3A3A44", skin="mid", hair="#1E1A1A", vest=None, hands=[(0, -60), (47, -86)], arm_bend=(1, -1), lean=2, feet=[(-7, -1), (7, -1)]))
    o.append('<circle cx="200" cy="149" r="5" fill="#D9A47A"/>')
    return svg("".join(o))

def laptop_cable():
    o = [room("office")]
    # 机
    o.append('<rect x="238" y="170" width="130" height="9" rx="2" fill="#B98B58"/><rect x="238" y="179" width="130" height="3" fill="#8F6A40"/>'
             '<rect x="246" y="182" width="7" height="53" fill="#8F6A40"/><rect x="354" y="182" width="7" height="53" fill="#8F6A40"/>')
    # ノートPC
    o.append('<path d="M268 168L282 120H340L346 168Z" fill="#3A3F4B"/><path d="M273 164L285 125H335L340 164Z" fill="#9CC6EA"/>'
             '<path d="M285 125H335L338 142H280Z" fill="#fff" opacity=".28"/><rect x="262" y="168" width="94" height="4" rx="2" fill="#575E6E"/>')
    # ケーブル（プラグ→足元のコンセント）
    o.append('<path d="M262 168C246 200 214 214 196 232" stroke="#222" stroke-width="2.6" fill="none"/><rect x="190" y="228" width="12" height="9" rx="2" fill="#E9E9EE" stroke="#aaa"/>')
    o.append(person(214, 235, shirt="#6C8E6A", pants="#2B3245", skin="tan", hair="#171414", lean=14, head_tilt=10, hands=[(36, -70), (44, -73)], arm_bend=(1, -1), feet=[(-6, -1), (8, -1)]))
    o.append('<rect x="256" y="165" width="8" height="5" rx="1.5" fill="#E9E9EE"/>')
    return svg("".join(o))

def loading_boxes():
    o = [room("dock")]
    # トラック（荷台は断面表示）
    o.append('<rect x="238" y="108" width="112" height="104" fill="#F2F2F5" stroke="#BFC1CA" stroke-width="2"/>'
             '<rect x="244" y="116" width="100" height="92" fill="#3B3F4A"/><rect x="244" y="116" width="100" height="14" fill="#fff" opacity=".07"/>')
    o.append(box(250, 176, 36, 32, "#B9884E") + box(288, 186, 28, 22, "#C99A5B") + box(256, 150, 28, 26, "#C99A5B") + box(318, 170, 24, 38, "#B9884E"))
    o.append('<path d="M350 148H378L392 178V212H350Z" fill="#C9473B"/><path d="M356 154H374L384 176H356Z" fill="#B7D7EE"/><rect x="238" y="212" width="156" height="8" fill="#555B69"/>')
    for wx in (268, 372):
        o.append(f'<circle cx="{wx}" cy="226" r="14" fill="#23252C"/><circle cx="{wx}" cy="226" r="6" fill="#9CA0AA"/>')
    o.append('<path d="M238 212L196 235" stroke="#8B8F99" stroke-width="5"/>')
    o.append(person(196, 235, shirt="#E58B2C", pants="#2C3556", skin="mid", hair="#2A2220", hat="#F2C230", vest="#F3E45A", lean=6, hands=[(34, -78), (40, -86)], arm_bend=(1, -1), feet=[(-9, -1), (8, -1)]))
    o.append(box(222, 144, 34, 28, "#C99A5B"))
    o.append('<circle cx="230" cy="168" r="4.3" fill="#D9A47A"/><circle cx="250" cy="154" r="4.3" fill="#D9A47A"/>')
    return svg("".join(o))

def bicycle():
    o = [room("street")]
    def wheel(cx, cy, r=31):
        s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#23252C" stroke-width="4"/><circle cx="{cx}" cy="{cy}" r="{r - 3}" fill="none" stroke="#9CA0AA" stroke-width=".8"/>'
        for a in range(0, 360, 30):
            s += f'<path d="M{cx} {cy}L{f(cx + (r - 3) * math.cos(math.radians(a)))} {f(cy + (r - 3) * math.sin(math.radians(a)))}" stroke="#9CA0AA" stroke-width=".7"/>'
        return s + f'<circle cx="{cx}" cy="{cy}" r="3" fill="#555B69"/>'
    X, Y = 200, 235
    b = [f'<g transform="translate({X} {Y})">']
    b.append('<ellipse cx="0" cy="1" rx="62" ry="5" fill="#000" opacity=".15"/>')
    b.append(wheel(-40, -31) + wheel(40, -31))
    fr = '<g stroke="#C9473B" stroke-width="4" stroke-linecap="round" fill="none">' \
         '<path d="M-40 -31L-4 -31M-4 -31L-14 -72M-14 -72L-40 -31M-14 -72L30 -68M-4 -31L30 -68M30 -68L40 -31"/></g>'
    b.append(fr)
    b.append('<path d="M-20 -75H-6" stroke="#23252C" stroke-width="5" stroke-linecap="round"/><path d="M30 -68L28 -80L40 -80" stroke="#23252C" stroke-width="3.5" stroke-linecap="round" fill="none"/>')
    b.append('<circle cx="-4" cy="-31" r="6" fill="none" stroke="#555B69" stroke-width="2"/><path d="M-4 -31L-12 -20M-4 -31L4 -42" stroke="#555B69" stroke-width="3"/>')
    b.append("</g>")
    o.append("".join(b))
    o.append(person(X, Y, shirt="#3E6FA8", pants="#2B3245", hair="#3A2A22", hip=(-14, -80), lean=38, head_tilt=-6,
                    hands=[(38, -80), (40, -82)], arm_bend=(-1, -1), feet=[(-9, -19), (6, -42)], leg_bend=(1, 1)))
    # 手前の前輪の一部を人物の上に重ねない
    o.append('<path d="M0 0" />')
    o.append('<path d="M70 190H150M300 205H360" stroke="#fff" stroke-width="1.5" opacity=".35"/>')
    return svg("".join(o))

def umbrella():
    o = [room("street")]
    o.append('<rect width="400" height="300" fill="#4A5568" opacity=".30"/>')
    o.append('<ellipse cx="190" cy="250" rx="70" ry="9" fill="#5E6C7E" opacity=".7"/><ellipse cx="190" cy="250" rx="34" ry="4" fill="#fff" opacity=".12"/>')
    X, Y = 190, 242
    o.append(person(X, Y, shirt="#E8B922", pants="#2B3245", skin="light", hair="#4A3426", lean=0, hands=[(0, -60), (20, -88)], arm_bend=(1, -1)))
    ux, uy = X + 20, Y - 90
    o.append(f'<path d="M{ux} {uy}V{uy - 78}" stroke="#2A2A30" stroke-width="3"/><path d="M{ux} {uy}q0 8 -6 8" stroke="#2A2A30" stroke-width="3" fill="none" stroke-linecap="round"/>')
    cy = uy - 70
    o.append(f'<path d="M{ux - 62} {cy + 4}Q{ux - 50} {cy - 40} {ux} {cy - 46}Q{ux + 50} {cy - 40} {ux + 62} {cy + 4}Q{ux + 46} {cy - 4} {ux + 31} {cy + 4}Q{ux + 15} {cy - 4} {ux} {cy + 4}Q{ux - 15} {cy - 4} {ux - 31} {cy + 4}Q{ux - 46} {cy - 4} {ux - 62} {cy + 4}Z" fill="#B03A48"/>'
             f'<path d="M{ux} {cy - 46}L{ux - 31} {cy + 4}M{ux} {cy - 46}L{ux + 31} {cy + 4}M{ux} {cy - 46}L{ux} {cy + 4}" stroke="#7E2431" stroke-width="1.3"/>'
             f'<path d="M{ux - 50} {cy - 20}Q{ux - 20} {cy - 44} {ux} {cy - 46}" stroke="#fff" stroke-width="3" opacity=".22" fill="none"/>')
    rain = ""
    for i in range(46):
        rx = (i * 53) % 400
        ry = (i * 37) % 240
        rain += f'M{rx} {ry}l-5 14'
    o.append(f'<path d="{rain}" stroke="#E8F1FA" stroke-width="1.4" opacity=".7" fill="none"/>')
    return svg("".join(o))

def ladder():
    o = [room("office")]
    X = 190
    o.append('<rect x="262" y="40" width="108" height="118" fill="#E7E2D9"/><rect x="262" y="58" width="108" height="64" fill="#CFE3D8" opacity=".85"/>')  # 塗りたて部分
    # はしご（A型）
    L = '<g stroke="#9AA3B2" stroke-width="5" stroke-linecap="round">' \
        f'<path d="M{X - 38} 235L{X - 8} 112M{X + 38} 235L{X + 8} 112"/></g>' \
        '<g stroke="#C9CDD6" stroke-width="5" stroke-linecap="round">' + "".join(f'<path d="M{X - 30 + (235 - y) * 0.08} {y}H{X + 30 - (235 - y) * 0.08}"/>' for y in (205, 175, 145)) + '</g>' \
        f'<rect x="{X - 17}" y="108" width="34" height="7" rx="2" fill="#E9E9EE"/><ellipse cx="{X}" cy="236" rx="50" ry="5" fill="#000" opacity=".12"/>'
    o.append(L)
    o.append(person(X, 175, shirt="#D9772B", pants="#3A4A6B", skin="mid", hair="#2A2220", hat="#F2C230", lean=6,
                    hands=[(26, -130), (40, -138)], arm_bend=(1, -1), feet=[(-8, -1), (8, -1)]))
    hx, hy = X + 40, 175 - 138
    o.append(f'<path d="M{hx} {hy}L{hx + 34} {hy - 14}" stroke="#555B69" stroke-width="2.4"/><rect x="{hx + 28}" y="{hy - 30}" width="34" height="14" rx="4" fill="#E9E9EE" stroke="#BBBFC8"/>')
    return svg("".join(o))

SCENES = {"l1-49": handshake, "l1-94": laptop_cable, "l1-15": loading_boxes, "l1-53": bicycle, "l1-151": umbrella, "l1-65": ladder}
