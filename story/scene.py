# Gang yang Terpotong: satu stikman jatuh ke celah di ujung gang kota Eropa 1900, masuk ruang cermin, dan kotanya lupa.
# Empat set berjarak 1000 m: AL = gang + celah, MR = ruang cermin, (AL dipakai lagi untuk ending, celah sudah tertutup).
from studio import *
import random

AL, MR = V(0, 0, 0), V(0, 1000, 0)
Z = 0.06
use_painted(True)
OPTS["toon"] = True
OPTS["house_extras"] = True
use_v3_look(patch=0.1)
ink_comp()
OPTS["paint_drawn"] = 0.5
OPTS["win_dress"] = 2
OPTS["head_warm"] = True
OPTS["paint_cobble"] = "stones"
OPTS["art_calm"] = {"brick": (0.62, 0.74), "cobble": (0.66, 0.85, 1.12)}
OPTS["art_blob"] = 0.6
OPTS["art_floor"] = "marble"
use_art(sheets={"brick": ("brick_wall", 2.9), "cobble": ("cobble_ground", 1.7)}, round=2)
PAD = 6 / FPS


def _n(w):
    return "".join(ch for ch in w.lower() if ch.isalnum())


def W(i, word, k=1):
    hits = [w for w in T.words if w["line"] == i and w["n"] == _n(word)]
    if len(hits) < k:
        raise KeyError(f"'{word}' #{k} not in line {i}: {[w['w'] for w in T.words if w['line'] == i]}")
    return hits[k - 1]["s"]


P = lambda o, x, y, z: o + V(x, y, z)
COBBLE = M("#9a9488", "cobble", scale=1.0)
BLACK = M("#030305")
GOLDM = M("#c9a24a", "gold")
GLASS = M("#b7d6e6", "glow", emit=0.35)

# ============================================================ AL: gang dengan celah di y 0..2.5
chasm_w = 2.5
box((11, 40, 0.06), AL + V(0, -20, 0), COBBLE, bevel=0, name="road_near")
box((11, 40, 0.06), AL + V(0, chasm_w + 20, 0), COBBLE, bevel=0, name="road_far")
box((11, 0.5, 0.2), AL + V(0, -0.25, -0.05), M("#6c665c", "stone"), bevel=0.01, name="edge_lip")
# celah: dinding gelap dan dasar hitam sangat dalam
box((11, 0.2, 60), AL + V(0, 0.1, -60), BLACK, bevel=0, name="chasm_w1")
box((11, 0.2, 60), AL + V(0, chasm_w - 0.1, -60), BLACK, bevel=0, name="chasm_w2")
box((11, chasm_w, 1), AL + V(0, chasm_w / 2, -61), BLACK, bevel=0, name="chasm_floor")
STRIP = M("#6fb8ff", "glow", emit=2.2)
for k_ in range(14):
    col_ = "#%02x%02x%02x" % tuple(int(v * (1 - k_ / 14.0) ** 1.4) for v in (120, 98, 140) if True)
    if k_ % 2: col_ = "#%02x%02x%02x" % tuple(int(v * 0.6 * (1 - k_ / 14.0) ** 1.4) for v in (120, 98, 140))
    for yy_ in (0.04, chasm_w - 0.04):
        box((10.8, 0.12, 3.0), AL + V(0, yy_, -3.0 * (k_ + 1)), M(col_), bevel=0, name="chasm_band")
        box((10.8, 0.02, 0.05), AL + V(0, yy_ + (0.07 if yy_ < 1 else -0.07), -3.0 * k_ - 0.03), STRIP, bevel=0, name="chasm_strip")
_rr = random.Random(5)
for _ in range(70):
    ball(0.05 + _rr.random() * 0.06, AL + V(_rr.uniform(-4.5, 4.5), _rr.uniform(0.3, chasm_w - 0.3), -_rr.uniform(2, 40)), M("#bcd9ff", "glow", emit=3.0), seg=8, name="abyss_mote")
# penutup celah untuk ending (kota lupa): baru tampak di ending
SEAL = box((11, chasm_w + 0.3, 0.08), AL + V(0, chasm_w / 2, -0.02), COBBLE, bevel=0, name="seal")
# rumah di kedua sisi, dekat dan jauh dari celah
house_row(AL + V(-5.2, -38, 0), n=8, facing=90, seed=3)
house_row(AL + V(5.2, 41, 0), n=8, facing=-90, seed=8)
house_row(AL + V(-5.2, chasm_w + 1.0, 0), n=8, facing=90, seed=5)
house_row(AL + V(5.2, 1.0, 0), n=8, facing=-90, seed=13)
for yy in (-26, -14, -5, 4, 15):
    lamp_post(AL + V(-4.6 if yy % 2 else 4.6, yy, Z), h=3.2, lit=False)
barrel(AL + V(-3.9, -3.0, Z)); barrel(AL + V(3.8, -10, Z))
skyline(AL, n=30, dist=(70, 120), seed=21, color="#dccfb8")
hill_town(AL, yaw=-1, dist=130, width=160, rise=40, n=200, seed=612, castle=True)
toon_clouds(AL, n=6, dist=(300, 460), height=(120, 300), size=(40, 90), seed=73, arc=(60, 120))

# ============================================================ MR: ruang cermin tak berujung
# Kamar kubus dengan semua enam sisi cermin = kisi tak berhingga: kamar yang sama berulang ke segala arah,
# berselang-seling dicerminkan. Rusuk emas membentuk kisi kubik, lampu atap berulang naik dan turun.
L, H = 12.0, 6.0          # lebar dan tinggi satu kamar
NB = 5                    # berapa sel ke tiap arah yang digambar
# makin jauh dari tengah, makin redup (kesan kedalaman tak berujung)
def lvl_of(*idx):
    return min(5, max(abs(v) for v in idx))
BEAMS_G = [M("#ffd36b", "glow", emit=0.75 * 0.62 ** n) for n in range(6)]
BEAMS_B = [M("#9fd2ff", "glow", emit=0.6 * 0.62 ** n) for n in range(6)]
LAMPS = [M("#eaf6ff", "glow", emit=1.3 * 0.6 ** n) for n in range(6)]
span = (2 * NB + 2) * L
for j in range(-NB - 1, NB + 1):
    for k in range(-NB, NB):
        n_ = lvl_of(j, k)
        box((span, 0.09, 0.09), MR + V(0, (j + 0.5) * L, k * H), (BEAMS_G if k % 2 == 0 else BEAMS_B)[n_], bevel=0, origin="center", name="beam_x")
for i in range(-NB - 1, NB + 1):
    for k in range(-NB, NB):
        n_ = lvl_of(i, k)
        box((0.09, span, 0.09), MR + V((i + 0.5) * L, 0, k * H), (BEAMS_G if k % 2 == 0 else BEAMS_B)[n_], bevel=0, origin="center", name="beam_y")
for i in range(-NB - 1, NB + 1):
    for j in range(-NB - 1, NB + 1):
        n_ = lvl_of(i, j)
        box((0.09, 0.09, 2 * NB * H), MR + V((i + 0.5) * L, (j + 0.5) * L, 0), (BEAMS_B if (i + j) % 2 else BEAMS_G)[n_], bevel=0, origin="center", name="beam_z")
for i in range(-3, 4):
    for j in range(-3, 4):
        for k in (-2, -1, 1, 2, 3):
            n_ = lvl_of(i, j, k)
            box((2.2, 2.2, 0.06), MR + V(i * L, j * L, k * H - 0.05 if k > 0 else k * H + 0.05), LAMPS[n_], bevel=0, origin="center", name="lamp")
light("AREA", MR + V(0, 0, H - 0.3), energy=1600, color=(0.85, 0.92, 1.0), radius=6, reach=45, rot=(180, 0, 0), name="mr_top")
light("POINT", MR + V(0, 0, 3.0), energy=420, color=(1.0, 0.92, 0.8), radius=0.6, reach=30, name="mr_warm")
# kaca yang disentuh hero: panel berdiri dengan bingkai emas
PANE_X = 1.0
box((0.06, 1.7, 2.4), MR + V(PANE_X, 0, 0.0), M("#d6eefc", "glow", emit=1.1), bevel=0, name="pane")
box((0.1, 1.9, 0.12), MR + V(PANE_X, 0, 2.4), BEAMS_G[0], bevel=0, name="pane_top")
box((0.1, 1.9, 0.12), MR + V(PANE_X, 0, -0.06), BEAMS_G[0], bevel=0, name="pane_bot")
for sy in (-0.9, 0.9):
    box((0.1, 0.12, 2.5), MR + V(PANE_X, sy, -0.06), BEAMS_G[0], bevel=0, name="pane_side")

# ============================================================ orang
hero_al = char("hero", AL + V(0, -30, Z), face=1)
hero_mr = char("hero", MR + V(0, 0, Z), face=1)
hero_mr.hide(0.01)

# pantulan: lingkaran di kamar tengah, plus salinan dicerminkan di empat kamar tetangga (kisi tak berujung)
REF = []
kinds = ["hero", "kecil", "tua", "hero", "kecil", "tua", "hero", "hero"]
def refl(p, di, dj):
    return V((di * L - p.x) if di else p.x, (dj * L - p.y) if dj else p.y, p.z)
for i in range(8):
    a = math.radians(i * 45 + 15)
    p0 = V(3.6 * math.sin(a), 3.6 * math.cos(a), Z)
    tgt = V(0.7 * math.cos(2.4 * i), 0.7 * math.sin(2.4 * i) + 0.4, Z)
    for di, dj in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
        pos = MR + refl(p0, di, dj)
        flip = -1 if di else 1
        c = char(kinds[i], pos, face=(1 if i % 2 else -1) * flip)
        c.hide(0.01)
        REF.append((c, kinds[i], pos, MR + refl(tgt, di, dj), (di, dj)))

# kota di ending: orang-orang lewat tanpa peduli (celah sudah tertutup)
crowd = []
for j in range(6):
    c = char("crowd_%02d" % (j + 1), AL + V(-2.5 + j * 1.0, -26 + j * 3.0, Z), face=1 if j % 2 else -1)
    c.hide(0.01)
    crowd.append(c)

# ============================================================ garis waktu
t_end = T.dur
t5, t6, t7, t8, t9, t10, t11 = [T.line(i)[0] for i in (4, 5, 6, 7, 8, 9, 10)]
l = [T.line(i) for i in range(12)]
S, I, SN, SG = "story_day", "story_room", "story_night", "story_gold"

# aksi hero di gang
hero_al.walk(0.0, W(1, "ujung") + 0.4, AL + V(0, -7.0, Z), hz=1.3)
hero_al.expr(W(1, "terpotong"), "worried")
hero_al.walk(W(1, "terpotong") + 0.6, W(3, "Satu"), AL + V(0, -1.2, Z), hz=1.0)
hero_al.expr(W(3, "Satu"), "shocked")
hero_al.tilt(W(3, "kepeleset"), W(3, "kepeleset") + 0.5, 35)
hero_al.move(W(3, "kepeleset") + 0.1, W(3, "kepeleset") + 0.7, AL + V(0, 0.6, Z), kind="in")
hero_al.move(W(3, "lalu") + 0.1, W(4, "Begitu") - 0.2, AL + V(0, 1.2, -7.0), kind="inout")

# hero di ruang cermin: jatuh masuk dan berdiri
hero_mr.show(l[4][0] - 0.05)
hero_mr.expr(l[4][0], "shocked")
hero_mr.expr(W(5, "sendiri"), "worried")
hero_mr.expr(W(8, "menatap"), "worried")
hero_mr.gesture(W(9, "nyentuh"), W(9, "nyentuh") + 1.0, "reach")
hero_mr.expr(W(9, "retak"), "shocked")
hero_mr.expr(W(11, "tahu"), "dizzy")

# pantulan muncul bertahap: hero di kalimat 5, kecil dan tua di kalimat 6
for c, k, pos, tgt_, dd_ in REF:
    if k == "hero":
        c.show(W(5, "Di"))
    elif k == "kecil":
        c.show(W(6, "kecil"))
    else:
        c.show(W(6, "siluet"))
    c.expr(W(7, "panik"), "neutral")
    c.expr(W(8, "menatap"), "neutral")
    # semua tertarik ke satu titik
    c.move(W(10, "ketarik"), W(10, "titik") + 0.3, tgt_, kind="in")
    c.hide(W(11, "Sekarang") + 4.0)

# retak di cermin yang disentuh (panel 0 di depan kamera): garis hitam menjalar
crack_pt = MR + V(PANE_X - 0.06, 0.0, 1.3)
cracks = []
for k_ in range(9):
    ang = math.radians(k_ * 40 + 7)
    pts = [crack_pt, crack_pt + V(0, 0.5 * math.cos(ang) * 0.6, 0.5 * math.sin(ang) * 0.6),
           crack_pt + V(0, 0.8 * math.cos(ang + 0.3), 0.8 * math.sin(ang + 0.3))]
    cracks.append(tube(pts, 0.045, M("#0c0c10"), seg=5, name="crack"))
for ob in cracks:
    show_at(ob, W(9, "retak"), None)

# ending: celah tertutup, orang lewat seperti biasa
show_at(SEAL, W(11, "kotanya") - 0.2, None)
for j, c in enumerate(crowd):
    c.show(W(11, "kotanya") - 0.3)
    c.walk(W(11, "kotanya") - 0.2, t_end, AL + V(-2.5 + j * 1.0, 6 + j * 2.0, Z), hz=1.1 + 0.05 * j)
# topi hero tertinggal tepat di sambungan tutup celah
cap = group([cyl(0.14, 0.05, AL + V(0.4, 1.2, 0.08), M("#2b2b33"), seg=16, name="cap_top"),
             cyl(0.2, 0.02, AL + V(0.4, 1.25, 0.08), M("#2b2b33"), seg=16, name="cap_brim")], "cap")
show_at(cap, W(11, "siapa") - 0.6, None)

# ============================================================ kamera
c1 = Cam(0.0, l[0][1] + 0.25, hero_al, size="full", height="chest", yaw=25, dist=2.8, pitch=-4, screen=(0.5, 0.52), look=S, name="hook").follow(hero_al).hook(0.9).arc(-12)
c2 = Cam(l[1][0] - 0.1, W(1, "terpotong"), P(AL, 0, 1.2, 0.0), size="wide", height="high", yaw=-25, dist=8, look=S, name="cut").push(0.3)
c3 = Cam(W(1, "terpotong"), l[2][0] - 0.1, hero_al, size="medium", height="chest", yaw=-30, look=S, name="walk_edge").follow(hero_al)
c4 = Cam(l[2][0] - 0.1, W(2, "cuma") + 0.4, P(AL, 0, 1.25, -2.0), size="medium", height="eye", yaw=0, dist=6, pitch=-40, look=S, name="look_down").push(0.3)
c5 = Cam(W(2, "cuma") + 0.4, l[3][0] - 0.1, P(AL, 0, 1.25, -6.0), size="medium", height="eye", yaw=0, dist=10, pitch=-50, look=S, name="deeper").push(0.3)
c6 = Cam(l[3][0] - 0.1, W(3, "lalu") - 0.15, hero_al, size="mcu", height="chest", yaw=-20, look=S, into="cut", name="slip").push(0.5)
c7 = Cam(W(3, "lalu") - 0.15, l[4][0] - 0.05, hero_al, size="medium", height="eye", yaw=-90, dist=2.6, pitch=0, look=S, into="cut", name="fall").follow(hero_al)
c8 = Cam(l[4][0] - 0.05, W(4, "ruang"), hero_mr, size="medium", height="low", yaw=10, look=I, name="land").push(0.4)
c9 = Cam(W(4, "ruang"), l[5][0] - 0.1, P(MR, 0, 0, 1.6), size="wide", height="eye", yaw=0, dist=4.2, look=I, name="room").orbit(70)
c10 = Cam(l[5][0] - 0.1, l[6][0] - 0.1, P(MR, 0, 1.4, 1.2), size="wide", height="eye", yaw=-20, dist=3.6, look=I, name="sides").orbit(-50)
c11 = Cam(l[6][0] - 0.1, W(6, "sampai") - 0.15, REF[5][0], size="cu", height="eye", yaw=0, look=I, name="kecil").push(0.3)
c12 = Cam(W(6, "sampai") - 0.15, l[7][0] - 0.1, REF[10][0], size="cu", height="eye", yaw=0, look=I, name="tua").push(0.3)
c13 = Cam(l[7][0] - 0.1, l[8][0] - 0.05, P(MR, 0, 0, 1.4), size="wide", height="eye", yaw=60, dist=4.0, look=I, name="calm").orbit(30)
c14 = Cam(l[8][0] - 0.05, l[9][0] - 0.1, hero_mr, size="cu", height="eye", yaw=-12, look=I, into="cut", name="stare").push(0.5)
c15 = Cam(l[9][0] - 0.1, l[10][0] - 0.05, crack_pt, size="mcu", height="eye", yaw=-60, dist=3.2, look=I, into="cut", name="touch").push(0.4).shake(W(9, "retak"))
c16 = Cam(l[10][0] - 0.05, W(11, "Sekarang") + 0.1, P(MR, 0, 0.7, 1.4), size="medium", height="eye", yaw=0, look=I, name="pulled").pull(0.5)
c17 = Cam(W(11, "Sekarang") + 0.1, W(11, "kotanya") - 0.1, hero_mr, size="cu", height="eye", yaw=-25, look=I, name="dizzy").arc(20)
c18 = Cam(W(11, "kotanya") - 0.1, t_end, P(AL, 0, 1.2, 1.0), size="wide", height="chest", yaw=-15, dist=8, look=SG, into="cut", name="forgot").push(0.5)

for m_ in bpy.data.materials:      # Blender 4.0: kartu bayangan harus BLEND, kalau tidak jadi kotak hitam
    if m_.name.startswith("contact_shadow"):
        try: m_.blend_method = "BLEND"; m_.shadow_method = "NONE"
        except Exception: pass
