#!/usr/bin/env python3
"""Draws assets/header-dark.svg and header-light.svg from the lab's published Heilbronn configurations.

Dots: the points of a record configuration, unchanged up to an affine map of the frame.
Filled: some of the smallest triangles, no two sharing a point. In each picture they all have the same area
(up to a relative 1e-9); the search for a record tries to make that area as large as possible.
Usage: python3 make_header.py <folder heilbronn/points of records-and-proofs>
"""
import json
import sys
from itertools import combinations
from math import sqrt
from pathlib import Path

PICK = ["circle-n033", "convex-n043", "square-n044", "triangle-n025"]
THEMES = {"dark": ("#F4F4F5", "#8B5CF6", 0.85), "light": ("#18181B", "#8B5CF6", 0.70)}
W, H, SIZE, R = 1280, 320, 256, 3.4


def load(path):
    d = json.loads(path.read_text())
    return d["variant"], [(float(x), float(y)) for x, y in d["points"]]


def smallest(p):
    area = {t: abs((p[t[1]][0] - p[t[0]][0]) * (p[t[2]][1] - p[t[0]][1])
                   - (p[t[1]][1] - p[t[0]][1]) * (p[t[2]][0] - p[t[0]][0])) for t in combinations(range(len(p)), 3)}
    m = min(area.values())
    return [t for t, a in area.items() if a <= m * (1 + 1e-9)]


def shards(p, triangles):
    """Plump triangles first, and none that shares a point with one already taken."""
    def longest(t):
        return max((p[a][0] - p[b][0]) ** 2 + (p[a][1] - p[b][1]) ** 2 for a, b in combinations(t, 2))
    used, out = set(), []
    for t in sorted(triangles, key=longest):
        if not used & set(t):
            used |= set(t)
            out.append(t)
    return out


def place(shape, p, left, top):
    if shape == "triangle":                       # the right triangle of the table, shown as an equilateral one
        p = [(x + y / 2, y * sqrt(3) / 2) for x, y in p]
    lo = [min(q[i] for q in p) for i in (0, 1)]
    hi = [max(q[i] for q in p) for i in (0, 1)]
    s = [SIZE / (hi[i] - lo[i]) for i in (0, 1)]
    if shape != "convex":                         # the convex case is only defined up to an affine map
        s = [min(s)] * 2
    pad = [(SIZE - (hi[i] - lo[i]) * s[i]) / 2 for i in (0, 1)]
    return [(left + pad[0] + (x - lo[0]) * s[0], top + SIZE - pad[1] - (y - lo[1]) * s[1]) for x, y in p]


def main(folder):
    gap = (W - 4 * SIZE) / 5
    parts = []
    for k, name in enumerate(PICK):
        shape, raw = load(Path(folder) / (name + ".json"))
        tri = smallest(raw)
        p = place(shape, raw, gap + k * (SIZE + gap), (H - SIZE) / 2)
        parts.append((p, shards(p, tri)))
        print(name, "points", len(p), "smallest triangles", len(tri), "drawn", len(parts[-1][1]))
    for theme, (dot, fill, alpha) in THEMES.items():
        out = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
               'aria-label="Four record arrangements of points, with some of their smallest triangles filled">']
        for p, chosen in parts:
            d = "".join("M" + "L".join(f"{p[i][0]:.1f} {p[i][1]:.1f}" for i in t) + "Z" for t in chosen)
            out.append(f'<path d="{d}" fill="{fill}" fill-opacity="{alpha}" stroke="{fill}" stroke-opacity="{alpha}" stroke-width="1.2" stroke-linejoin="round"/>')
            out.append(f'<g fill="{dot}">' + "".join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{R}"/>' for x, y in p) + "</g>")
        out.append("</svg>")
        (Path(__file__).resolve().parent / "assets" / f"header-{theme}.svg").write_text("\n".join(out))


if __name__ == "__main__":
    main(sys.argv[1])
