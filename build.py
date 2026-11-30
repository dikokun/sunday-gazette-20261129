# Layout for THE SUNDAY GAZETTE rev 8 (PADAT / wire-density edition)
# — news-image-20261129. Built after viewing the CURRENT live top 3
# (leon-2 #1, dany-irfansyah #2, rizzn-67 #4, artifacts in ../atm-live/)
# on the user's order: their pages fill every gap with small details
# that COMPLETE the news (turnout %, majority line, third-tanker
# claim, 189 days in orbit), not decoration. Changes vs rev 7:
#   - 60 stories (was 47): 13 briefs added from the field's verified
#     pool; Kamchatka demoted to a brief, the Aleutian M7.5 (pictured
#     on both #1 and #2, missed by rev 7's slate) becomes mid 15.
#   - Spain updated to the completed count both top pages carry:
#     PP 132 + Vox 52 = 184, PSOE 116, others 50, turnout 79.5%.
#   - Hero 1 keeps the Gazette's own congress-building scene over
#     the counted seat bar. (Two chart drafts — the leaders'
#     hemicycle arc, then a waffle grid — were both cut: the first
#     was copied form, the second the user called irrelevant. The
#     news scene + labelled seat bar carry the story and the data.)
#   - Decks enriched with the completing fact (drivers freed, drone
#     downed, 59.8%, Verstappen 4th, drone-night counts in hero 3).
#   - ALSO is full width: 45 briefs in 4 columns. (A world locator
#     map sat under the last column twice and was cut twice; the
#     user's final word: no map at all - "maksa banget".)
#   - Bottom carries an EDITOR'S CHECK self-audit strip (leon-2's
#     device) instead of dead footer air.
# Briefs stay at a fixed 9.5px, never shrunk; headlines Title Case.
import math
import os
from collections import Counter
from PIL import Image, ImageDraw
import slate
import scenes

W = H = 1024
M = 16
INK = (26, 28, 34)
PAPER = (250, 246, 236)
NAVY = (24, 42, 72)
NAVY2 = (16, 30, 54)
CRIMSON = (176, 42, 48)
GRAY = (96, 100, 108)
CHIPCOL = {"OFFICIAL": (30, 110, 62), "CONFIRMED": (36, 84, 148),
           "REPORTED": (196, 130, 20), "CLAIM": (176, 42, 48)}

_DIR = os.path.dirname(os.path.abspath(__file__))


def _fp(name):
    return os.path.join(_DIR, "fonts", name)


F_SERIF = _fp("DejaVuSerif-Bold.ttf")
F_SERIF_B = _fp("LiberationSerif-Bold.ttf")
F_SANS = _fp("LiberationSans-Regular.ttf")
F_SANS_B = _fp("LiberationSans-Bold.ttf")

from PIL import ImageFont


def F(path, size):
    return ImageFont.truetype(path, int(size))


def tw(d, text, font):
    return d.textlength(text, font=font)


def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for wd in text.split():
        t = (cur + " " + wd).strip()
        if cur and tw(d, t, font) > maxw:
            lines.append(cur)
            cur = wd
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


def chip(d, x, y, label):
    f = F(F_SANS_B, 8)
    wdt = tw(d, label, f) + 10
    d.rectangle([x, y, x + wdt, y + 13], fill=CHIPCOL[label])
    d.text((x + 5, y + 2.5), label, font=f, fill=(255, 255, 255))
    return wdt


def card_header(d, x, y, wdt, num, place, src):
    d.rectangle([x, y, x + wdt, y + 19], fill=NAVY2)
    ns = str(num)
    nf = F(F_SANS_B, 11)
    d.text((x + 6, y + 3.5), ns, font=nf, fill=(250, 214, 90))
    px = x + 6 + tw(d, ns, nf) + 7
    d.text((px, y + 4.5), place, font=F(F_SANS_B, 9.5), fill=(255, 255, 255))
    sf = F(F_SANS, 7.5)
    sw = tw(d, src, sf)
    assert px + tw(d, place, F(F_SANS_B, 9.5)) < x + wdt - sw - 8, \
        f"card header overlap: {place} / {src}"
    d.text((x + wdt - sw - 5, y + 5.5), src, font=sf, fill=(190, 198, 214))


def tag_bar(d, x, y, wdt, tag, hgt=14, fsize=9):
    d.rectangle([x, y, x + wdt, y + hgt], fill=NAVY)
    f = F(F_SANS_B, fsize)
    d.text((x + (wdt - tw(d, tag, f)) / 2, y + (hgt - fsize) / 2 - 0.5), tag,
           font=f, fill=(255, 255, 255))


def seat_bar(d, x, y, wdt, hgt=14):
    # Spain's completed count, drawn to scale (of 350), bloc order as
    # on the live #1 page: PP / Vox / Others / PSOE.
    parts = [(132, (36, 84, 148), "PP 132"), (52, (52, 130, 66), "VOX 52"),
             (50, (122, 118, 110), "OTH 50"), (116, (196, 52, 56), "PSOE 116")]
    f = F(F_SANS_B, 8)
    cx = x
    for n, col, lab in parts:
        seg = wdt * n / 350
        assert tw(d, lab, f) + 6 < seg, f"seat label {lab} wider than segment"
        d.rectangle([cx, y, cx + seg, y + hgt], fill=col)
        d.text((cx + (seg - tw(d, lab, f)) / 2, y + 3), lab, font=f,
               fill=(255, 255, 255))
        cx += seg


def barchart(d, x, y, w, h):
    # Spain's seats as vertical columns, heights proportional to the
    # counted seats (user's direction: "diagram persegi panjang yang
    # menjulur ke atas, sesuaikan dengan votenya"). Descending order,
    # value on top of each column, party name under the baseline.
    data = [(132, (36, 84, 148), "PP"), (116, (196, 52, 56), "PSOE"),
            (52, (52, 130, 66), "VOX"), (50, (122, 118, 110), "OTH")]
    base = y + h - 13
    top_max = 52.0
    # light gridlines at 25/50/75/100 seats
    gf = F(F_SANS, 6.5)
    for seats in (50, 100):
        gy = base - top_max * seats / 132
        d.line([x + 4, gy, x + w - 4, gy], fill=(214, 210, 198), width=1)
        d.text((x + w - 6 - tw(d, str(seats), gf), gy - 8), str(seats),
               font=gf, fill=(150, 146, 136))
    gap = 10 if w < 260 else 16
    colw = (w - 8 - 3 * gap) / 4
    x0 = x + (w - (4 * colw + 3 * gap)) / 2
    vf = F(F_SANS_B, 10)
    nf = F(F_SANS_B, 8.5)
    for i, (seats, col, name) in enumerate(data):
        cx = x0 + i * (colw + gap)
        chh = top_max * seats / 132
        d.rectangle([cx, base - chh, cx + colw, base], fill=col)
        lab = str(seats)
        d.text((cx + (colw - tw(d, lab, vf)) / 2, base - chh - 12), lab,
               font=vf, fill=INK)
        d.text((cx + (colw - tw(d, name, nf)) / 2, base + 3), name,
               font=nf, fill=(52, 56, 64))
    d.line([x + 4, base, x + w - 4, base], fill=INK, width=1)


def ballot(d, x, y, w, h):
    # The Gazette's ballot box (from the rev 7 Spain scene): crimson
    # box, white slip with a green check going in. Kept beside the
    # bar chart on the user's word — the vote picture stays.
    gy = y + h - 4
    d.polygon([(x, y + h * 0.30), (x + w, y + h * 0.30),
               (x + w * 0.84, gy), (x + w * 0.16, gy)], fill=CRIMSON)
    d.rectangle([x, y + h * 0.25, x + w, y + h * 0.30], fill=(140, 32, 38))
    sx0, sx1 = x + w * 0.29, x + w * 0.71
    d.rectangle([sx0, y + h * 0.02, sx1, y + h * 0.27],
                fill=(252, 250, 244), outline=(150, 146, 134))
    d.line([sx0 + w * 0.08, y + h * 0.145, sx0 + w * 0.185, y + h * 0.215],
           fill=(36, 110, 62), width=3)
    d.line([sx0 + w * 0.185, y + h * 0.215, sx0 + w * 0.36, y + h * 0.075],
           fill=(36, 110, 62), width=3)


def check_slate():
    tally = Counter()
    for h in slate.HEROES:
        tally[h[5].split(' · ')[0]] += 1
    for m in slate.MIDS:
        tally[m[5].split(' · ')[0]] += 1
    for b in slate.BRIEFS:
        tally[b[4]] += 1
    for name, n, _c in slate.REGIONS:
        assert tally[name] == n, f"region {name}: slate says {n}, cards tally {tally[name]}"
    assert sum(tally.values()) == 60, sum(tally.values())
    for i, b in enumerate(slate.BRIEFS):
        assert b[0] == 16 + i, f"brief numbering broken at {b[0]}"


def render():
    check_slate()
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- top bar
    d.rectangle([0, 0, W, 22], fill=NAVY2)
    d.text((M, 4.5), slate.TOP_LEFT, font=F(F_SANS_B, 10), fill=(255, 255, 255))
    tr = slate.TOP_RIGHT
    d.text((W - M - tw(d, tr, F(F_SANS_B, 10)), 4.5), tr,
           font=F(F_SANS_B, 10), fill=(250, 214, 90))

    # ---- masthead
    tf = F(F_SERIF, 42)
    d.text(((W - tw(d, slate.TITLE, tf)) / 2, 25), slate.TITLE, font=tf, fill=INK)
    kf = F(F_SERIF_B, 13)
    d.text(((W - tw(d, slate.KICKER, kf)) / 2, 74), slate.KICKER, font=kf,
           fill=CRIMSON)
    d.line([M, 92, W - M, 92], fill=INK, width=2)

    # ---- region chips
    y = 98
    f = F(F_SANS_B, 9.5)
    labels = [f"{name} {n}" for name, n, _ in slate.REGIONS]
    nat = [tw(d, lab, f) + 14 for lab in labels]
    gaps = 6 * (len(labels) - 1)
    extra = (W - 2 * M - gaps - sum(nat)) / len(labels)
    x = M
    for (name, n, col), lab, w0 in zip(slate.REGIONS, labels, nat):
        wdt = w0 + extra
        rgb = tuple(int(col[i:i + 2], 16) for i in (1, 3, 5))
        d.rectangle([x, y, x + wdt, y + 14], fill=rgb)
        d.text((x + (wdt - tw(d, lab, f)) / 2, y + 2.5), lab, font=f,
               fill=(255, 255, 255))
        x += wdt + 6

    # ---- stat strip (big number + the fact that completes it)
    d.rectangle([M, 116, W - M, 146], fill=(253, 250, 242))
    d.line([M, 116, W - M, 116], fill=INK, width=1)
    d.line([M, 146, W - M, 146], fill=INK, width=1)
    sw = (W - 2 * M) / 6
    for i, (big, small) in enumerate(slate.STATS):
        sx = M + i * sw
        if i:
            d.line([sx, 121, sx, 141], fill=(196, 188, 168), width=1)
        bf = F(F_SERIF_B, 20)
        d.text((sx + (sw - tw(d, big, bf)) / 2, 117), big, font=bf,
               fill=CRIMSON)
        sf = F(F_SANS_B, 7)
        lines = wrap(d, small, sf, sw - 8)
        assert len(lines) == 1, f"stat label wraps: {small}"
        d.text((sx + (sw - tw(d, lines[0], sf)) / 2, 138), lines[0],
               font=sf, fill=(52, 56, 64))

    # ---- timeline
    y = 152
    lab = "THE DAY IN UTC"
    d.text((M, y), lab, font=F(F_SANS_B, 9.5), fill=CRIMSON)
    x0 = M + tw(d, lab, F(F_SANS_B, 9.5)) + 14
    stops = []
    content = 0.0
    for t, ev in slate.TIMELINE:
        wt = tw(d, t, F(F_SANS_B, 9.5))
        we = tw(d, ev, F(F_SANS, 9.5))
        stops.append((t, ev, wt, we))
        content += wt + 4 + we
    gap = (W - M - x0 - content) / (len(stops) - 1)
    assert gap >= 6, f"timeline overfull: gap {gap}"
    x = x0
    for t, ev, wt, we in stops:
        d.text((x, y), t, font=F(F_SANS_B, 9.5), fill=INK)
        x += wt + 4
        d.text((x, y), ev, font=F(F_SANS, 9.5), fill=(60, 64, 72))
        x += we + gap
    assert abs(x - gap - (W - M)) < 1.5, f"timeline ends at {x - gap}"
    d.line([M, 168, W - M, 168], fill=INK, width=1)

    # ---- heroes
    hy, hw, hh = 174, 325, 218
    for i, (key, num, place, chp, tag, section, head, deck, src) in enumerate(slate.HEROES):
        x = M + i * (hw + 9)
        d.rectangle([x, hy, x + hw, hy + hh], outline=(180, 176, 164), width=1)
        card_header(d, x, hy, hw, num, place, src)
        if key == "spain":
            barchart(d, x + 1, hy + 20, 204, 84)
            ballot(d, x + 222, hy + 22, 92, 80)
        else:
            img.paste(scenes.SCENES[key](hw - 2, 84), (x + 1, hy + 20))
        if key == "spain":
            seat_bar(d, x + 1, hy + 104, hw - 2)
        else:
            tag_bar(d, x + 1, hy + 104, hw - 2, tag)
        sy = hy + 122
        d.text((x + 8, sy), section, font=F(F_SANS_B, 8.5), fill=CRIMSON)
        chip(d, x + hw - 8 - (tw(d, chp, F(F_SANS_B, 8)) + 10), sy - 2, chp)
        hf = F(F_SERIF_B, 16.5)
        lines = wrap(d, head, hf, hw - 16)
        assert len(lines) <= 2, f"hero headline {num}: {lines}"
        for li, ln in enumerate(lines):
            d.text((x + 8, sy + 13 + li * 17), ln, font=hf, fill=INK)
        df = F(F_SANS, 9)
        dlines = wrap(d, deck, df, hw - 16)
        used = 122 + 13 + len(lines) * 17 + 4 + len(dlines) * 11
        assert used <= hh, f"hero deck {num}: ends at +{used} of {hh}"
        for li, ln in enumerate(dlines):
            d.text((x + 8, sy + 13 + len(lines) * 17 + 4 + li * 11), ln,
                   font=df, fill=(40, 44, 52))

    # ---- mids (6 x 2 grid, 12 cards)
    mw = 158
    gap6 = (W - 2 * M - 6 * mw) / 5
    for row in range(2):
        my = 398 + row * 140
        for c in range(6):
            key, num, place, chp, tag, section, head, deck, src = slate.MIDS[row * 6 + c]
            x = int(M + c * (mw + gap6))
            d.rectangle([x, my, x + mw, my + 134], outline=(180, 176, 164), width=1)
            card_header(d, x, my, mw, num, place, src)
            img.paste(scenes.SCENES[key](mw - 2, 34), (x + 1, my + 20))
            tag_bar(d, x + 1, my + 54, mw - 2, tag, hgt=11, fsize=7.5)
            sy = my + 67
            d.text((x + 5, sy), section, font=F(F_SANS_B, 6.8), fill=CRIMSON)
            chip(d, x + mw - 5 - (tw(d, chp, F(F_SANS_B, 8)) + 10), sy - 2, chp)
            hf = F(F_SERIF_B, 11.5)
            lines = wrap(d, head, hf, mw - 10)
            assert len(lines) <= 2, f"mid headline {num}: {lines}"
            for li, ln in enumerate(lines):
                d.text((x + 5, sy + 11 + li * 13), ln, font=hf, fill=INK)
            df = F(F_SANS, 8)
            dlines = wrap(d, deck, df, mw - 10)
            used = 67 + 11 + len(lines) * 13 + 3 + len(dlines) * 9.0
            assert used <= 134, f"mid deck {num}: ends at +{used} of 134"
            for li, ln in enumerate(dlines):
                d.text((x + 5, sy + 11 + len(lines) * 13 + 3 + li * 9.0), ln,
                       font=df, fill=(40, 44, 52))

    # ---- ALSO briefs, full width, 4 columns (12/11/11/11)
    ay = 684
    d.line([M, ay - 6, W - M, ay - 6], fill=INK, width=1)
    d.text((M, ay), "ALSO ON SUNDAY 29 NOVEMBER \u2014 45 MORE DATED STORIES, NUMBERED 16\u201360",
           font=F(F_SANS_B, 12), fill=INK)
    colx = [M + i * 248 for i in range(4)]
    colw = 238
    fy = ay + 15
    FB, FR = F(F_SANS_B, 9.5), F(F_SANS, 9.5)
    counts = [12, 11, 11, 11]
    cols, pos = [], 0
    for n in counts:
        cols.append(slate.BRIEFS[pos:pos + n])
        pos += n
    region_rgb = {name: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
                  for name, _n, h in slate.REGIONS}
    for ci, col in enumerate(cols):
        for ri, (num, place, text, src, region) in enumerate(col):
            yy = fy + ri * 18.6
            tx = colx[ci]
            ns = str(num)
            rcol = region_rgb[region]
            cy = yy + 8.8
            d.ellipse([tx, cy - 6.5, tx + 13, cy + 6.5], fill=rcol)
            d.text((tx + 6.5, cy), ns, font=F(F_SANS_B, 8.5),
                   fill=(255, 255, 255), anchor="mm")
            tx += 16
            tokens = [(wd, FB, INK) for wd in (place + " \u2014").split()]
            tokens += [(wd, FR, (40, 44, 52)) for wd in text.split()]
            tokens += [(f"({src})", FR, GRAY)]
            avail = colw - 16
            lines, cur, curw = [], [], 0.0
            for wd, fnt, colr in tokens:
                wdw = tw(d, wd, fnt)
                add = wdw if not cur else wdw + tw(d, " ", fnt)
                if cur and curw + add > avail:
                    lines.append(cur)
                    cur, curw = [(wd, fnt, colr)], wdw
                else:
                    cur.append((wd, fnt, colr))
                    curw += add
            if cur:
                lines.append(cur)
            assert len(lines) <= 2, f"brief {num} wraps to {len(lines)} lines"
            for li, line in enumerate(lines):
                lx = tx
                for wd, fnt, colr in line:
                    d.text((lx, yy + li * 9.3), wd, font=fnt, fill=colr)
                    lx += tw(d, wd, fnt) + tw(d, " ", fnt)

    # ---- DATE CHECK (tab at left, legend folded in)
    dy = 928
    d.rectangle([M, dy, W - M, 980], outline=CRIMSON, width=2)
    d.rectangle([M, dy, M + 86, 980], fill=CRIMSON)
    d.text((M + 43, dy + 19), "DATE", font=F(F_SANS_B, 11),
           fill=(255, 255, 255), anchor="mm")
    d.text((M + 43, dy + 32), "CHECK", font=F(F_SANS_B, 11),
           fill=(255, 255, 255), anchor="mm")
    dcf = F(F_SANS, 9)
    dlines = wrap(d, slate.DATE_CHECK, dcf, W - 2 * M - 106)
    assert len(dlines) <= 4, f"date check {len(dlines)} lines"
    for li, ln in enumerate(dlines):
        d.text((M + 96, dy + 5 + li * 11), ln, font=dcf, fill=(40, 44, 52))

    # ---- EDITOR'S CHECK strip (the audit, in the open)
    ey = 988
    ef = F(F_SANS, 8.5)
    elines = wrap(d, slate.FOOTER, ef, W - 2 * M)
    assert len(elines) <= 2, f"editor's check {len(elines)} lines"
    for li, ln in enumerate(elines):
        d.text(((W - tw(d, ln, ef)) / 2, ey + li * 12), ln, font=ef,
               fill=(52, 56, 64))
    return img


def main(out=None):
    img = render()
    out = out or os.path.join(_DIR, "entry.png")
    img.save(out)
    return out


if __name__ == "__main__":
    p = main()
    print(p, os.path.getsize(p))
