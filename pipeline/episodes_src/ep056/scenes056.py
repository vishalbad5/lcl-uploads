HL = set("ghost ten 10 metres long robot filmed kilometre california 1899 hundred times red curtains aren't tentacles sting mouth four arms wrap prey".split())
REDW = {"aren't", "sting"}
BELL = (150, 30, 40); ARM = (175, 45, 50)

def deep(arr, t, a=(2, 8, 16), b=(0, 1, 3)): arr[:] = grad(a, b, .8); snow(arr, t, .03, bright=.45)

def armpts(cx, cy, sc, t, j, L=1500, n=48):
    ox = (j - 1.5) * 34 * sc; ph = j * 1.7
    out = []
    for i in range(n):
        u = i / (n - 1); y = cy + u * L * sc
        x = cx + ox * (1 + 2.2 * u) + 70 * sc * u * math.sin(u * 5.5 + t * 1.1 + ph) + 30 * sc * math.sin(u * 11 - t * .8 + ph)
        out.append((x, y, (1 - .55 * u) * 46 * sc))
    return out

def jelly(arr, cx, cy, sc, t, k=1.0, L=1500, light=1.0):
    def body(d):
        for j in range(4):
            P = armpts(cx, cy + 40 * sc, sc, t, j, L)
            left = [(x - w / 2 * abs(math.cos(i / 6 + t + j)) - 4, y) for i, (x, y, w) in enumerate(P)]
            right = [(x + w / 2 * abs(math.cos(i / 6 + t + j)) + 4, y) for i, (x, y, w) in enumerate(P)]
            d.polygon(left + right[::-1], fill=ARM + (int(225 * k),))
        r = 190 * sc; pul = 1 + .04 * math.sin(t * 2.2)
        d.chord((cx - r * pul, cy - r * .85, cx + r * pul, cy + r * .75), 180, 360, fill=BELL + (int(240 * k),))
        d.ellipse((cx - r * pul, cy - r * .12, cx + r * pul, cy + r * .14), fill=(110, 20, 30, int(240 * k)))
    over(arr, body)
    r = 190 * sc
    add(arr, lambda d, s: d.arc(((cx - r) * s, (cy - r * .85) * s, (cx + r) * s, (cy + r * .75) * s), 200, 340, fill=(255, 140, 110), width=max(1, int(10 * sc * s))), 10, .45 * k * light)
    add(arr, lambda d, s: d.ellipse(((cx - r * .5) * s, (cy - r * .7) * s, (cx + r * .2) * s, (cy - r * .35) * s), fill=(120, 60, 60)), 30, .35 * k * light)

def beam(arr, x, y, ang, k=.25):
    add(arr, lambda d, s: d.polygon([(x * s, y * s), ((x + 1400 * math.cos(ang - .25)) * s, (y + 1400 * math.sin(ang - .25)) * s), ((x + 1400 * math.cos(ang + .25)) * s, (y + 1400 * math.sin(ang + .25)) * s)], fill=(120, 140, 150)), 60, k)

def rov(arr, x, y, s0=1.0):
    over(arr, lambda d: (d.rectangle((x - 110 * s0, y - 70 * s0, x + 110 * s0, y + 70 * s0), fill=(200, 160, 40, 255)), d.rectangle((x - 110 * s0, y + 40 * s0, x + 110 * s0, y + 70 * s0), fill=(60, 60, 60, 255)), d.ellipse((x + 70 * s0, y - 30 * s0, x + 110 * s0, y + 10 * s0), fill=(255, 250, 220, 255))))
    add(arr, lambda d, s: d.ellipse(((x + 60 * s0) * s, (y - 40 * s0) * s, (x + 120 * s0) * s, (y + 20 * s0) * s), fill=(255, 250, 220)), 30, .8)

def s_hook(t, arr, img, t0, u=None):
    u = t if u is None else u
    deep(arr, u); beam(arr, 540, -200, math.pi / 2, .18); jelly(arr, 540, 560 - 8 * u, 1.25 + .012 * u, u)
    return [lambda: big(img, t, -1, "FILMED", 190, 130, AMBER), lambda: big(img, t, -1, "10 METRES", 960, 230, WHITE), lambda: REC(img, t)]

def s_robot(t, arr, img, t0):
    c = [t0, wt(1, 6) - .06]; j, v = shots(t, c)
    deep(arr, t, (1, 5, 12))
    if j == 0:
        jelly(arr, 700 - 20 * v, 700, .7, t, .9, 1300); beam(arr, 140, 1300, -0.75, .3); rov(arr, 160 + 30 * v, 1320, .9)
        return [lambda: big(img, t, wt(1, 1) - .1, "ROBOT CAMERA", 300, 170, AMBER), lambda: tg(img, t, t0 + .2, "MBARI ROV · MONTEREY BAY, 2021", 1600, CYAN, 70, 34), lambda: REC(img, t)]
    p = ease(v / 1.0); y = 300 + 1000 * p
    add(arr, lambda d, s: d.line([(540 * s, 200 * s), (540 * s, 1500 * s)], fill=(60, 120, 150), width=max(1, int(4 * s))), 0, .8)
    add(arr, lambda d, s: d.ellipse(((540 - 20) * s, (y - 20) * s, (540 + 20) * s, (y + 20) * s), fill=(255, 170, 90)), 12, 1)
    jelly(arr, 760, y + 40, .3, t, p, 900)
    return [lambda: big(img, t, -1, "~990 M DOWN", 1650, 200, AMBER), lambda: big(img, t, wt(1, 9) - .1, "OFF CALIFORNIA", 160, 130, WHITE)]

def s_rare(t, arr, img, t0):
    c = [t0, wt(2, 5) - .06]; j, v = shots(t, c)
    if j == 0:
        deep(arr, t, (3, 6, 12)); jelly(arr, 540, 820, .55, t, .55, 1100)
        return [lambda: big(img, t, -1, "SINCE 1899", 330, 220, AMBER), lambda: tg(img, t, t0 + .2, "FIRST COLLECTED 1899", 1600, (200, 200, 190), 70, 34)]
    deep(arr, t, (1, 3, 8)); n = int(min(100, 100 * ease(v / 1.6)))
    def dots(d, s):
        for i in range(n):
            x = 140 + (i % 10) * 88; y = 620 + (i // 10) * 88
            d.ellipse(((x - 18) * s, (y - 18) * s, (x + 18) * s, (y + 18) * s), fill=(200, 50, 60))
    add(arr, dots, 8, .9); add(arr, dots, 0, .8)
    return [lambda: big(img, t, -1, f"~{n} SIGHTINGS", 360, 170, WHITE), lambda: big(img, t, wt(2, 9) - .1, "EVER", 1560, 230, AMBER)]

def s_twist(t, arr, img, t0):
    c = [t0, wt(3, 4) - .06]; j, v = shots(t, c)
    deep(arr, t, (4, 6, 12))
    if j == 0:
        jelly(arr, 540, -260 + 40 * v, 2.3 + .1 * v, t * .8, 1, 1400)
        return [lambda: big(img, t, wt(3, 2) - .1, "RED CURTAINS", 300, 190, AMBER), lambda: REC(img, t)]
    jelly(arr, 300, -900, 3.6, t * .8 + 2, 1, 1000)
    fl = max(0, 1 - v / .25); arr[:] = arr + fl * 120
    return [lambda: big(img, t, c[1], "NOT", 330, 260, RED), lambda: big(img, t, wt(3, 5) - .1, "TENTACLES", 560, 230, RED)]

def s_sting(t, arr, img, t0):
    v = t - t0; deep(arr, t, (3, 8, 14)); jelly(arr, 600 - 30 * v, 150, 1.0, t, .9, 1600)
    p = ease((t - wt(4, 3) + .1) / .3)
    if p > 0: add(arr, lambda d, s: (d.line([(380 * s, 760 * s), ((380 + 320 * p) * s, (760 + 320 * p) * s)], fill=(255, 60, 60), width=max(1, int(26 * s))), d.line([(700 * s, 760 * s), ((700 - 320 * p) * s, (760 + 320 * p) * s)], fill=(255, 60, 60), width=max(1, int(26 * s)))), 6, 1)
    return [lambda: big(img, t, wt(4, 3) - .1, "NO STING", 1320, 240, RED), lambda: tg(img, t, t0 + .15, "BEAUTIFUL OR TERRIFYING? COMMENT ONE WORD", 1560, WHITE, 540, 38, True)]

def fish(arr, x, y, k=1.0):
    over(arr, lambda d: (d.ellipse((x - 50, y - 18, x + 40, y + 18), fill=(190, 200, 210, int(255 * k))), d.polygon([(x + 30, y), (x + 70, y - 25), (x + 70, y + 25)], fill=(170, 180, 190, int(255 * k)))))

def s_end(t, arr, img, t0):
    if t < TOTAL - LOOPCUT:
        v = t - t0; p = ease((t - wt(5, 8)) / 0.8); u = t - TOTAL
        deep(arr, t)
        if p <= 0:
            jelly(arr, 540, 300 - 10 * v, 1.0, t, 1, 1500)
            fish(arr, 760 - 120 * ease(v / 2), 1250 - 300 * ease(v / 2), 1 - ease((v - 2) / .5))
        else:
            jelly(arr, 540, (300 - 10 * v) * (1 - p) + (560 - 8 * u) * p, 1.0 * (1 - p) + (1.25 + .012 * u) * p, t, 1)
        return [lambda: big(img, t, wt(5, 1) - .1, "ITS MOUTH", 1500, 240, AMBER, t1=wt(5, 8) + .2), lambda: big(img, t, wt(5, 3) - .1, "4 ARMS", 1720, 130, WHITE, t1=wt(5, 8) + .2), lambda: endtext(img, t)]
    o = s_hook(t, arr, img, 0, t - TOTAL); return o[:2] + [lambda: endtext(img, t)]

SC = build([s_hook, s_robot, s_rare, s_twist, s_sting, s_end], None)
IMPACTS = [wt(0, 3), wt(1, 6), wt(2, 5), wt(3, 4), wt(4, 3), wt(5, 2), wt(5, 8)]
