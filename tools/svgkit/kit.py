"""Part 1 用イラスト描画キット（試作）。関節つきの人物・影・背景を、素のSVG文字列で出力する。
画像どうしで id が衝突しないよう、グラデーションは使わず、重ね塗り（半透明）で陰影を付ける。"""
import math

SKIN = {"light": "#F0C8A0", "mid": "#D9A47A", "tan": "#B8825A", "dark": "#8D5B3E"}


def hexmix(c, k):
    """k<0 で暗く、k>0 で明るく。"""
    c = c.lstrip("#")
    r, g, b = (int(c[i:i + 2], 16) for i in (0, 2, 4))
    t = 255 if k > 0 else 0
    f = abs(k)
    return "#%02X%02X%02X" % tuple(round(v + (t - v) * f) for v in (r, g, b))


def f(v):
    return ("%.1f" % v).rstrip("0").rstrip(".")


def ik(s, t, l1, l2, bend):
    """2関節IK。肩s→目標t。bend=+1/-1 で肘（膝）の曲がる向き。届かなければ伸ばし切る。"""
    dx, dy = t[0] - s[0], t[1] - s[1]
    d = max(1e-6, math.hypot(dx, dy))
    d = min(d, l1 + l2 - 0.01)
    a = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = math.sqrt(max(0, l1 * l1 - a * a))
    ux, uy = dx / math.hypot(dx, dy), dy / math.hypot(dx, dy)
    mx, my = s[0] + ux * a, s[1] + uy * a
    return (mx - uy * h * bend, my + ux * h * bend)


def limb(p0, p1, p2, w1, w2, c1, c2):
    return (f'<path d="M{f(p0[0])} {f(p0[1])}L{f(p1[0])} {f(p1[1])}" stroke="{c1}" stroke-width="{f(w1)}" stroke-linecap="round" fill="none"/>'
            f'<path d="M{f(p1[0])} {f(p1[1])}L{f(p2[0])} {f(p2[1])}" stroke="{c2}" stroke-width="{f(w2)}" stroke-linecap="round" fill="none"/>')


def person(x, y, *, flip=False, scale=1.0, shirt="#3E6FA8", pants="#2B3245", skin="light", hair="#2A2220",
           hip=(0, -62), lean=0, head_tilt=0, hands=None, feet=None, arm_bend=(1, 1), leg_bend=(1, 1),
           tie=None, hat=None, vest=None, hold_front=True, long_sleeve=True, skirt=False, shoe="#1D1D24", hair_style="short"):
    """x,y=足元中央。hands/feet=[(x,y),(x,y)] 局所座標（右向き+x、足元が原点）。第1要素が奥、第2要素が手前。"""
    sk = SKIN[skin]
    hx, hy = hip
    L = 46
    sx, sy = hx + L * math.sin(math.radians(lean)), hy - L * math.cos(math.radians(lean))
    nx, ny = math.cos(math.radians(lean)), math.sin(math.radians(lean))  # 肩の向き
    shoulders = [(sx - nx * 11, sy - ny * 11), (sx + nx * 11, sy + ny * 11)]
    hips = [(hx - 6, hy), (hx + 6, hy)]
    hands = hands or [(-6, -60), (6, -60)]
    feet = feet or [(-6, -2), (6, -2)]
    o = [f'<g transform="translate({f(x)} {f(y)}) scale({f(-scale if flip else scale)} {f(scale)})">']
    o.append('<ellipse cx="0" cy="1" rx="26" ry="5" fill="#000" opacity=".16"/>')
    # 脚（奥→手前）
    for i in (0, 1):
        far = i == 0
        pc = hexmix(pants, -0.18) if far else pants
        k = ik(hips[i], feet[i], 31, 31, leg_bend[i])
        fx, fy = feet[i]
        o.append(limb(hips[i], k, (fx, fy - 4), 11, 9.5, pc, pc))
        o.append(f'<path d="M{f(fx - 5)} {f(fy - 5)}Q{f(fx + 8)} {f(fy - 6)} {f(fx + 11)} {f(fy)}L{f(fx - 5)} {f(fy)}Z" fill="{hexmix(shoe, -.1) if far else shoe}"/>')
    # 腕（奥）
    def arm(i):
        far = i == 0
        sc = hexmix(shirt, -0.18) if far else shirt
        e = ik(shoulders[i], hands[i], 24, 22, arm_bend[i])
        hnd = hands[i]
        fc = sc if long_sleeve else sk
        s = limb(shoulders[i], e, hnd, 8.6, 7.2, sc, fc)
        s += f'<circle cx="{f(hnd[0])}" cy="{f(hnd[1])}" r="4.3" fill="{hexmix(sk, -.12) if far else sk}"/>'
        return s
    o.append(arm(0))
    # 胴
    tx0, ty0 = hx, hy
    o.append(f'<path d="M{f(sx - nx * 15)} {f(sy - ny * 15 + 2)}Q{f(sx)} {f(sy - 5)} {f(sx + nx * 15)} {f(sy + ny * 15 + 2)}'
             f'L{f(hx + 11)} {f(hy + 4)}L{f(hx - 11)} {f(hy + 4)}Z" fill="{shirt}" stroke="{shirt}" stroke-width="4" stroke-linejoin="round"/>')
    o.append(f'<path d="M{f(hx - 11)} {f(hy - 1)}L{f(hx + 11)} {f(hy - 1)}L{f(hx + 11)} {f(hy + 5)}L{f(hx - 11)} {f(hy + 5)}Z" fill="{pants}"/>')
    # 胴の陰影（片側を暗く）
    o.append(f'<path d="M{f(sx)} {f(sy - 3)}L{f(sx + nx * 15)} {f(sy + ny * 15 + 2)}L{f(hx + 11)} {f(hy + 4)}L{f(hx)} {f(hy + 4)}Z" fill="#000" opacity=".10"/>')
    if vest:
        o.append(f'<path d="M{f(sx - nx * 12)} {f(sy - ny * 12 + 3)}L{f(hx - 9)} {f(hy)}L{f(hx + 9)} {f(hy)}L{f(sx + nx * 12)} {f(sy + ny * 12 + 3)}Q{f(sx)} {f(sy + 6)} {f(sx - nx * 12)} {f(sy - ny * 12 + 3)}Z" fill="{vest}" opacity=".9"/>'
                 f'<path d="M{f(hx - 9)} {f(hy - 12)}L{f(hx + 9)} {f(hy - 12)}" stroke="#E8E8EE" stroke-width="2.5" opacity=".9"/>')
    # 襟・ネクタイ
    o.append(f'<path d="M{f(sx - 5)} {f(sy - 4)}L{f(sx)} {f(sy + 7)}L{f(sx + 5)} {f(sy - 4)}" fill="#F4F4F6" stroke="#F4F4F6" stroke-width="1.5" stroke-linejoin="round"/>' if tie else '')
    if tie:
        o.append(f'<path d="M{f(sx - 1.6)} {f(sy + 3)}L{f(sx + 1.6)} {f(sy + 3)}L{f(sx + 2.6)} {f(sy + 22)}L{f(sx)} {f(sy + 25)}L{f(sx - 2.6)} {f(sy + 22)}Z" fill="{tie}"/>')
    # 首・頭
    hr = 12.5
    dirx, diry = math.sin(math.radians(lean + head_tilt)), -math.cos(math.radians(lean + head_tilt))
    cx, cy = sx + dirx * (hr + 7), sy + diry * (hr + 7)
    o.append(f'<path d="M{f(sx)} {f(sy)}L{f(cx)} {f(cy + 4)}" stroke="{hexmix(sk, -.08)}" stroke-width="8" stroke-linecap="round"/>')
    if hair_style == "long":
        o.append(f'<path d="M{f(cx - hr - 1)} {f(cy)}Q{f(cx - hr - 3)} {f(cy + 26)} {f(cx - 4)} {f(cy + 28)}L{f(cx + 2)} {f(cy + 4)}Z" fill="{hair}"/>')
    o.append(f'<circle cx="{f(cx)}" cy="{f(cy)}" r="{hr}" fill="{sk}"/>')
    o.append(f'<circle cx="{f(cx + hr - .5)}" cy="{f(cy + 2.5)}" r="2.6" fill="{sk}"/>')  # 鼻
    o.append(f'<circle cx="{f(cx - 3.5)}" cy="{f(cy + 2)}" r="2.2" fill="{hexmix(sk, -.12)}"/>')  # 耳
    o.append(f'<path d="M{f(cx - hr - .5)} {f(cy + 1)}A{f(hr + .5)} {f(hr + .5)} 0 0 1 {f(cx + hr)} {f(cy - 3)}Q{f(cx + 2)} {f(cy - 8)} {f(cx - 6)} {f(cy - 5)}Q{f(cx - hr + 1)} {f(cy - 4)} {f(cx - hr - .5)} {f(cy + 1)}Z" fill="{hair}"/>')
    o.append(f'<circle cx="{f(cx + 5.5)}" cy="{f(cy + 0.5)}" r="1.15" fill="#2A2220"/>')  # 目
    if hat:
        o.append(f'<path d="M{f(cx - hr - 1)} {f(cy - 3)}A{f(hr + 1)} {f(hr + 1)} 0 0 1 {f(cx + hr + 1)} {f(cy - 3)}Z" fill="{hat}"/>'
                 f'<rect x="{f(cx - hr - 2)}" y="{f(cy - 4)}" width="{f(hr * 2 + 8)}" height="3.2" rx="1.6" fill="{hexmix(hat, -.2)}"/>')
    o.append(arm(1))
    o.append("</g>")
    return "".join(o)


def room(kind="office", W=400, H=300, floor_y=235):
    """背景。kind: office / outdoor / street / warehouse。"""
    o = []
    if kind == "office":
        o.append(f'<rect width="{W}" height="{H}" fill="#E7E2D9"/>')
        o.append(f'<rect width="{W}" height="{floor_y}" fill="#EDE8DF"/>')
        o.append(f'<rect y="{floor_y - 18}" width="{W}" height="18" fill="#000" opacity=".04"/>')
        o.append(f'<rect x="262" y="40" width="108" height="118" rx="3" fill="#B9D2E6"/><rect x="262" y="40" width="108" height="46" fill="#fff" opacity=".35"/>'
                 f'<path d="M316 40V158M262 99H370" stroke="#F8F6F1" stroke-width="5"/><rect x="262" y="40" width="108" height="118" rx="3" fill="none" stroke="#CFC8BC" stroke-width="5"/>')
        o.append('<path d="M236 160L262 158L370 158L330 235L180 235Z" fill="#fff" opacity=".12"/>')
        o.append(f'<rect y="{floor_y}" width="{W}" height="{H - floor_y}" fill="#B9A58C"/>')
        for i in range(1, 6):
            yy = floor_y + i * 11
            o.append(f'<path d="M0 {yy}H{W}" stroke="#000" stroke-width=".7" opacity=".09"/>')
        o.append(f'<rect y="{floor_y - 6}" width="{W}" height="6" fill="#D6CFC2"/>')
        o.append('<rect x="30" y="64" width="52" height="36" fill="#D8DDE3" stroke="#C4C9D0" stroke-width="3"/><path d="M38 90L50 78L60 88L68 82L76 92" stroke="#7FA37A" stroke-width="3" fill="none"/>')
    elif kind == "street":
        o.append(f'<rect width="{W}" height="{H}" fill="#CFE0EE"/><rect y="150" width="{W}" height="{floor_y - 150}" fill="#C7C2BA"/>')
        o.append('<g fill="#8E9BB0"><rect x="30" y="60" width="70" height="175"/><rect x="110" y="95" width="60" height="140"/><rect x="290" y="45" width="90" height="190"/></g>')
        o.append('<g fill="#DCE9F5">' + "".join(f'<rect x="{40 + 18 * c}" y="{72 + 24 * r}" width="9" height="14"/>' for c in range(3) for r in range(6)) +
                 "".join(f'<rect x="{302 + 20 * c}" y="{58 + 24 * r}" width="10" height="14"/>' for c in range(4) for r in range(7)) + '</g>')
        o.append(f'<rect y="{floor_y}" width="{W}" height="{H - floor_y}" fill="#7C7F88"/><rect y="{floor_y}" width="{W}" height="5" fill="#B9B6AE"/>')
        o.append(f'<path d="M0 {floor_y + 34}H400" stroke="#E8E4D8" stroke-width="3" stroke-dasharray="26 18" opacity=".7"/>')
    elif kind == "dock":
        o.append(f'<rect width="{W}" height="{H}" fill="#D9D6D0"/><rect width="{W}" height="{floor_y}" fill="#DAD7D1"/>')
        o.append('<g stroke="#C2BEB6" stroke-width="2"><path d="M0 60H400M0 110H400M0 160H400"/></g>')
        o.append(f'<rect x="20" y="30" width="150" height="{floor_y - 30}" fill="#9AA3B2"/>' + "".join(f'<path d="M20 {y}H170" stroke="#848D9C" stroke-width="2"/>' for y in range(45, floor_y, 12)))
        o.append(f'<rect y="{floor_y}" width="{W}" height="{H - floor_y}" fill="#8F9097"/><rect y="{floor_y}" width="{W}" height="4" fill="#B8B7B0"/>')
        o.append(f'<path d="M0 {floor_y + 30}H400" stroke="#E9C85B" stroke-width="3" stroke-dasharray="22 12"/>')
    elif kind == "ladder":
        return room("office", W, H, floor_y)
    return "".join(o)


def svg(inner, W=400, H=300):
    return f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img">{inner}</svg>'


def box(x, y, w, h, c="#C99A5B"):
    return (f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="{c}"/>'
            f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h * .22)}" fill="#fff" opacity=".18"/>'
            f'<rect x="{f(x + w * .42)}" y="{f(y)}" width="{f(w * .16)}" height="{f(h)}" fill="#E6D3A8" opacity=".85"/>'
            f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" fill="none" stroke="{hexmix(c, -.3)}" stroke-width="1.2"/>')
