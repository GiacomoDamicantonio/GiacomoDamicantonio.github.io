#!/usr/bin/env python3
"""Draws the five teaser figures of the selected publications as SVG files.

Usage (from the root of the site):  python3 tools/make_figures.py assets/img

Style and colours as in the WACV 2027 posters:
  ours = orange, existing or standard parts = blue, frozen = grey, light grey ground,
  dashed = used in training only.

Each figure follows one real example of its paper. The images and the numbers are in
tools/figure_sources/, and tools/figure_sources/README.md says where each one comes from.
The files are written into the SVG, together with the Lato font, because an SVG that a
page shows as an image cannot load other files.
"""
import base64
import json
import os
import sys

OUT = sys.argv[1]
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "figure_sources")
FONT_FILE = os.path.join(HERE, os.pardir, "assets", "fonts", "lato-latin-400-normal.woff2")
W, H = 480, 300

INK = "#000000"
GROUND = "#F2F2F2"
AXIS = "#7F7F7F"
BORDER = "#B5B5B5"
BASE_G = "#DEDEDE"
STD_G, STD, STD_L = "#DAE3F3", "#8FAADC", "#5B7DBE"
OURS_G, OURS, OURS_L, ORANGE = "#FBE5D6", "#F5BA91", "#D98A52", "#D9691E"
FROZEN, FROZEN_L = "#C9C6C6", "#8A8686"
FONT = ("Lato, ui-sans-serif, system-ui, -apple-system, 'Segoe UI', Roboto, "
        "'Helvetica Neue', Arial, sans-serif")
FS = 21  # label size in drawing units
MIME = {"jpg": "image/jpeg", "png": "image/png", "woff2": "font/woff2"}


def f(x):
    return ("%.1f" % x).rstrip("0").rstrip(".")


def pts(points):
    return " ".join("%s,%s" % (f(x), f(y)) for x, y in points)


def data_uri(path):
    with open(path, "rb") as fh:
        body = base64.b64encode(fh.read()).decode("ascii")
    return "data:%s;base64,%s" % (MIME[path.rsplit(".", 1)[1]], body)


def text(x, y, s, anchor="start", size=FS, weight=None, fill=INK, extra=""):
    w = ' font-weight="%s"' % weight if weight else ""
    return '<text x="%s" y="%s" text-anchor="%s" font-size="%s"%s fill="%s"%s>%s</text>' % (
        f(x), f(y), anchor, size, w, fill, extra, s)


def line(x1, y1, x2, y2, stroke=INK, sw=1.8, extra=""):
    return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="%s"%s/>' % (
        f(x1), f(y1), f(x2), f(y2), stroke, sw, extra)


def arrow(x1, y1, x2, y2, stroke=INK, sw=1.8, extra=""):
    mid = "ao" if stroke == ORANGE else "a"
    return line(x1, y1, x2, y2, stroke, sw, ' marker-end="url(#%s)"%s' % (mid, extra))


def rect(x, y, w, h, fill, stroke, sw=1.8, rx=5, extra=""):
    return '<rect x="%s" y="%s" width="%s" height="%s" rx="%s" fill="%s" stroke="%s" stroke-width="%s"%s/>' % (
        f(x), f(y), f(w), f(h), rx, fill, stroke, sw, extra)


def poly(points, fill, stroke, sw=1.8, extra=""):
    return '<polygon points="%s" fill="%s" stroke="%s" stroke-width="%s" stroke-linejoin="round"%s/>' % (
        pts(points), fill, stroke, sw, extra)


def polyline(points, stroke, sw=2.2):
    return '<polyline points="%s" fill="none" stroke="%s" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"/>' % (
        pts(points), stroke, sw)


def circle(cx, cy, r, fill, stroke, sw=2):
    return '<circle cx="%s" cy="%s" r="%s" fill="%s" stroke="%s" stroke-width="%s"/>' % (
        f(cx), f(cy), f(r), fill, stroke, sw)


def image(name, x, y, w, h, border=AXIS, sw=1.6, dash=False):
    """A real image from tools/figure_sources, with a thin frame."""
    d = ' stroke-dasharray="6 4"' if dash else ""
    return [
        '<image href="%s" x="%s" y="%s" width="%s" height="%s" preserveAspectRatio="xMidYMid slice"/>' % (
            data_uri(os.path.join(SRC, name)), f(x), f(y), f(w), f(h)),
        rect(x, y, w, h, "none", border, sw, 0, d),
    ]


def svg(title, body, defs=""):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" '
        'font-family="%s" font-size="%d">\n'
        "<title>%s</title>\n"
        "<defs>\n"
        "<style>@font-face{font-family:Lato;font-weight:400;font-style:normal;"
        "src:url(%s) format('woff2')}</style>\n"
        '<marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" '
        'markerWidth="11" markerHeight="11" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="%s"/></marker>\n'
        '<marker id="ao" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" '
        'markerWidth="12" markerHeight="12" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="%s"/></marker>\n'
        '<marker id="ag" viewBox="0 0 10 10" refX="9" refY="5" markerUnits="userSpaceOnUse" '
        'markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 1 L10 5 L0 9z" fill="%s"/></marker>\n'
        "%s</defs>\n"
        '<rect width="%d" height="%d" fill="%s"/>\n'
        "%s\n</svg>\n" % (W, H, W, H, FONT, FS, title, data_uri(FONT_FILE), INK, ORANGE, FROZEN_L, defs, W, H, GROUND, body)
    )


# --------------------------------------------------------------------------
# 1. GS-MoE: top-k snippets (existing) against Gaussian kernels (ours)
#    Example: the training video of Figures 2 and 3 of the paper.
# --------------------------------------------------------------------------
def fig_gsmoe():
    with open(os.path.join(SRC, "gsmoe_scores.json")) as fh:
        d = json.load(fh)
    score, tgs = d["score"], d["temporal_gaussian_splatting"]
    last = float(d["snippets"] - 1)
    x0, x1, hh = 40, 452, 70

    def X(s):
        return x0 + s / last * (x1 - x0)

    def panel(base, title):
        out = [text(x0, base - hh - 20, title)]
        for a, e in d["ground_truth"]:
            out.append(rect(X(a - 0.5), base - hh, X(e + 0.5) - X(a - 0.5), hh, BASE_G, "none", 0, 0))
        out.append(arrow(x0 - 4, base, x1 + 10, base, AXIS, 1.6))
        out.append(text(18, base - hh / 2.0, "score", "middle", 19,
                        extra=' transform="rotate(-90 18 %s)"' % f(base - hh / 2.0)))
        return out

    def curve(base):
        return polyline([(X(s), base - hh * v) for s, v in enumerate(score)], INK, 2.2)

    b = []
    base_a, base_b = 120, 260

    # Row a: existing approach, only the top-k snippets are supervised.
    b += panel(base_a, "Existing: top-k snippets")
    b.append(rect(x1 - 132, base_a - hh - 33, 16, 13, BASE_G, BORDER, 1, 0))
    b.append(text(x1 + 2, base_a - hh - 20, "ground truth", "end", 19))
    for s in d["top_10_snippets"]:
        b.append(line(X(s), base_a, X(s), base_a - hh * score[s], STD_L, 1.5))
    b.append(curve(base_a))
    for s in d["top_10_snippets"]:
        b.append(circle(X(s), base_a - hh * score[s], 3.2, STD, STD_L, 1.2))

    # Row b: ours, one Gaussian kernel on each peak of the score.
    b += panel(base_b, "Ours: Gaussian kernels")
    area = [(X(0), base_b)] + [(X(s), base_b - hh * v) for s, v in enumerate(tgs)] + [(X(last), base_b)]
    b.append('<polygon points="%s" fill="%s"/>' % (pts(area), OURS))
    seg = []
    for s, v in enumerate(tgs + [0.0]):
        if v > 0.004 and s < len(tgs):
            seg.append((X(s), base_b - hh * v))
        elif seg:
            b.append(polyline(seg, OURS_L, 1.8))
            seg = []
    b.append(curve(base_b))
    b.append(text(x1 + 8, base_b + 24, "time", "end", 19))
    return svg("The anomaly score of one video, with the top-k snippets and with Gaussian kernels", "\n".join(b))


# --------------------------------------------------------------------------
# 2. PI-VAD: five modalities induced into the RGB model, in training only
#    Example: the shoplifting video of Figure 1 of the paper.
# --------------------------------------------------------------------------
def fig_pivad():
    b = []
    tw, th, ty = 84, 58, 34
    xs = [12, 105, 198, 291, 384]
    names = ["text", "pose", "depth", "masks", "flow"]
    files = [None, "pivad_pose.jpg", "pivad_depth.jpg", "pivad_masks.jpg", None]
    mx, my, mw, mh = 176, 166, 128, 46     # the RGB model
    for i, (x, name, fn) in enumerate(zip(xs, names, files)):
        b.append(text(x + tw / 2.0, ty - 10, name, "middle", 19))
        if fn:
            b += image(fn, x, ty, tw, th, INK, 1.6, True)
        else:
            b.append(rect(x, ty, tw, th, "#FFFFFF", INK, 1.6, 0, ' stroke-dasharray="6 4"'))
        tx = mx + mw / 2.0 + (i - 2) * 22
        b.append(arrow(x + tw / 2.0, ty + th + 4, tx, my - 4, ORANGE, 2.4))
    # The text modality is a prompt with the name of the class.
    b.append(text(xs[0] + tw / 2.0, ty + 26, "a photo of", "middle", 14))
    b.append(text(xs[0] + tw / 2.0, ty + 44, "shoplifting", "middle", 14))
    # The paper has no flow image of this video: a few motion vectors stand for it.
    fx, fy = xs[4], ty
    for ax, ay, dx, dy in ((16, 18, 15, -6), (42, 15, 16, 3), (67, 21, -13, 7),
                           (17, 42, 14, 5), (41, 44, 17, -7), (68, 46, -14, -3)):
        b.append(line(fx + ax - dx / 2.0, fy + ay - dy / 2.0, fx + ax + dx / 2.0, fy + ay + dy / 2.0,
                      FROZEN_L, 1.6, ' marker-end="url(#ag)"'))

    # The video, the RGB model and its output.
    vw, vh = 104, 72
    vx, vy = 12, my + mh / 2.0 - vh / 2.0
    b += image("pivad_rgb.jpg", vx, vy, vw, vh)
    b.append(text(vx + vw / 2.0, vy + vh + 22, "RGB video", "middle", 19))
    b.append(arrow(vx + vw + 4, my + mh / 2.0, mx - 5, my + mh / 2.0))
    b.append(rect(mx, my, mw, mh, STD_G, STD_L, 2, 6))
    b.append(text(mx + mw / 2.0, my + mh / 2.0 + 7, "RGB model", "middle"))
    b.append(arrow(mx + mw + 4, my + mh / 2.0, mx + mw + 48, my + mh / 2.0))
    b.append(text(mx + mw + 58, my + mh / 2.0 - 4, "anomaly", "start"))
    b.append(text(mx + mw + 58, my + mh / 2.0 + 19, "score", "start"))

    # Legend: the two signs used in the figure.
    lx, ly = 176, 268
    b.append(arrow(lx, ly, lx + 34, ly, ORANGE, 2.4))
    b.append(text(lx + 44, ly + 7, "induction", "start", 19))
    b.append(rect(lx + 138, ly - 9, 30, 18, "#FFFFFF", INK, 1.6, 0, ' stroke-dasharray="6 4"'))
    b.append(text(lx + 178, ly + 7, "training only", "start", 19))
    return svg("Five modalities of a shoplifting video are induced into an RGB model", "\n".join(b))


# --------------------------------------------------------------------------
# 3. SPECTRE: local and global ViT for CT, self-distillation and report alignment
#    Example: the CT scan and the report of the overview figure of the paper.
# --------------------------------------------------------------------------
def fig_spectre():
    b = []
    # CT volume: the front face is a real slice, split into windows.
    x, y, s, o = 16, 86, 96, 20
    b.append(poly([(x, y), (x + o, y - o), (x + s + o, y - o), (x + s, y)], BASE_G, AXIS, 1.6))
    b.append(poly([(x + s, y), (x + s + o, y - o), (x + s + o, y + s - o), (x + s, y + s)], FROZEN, AXIS, 1.6))
    b += image("spectre_ct.jpg", x, y, s, s)
    c = s / 3.0
    for i in (1, 2):
        b.append(line(x + i * c, y, x + i * c, y + s, "#FFFFFF", 1.2, ' stroke-opacity="0.6"'))
        b.append(line(x, y + i * c, x + s, y + i * c, "#FFFFFF", 1.2, ' stroke-opacity="0.6"'))
    b.append(rect(x + 2 * c, y + c, c, c, "none", ORANGE, 2.6, 0))
    b.append(text(x + s / 2.0 + 8, y + s + 25, "CT scan", "middle"))
    my = y + s / 2.0

    # Local ViT, window tokens, global ViT, scan embedding.
    lx = 156
    b.append(arrow(x + s + 3, my, lx - 5, my))
    b.append(poly([(lx, my - 42), (lx + 84, my - 28), (lx + 84, my + 28), (lx, my + 42)], OURS, OURS_L, 2))
    b.append(text(lx + 42, my - 3, "local", "middle", 20))
    b.append(text(lx + 42, my + 19, "ViT", "middle", 20))
    tx = lx + 84 + 14
    for i in range(4):
        b.append(rect(tx, my - 37 + i * 19, 15, 15, OURS_G, OURS_L, 1.6, 2))
    gx = tx + 15 + 14
    b.append(poly([(gx, my - 42), (gx + 88, my - 28), (gx + 88, my + 28), (gx, my + 42)], OURS, OURS_L, 2))
    b.append(text(gx + 44, my - 3, "global", "middle", 20))
    b.append(text(gx + 44, my + 19, "ViT", "middle", 20))
    ex = gx + 88 + 36
    b.append(arrow(gx + 88 + 3, my, ex - 15, my))
    b.append(circle(ex, my, 11, OURS, OURS_L))

    # Self-distillation on the local ViT: a dashed loop, training only.
    b.append('<path d="M%s %s C %s %s, %s %s, %s %s" fill="none" stroke="%s" stroke-width="1.8" '
             'stroke-dasharray="6 4" marker-end="url(#a)"/>' % (
                 f(lx + 62), f(my - 35), f(lx + 78), f(my - 84), f(lx + 6), f(my - 84), f(lx + 20), f(my - 42), INK))
    b.append(text(lx + 42, my - 88, "self-distillation", "middle", 19))

    # Report branch: text encoder (standard part) and alignment with the scan embedding.
    ry = 246
    cw = 124
    b.append(rect(x, ry - 23, cw, 46, "#FFFFFF", AXIS, 1.6, 3))
    b.append(text(x + cw / 2.0, ry - 3, "acute ruptured", "middle", 15))
    b.append(text(x + cw / 2.0, ry + 15, "appendicitis", "middle", 15))
    b.append(text(x + cw + 12, ry - 10, "report", "start", 19))
    b.append(arrow(x + cw + 4, ry, gx - 5, ry))
    b.append(poly([(gx, ry - 30), (gx + 88, ry - 22), (gx + 88, ry + 22), (gx, ry + 30)], STD, STD_L, 2))
    b.append(text(gx + 44, ry - 3, "text", "middle", 19))
    b.append(text(gx + 44, ry + 17, "encoder", "middle", 19))
    b.append(arrow(gx + 88 + 3, ry, ex - 15, ry))
    b.append(circle(ex, ry, 11, STD, STD_L))
    b.append('<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="1.8" stroke-dasharray="6 4" '
             'marker-start="url(#a)" marker-end="url(#a)"/>' % (f(ex), f(my + 15), f(ex), f(ry - 15), INK))
    b.append(text(ex + 16, (my + ry) / 2.0 + 7, "align", "start", 19))
    return svg("Local and global transformers for a CT scan, aligned with its report", "\n".join(b))


# --------------------------------------------------------------------------
# 4. RADIOlogy: one pass through a frozen encoder, margin between two prompts
#    Example: the metal nut of the method figure of the paper.
# --------------------------------------------------------------------------
def fig_radiology():
    b = []
    ts, n = 104, 10
    c = ts / float(n)
    ty = 54

    # Input image with its patch grid.
    ix = 14
    b += image("radiology_input.jpg", ix, ty, ts, ts)
    for i in range(1, n):
        b.append(line(ix + i * c, ty, ix + i * c, ty + ts, "#FFFFFF", 0.8, ' stroke-opacity="0.3"'))
        b.append(line(ix, ty + i * c, ix + ts, ty + i * c, "#FFFFFF", 0.8, ' stroke-opacity="0.3"'))
    my = ty + ts / 2.0

    # Frozen encoder, used once.
    ex = 148
    b.append(arrow(ix + ts + 4, my, ex - 5, my))
    b.append(poly([(ex, my - 40), (ex + 92, my - 26), (ex + 92, my + 26), (ex, my + 40)], FROZEN, FROZEN_L, 2))
    b.append(text(ex + 46, my + 7, "encoder", "middle", 20))
    b.append(text(ex + 46, my - 50, "single pass", "middle", 19))
    b.append(text(ex + 46, my + 64, "frozen", "middle", 19))

    # Margin between the two prompts.
    ox = 292
    b.append(arrow(ex + 92 + 3, my, ox - 19, my))
    b.append(circle(ox, my, 16, OURS, OURS_L))
    b.append(line(ox - 7, my, ox + 7, my, INK, 2.4))

    # Anomaly map of the same image.
    mx = 362
    b.append(arrow(ox + 19, my, mx - 5, my))
    b += image("radiology_map.jpg", mx, ty, ts, ts)
    b.append(text(mx + ts / 2.0, ty + ts + 25, "anomaly map", "middle", 19))

    # The two prompts.
    py = 236
    w1, w2 = 212, 186
    x1 = 34
    x2 = x1 + w1 + 14
    b.append(rect(x1, py, w1, 36, "#FFFFFF", INK, 1.6, 6))
    b.append(text(x1 + w1 / 2.0, py + 24.5, "metal nut with defect", "middle", 19))
    b.append(rect(x2, py, w2, 36, "#FFFFFF", INK, 1.6, 6))
    b.append(text(x2 + w2 / 2.0, py + 24.5, "flawless metal nut", "middle", 19))
    for sx in (x1 + w1 - 28, x2 + 46):
        dx, dy = ox - sx, (my + 16) - py
        d = (dx * dx + dy * dy) ** 0.5
        b.append(arrow(sx, py - 3, sx + dx * (d - 5) / d, py + dy * (d - 5) / d))
    return svg("One pass of a metal nut through a frozen encoder, and the margin between two prompts", "\n".join(b))


# --------------------------------------------------------------------------
# 5. Camera calibration: camera view, graph of synthetic views, bird's-eye view
#    Example: the real camera of Figure 7 and the bird's-eye view of its intersection.
# --------------------------------------------------------------------------
def fig_calib():
    b = []
    iw, ih, iy = 170, 96, 30
    lx, rx = 8, W - 8 - iw

    # Synthetic views (below), connected in a graph. The upper three match the camera view.
    tw, th = 78, 44
    cols, rows_ = [100, 196, 292], [164, 226]
    spots = [(cx, cy) for cy in rows_ for cx in cols]
    files = ["calib_view4.png", "calib_view5.png", "calib_view6.png",
             "calib_view1.png", "calib_view2.png", "calib_view3.png"]
    centre = [(sx + tw / 2.0, sy + th / 2.0) for sx, sy in spots]
    for i, j in ((0, 1), (1, 2), (0, 3), (1, 4), (2, 5), (3, 4), (4, 5), (0, 4), (2, 4)):
        b.append(line(centre[i][0], centre[i][1], centre[j][0], centre[j][1], AXIS, 1.4))
    best = (0, 1, 2)
    for k, i in enumerate(best):
        b.append(line(lx + 62 + k * 46, iy + ih + 2, centre[i][0], spots[i][1] - 2, ORANGE, 2.6))
    for i, ((sx, sy), fn) in enumerate(zip(spots, files)):
        b += image(fn, sx, sy, tw, th, ORANGE if i in best else AXIS, 2.6 if i in best else 1.4)
    b.append(text(cols[1] + tw / 2.0, 292, "synthetic views", "middle", 19))

    # The bird's-eye view is the source of the synthetic views.
    gx = cols[2] + tw + 5
    gy = (rows_[0] + rows_[1] + th) / 2.0
    b.append('<path d="M%s %s V%s Q%s %s %s %s H%s" fill="none" stroke="%s" stroke-width="1.8" marker-end="url(#a)"/>' % (
        f(rx + iw / 2.0 + 30), f(iy + ih + 3), f(gy - 10), f(rx + iw / 2.0 + 30), f(gy), f(rx + iw / 2.0 + 20), f(gy), f(gx), INK))

    # Camera view (left) and bird's-eye view (right), related by the homography H.
    b += image("calib_camera.jpg", lx, iy, iw, ih)
    b.append(text(lx, iy - 9, "camera view", "start", 19))
    b += image("calib_bev.png", rx, iy, iw, ih)
    b.append(text(rx + iw, iy - 9, "bird’s-eye view", "end", 19))
    ay = iy + ih / 2.0
    b.append(arrow(lx + iw + 5, ay, rx - 6, ay, ORANGE, 2.6))
    b.append(text((lx + iw + rx) / 2.0, ay - 11, "H", "middle"))
    return svg("A camera view matched to a graph of synthetic views gives its homography to the bird's-eye view",
               "\n".join(b))


FIGS = {
    "pub-gsmoe.svg": fig_gsmoe,
    "pub-pivad.svg": fig_pivad,
    "pub-spectre.svg": fig_spectre,
    "pub-radiology.svg": fig_radiology,
    "pub-calib.svg": fig_calib,
}

if __name__ == "__main__":
    for name, fn in FIGS.items():
        path = os.path.join(OUT, name)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(fn())
        print(name, os.path.getsize(path), "bytes")
