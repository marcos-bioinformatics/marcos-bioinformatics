"""Generate banner-dark.svg and banner-light.svg for the GitHub profile README.

Motif: a small network with four modules (omics, structural, clinical, ML),
the same four colours used for the skill rows in the README.
"""
import math
import random
import sys
from pathlib import Path

OUT = Path(sys.argv[1])
OUT.mkdir(parents=True, exist_ok=True)

W, H = 1200, 300
random.seed(7)

# module centres on the right half of the banner
MODULES = [
    ("omics", (800, 105), 9),
    ("structural", (985, 80), 8),
    ("clinical", (1090, 200), 7),
    ("ml", (890, 220), 7),
]

nodes = []  # (x, y, module_index, is_hub)
for mi, (_, (cx, cy), n) in enumerate(MODULES):
    nodes.append((cx, cy, mi, True))
    for k in range(n - 1):
        ang = 2 * math.pi * k / (n - 1) + random.uniform(-0.35, 0.35)
        rad = random.uniform(34, 62)
        nodes.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang) * 0.85, mi, False))


def dist(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])


edges = set()
for i, a in enumerate(nodes):
    same = [j for j, b in enumerate(nodes) if j != i and b[2] == a[2]]
    same.sort(key=lambda j: dist(a, nodes[j]))
    for j in same[:2]:
        edges.add(tuple(sorted((i, j))))
    hub = next(j for j, b in enumerate(nodes) if b[2] == a[2] and b[3])
    if hub != i and random.random() < 0.6:
        edges.add(tuple(sorted((i, hub))))

# a few links between modules (hub to hub, plus two node-to-node bridges)
hubs = [i for i, b in enumerate(nodes) if b[3]]
inter = [(hubs[0], hubs[1]), (hubs[1], hubs[2]), (hubs[2], hubs[3]), (hubs[3], hubs[0])]
inter_set = {tuple(sorted(e)) for e in inter}

THEMES = {
    "dark": dict(
        bg1="#0d1117", bg2="#161b22", border="#30363d", ink="#e6edf3", ink2="#9da7b3",
        edge="#8b949e", mods=["#2dd4bf", "#818cf8", "#fb7185", "#fbbf24"],
    ),
    "light": dict(
        bg1="#ffffff", bg2="#f6f8fa", border="#d0d7de", ink="#1f2328", ink2="#59636e",
        edge="#8c959f", mods=["#0f766e", "#4338ca", "#be123c", "#b45309"],
    ),
}
LABELS = ["Omics", "Structural bioinformatics", "Clinical data", "Machine learning"]
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"


def svg(theme):
    t = THEMES[theme]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
        f'role="img" aria-label="Marcos Elizalde-Horcada, bioinformatician">',
        "<defs>",
        f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">'
        f'<stop offset="0" stop-color="{t["bg1"]}"/><stop offset="1" stop-color="{t["bg2"]}"/></linearGradient>',
        "</defs>",
        "<style>",
        "@keyframes pulse { 0%,100% { r: 9px; opacity: .22 } 50% { r: 20px; opacity: 0 } }",
        ".halo { animation: pulse 3.2s ease-in-out infinite; transform-box: fill-box; }",
        ".h1 { animation-delay: .8s } .h2 { animation-delay: 1.6s } .h3 { animation-delay: 2.4s }",
        "@media (prefers-reduced-motion: reduce) { .halo { animation: none } }",
        "</style>",
        f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="16" fill="url(#bg)" stroke="{t["border"]}"/>',
    ]
    # edges
    for i, j in sorted(edges):
        a, b = nodes[i], nodes[j]
        out.append(
            f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" '
            f'stroke="{t["mods"][a[2]]}" stroke-opacity=".45" stroke-width="1.4"/>'
        )
    for i, j in sorted(inter_set):
        a, b = nodes[i], nodes[j]
        out.append(
            f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" '
            f'stroke="{t["edge"]}" stroke-opacity=".5" stroke-width="1.2" stroke-dasharray="4 5"/>'
        )
    # halos on hubs
    for k, i in enumerate(hubs):
        x, y, mi, _ = nodes[i]
        out.append(f'<circle class="halo h{k}" cx="{x:.1f}" cy="{y:.1f}" r="9" fill="{t["mods"][mi]}"/>')
    # nodes
    for x, y, mi, hub in nodes:
        r = 8 if hub else random.choice([3.6, 4.2, 4.8])
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{t["mods"][mi]}"/>')
    # text block
    out += [
        f'<text x="64" y="112" font-family="{FONT}" font-size="46" font-weight="700" fill="{t["ink"]}">Marcos Elizalde-Horcada</text>',
        f'<text x="66" y="152" font-family="{FONT}" font-size="22" fill="{t["ink2"]}">Bioinformatician · from raw data to results</text>',
    ]
    # legend: four modules
    # 2 x 2 grid: (column, row) for omics, structural, clinical, ml
    grid = [(0, 0), (1, 0), (0, 1), (1, 1)]
    for k, lab in enumerate(LABELS):
        c, r = grid[k]
        x, ly = 66 + 170 * c, 212 + 34 * r
        out.append(f'<circle cx="{x+6}" cy="{ly-6}" r="6" fill="{t["mods"][k]}"/>')
        out.append(
            f'<text x="{x+20}" y="{ly}" font-family="{FONT}" font-size="17" fill="{t["ink2"]}">{lab}</text>'
        )
    out.append("</svg>")
    return "\n".join(out)


for theme in THEMES:
    random.seed(11)  # same node sizes in both themes
    (OUT / f"banner-{theme}.svg").write_text(svg(theme), encoding="utf-8")
print("ok", len(nodes), "nodes", len(edges), "edges")
