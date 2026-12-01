# scripts/make_readme_boards.py
"""Draw the README board from the frozen base-case verdicts.

The picture matrices stay in docs/img/. This sheet is a second view of the
same base case: the whole-building saving, with the published medians.
Nothing here changes a result.

Run: python scripts/make_readme_boards.py
"""

from __future__ import annotations

import csv
import statistics
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
from matplotlib.colors import LinearSegmentedColormap, TwoSlopeNorm

ROOT = Path(__file__).resolve().parents[1]
BUILDINGS = ROOT / "results" / "verdicts_buildings.csv"
SUMMARY = ROOT / "results" / "verdicts_summary.csv"
HERO = ROOT / "docs" / "img" / "hero.json"
OUT = ROOT / "assets" / "readme_board.svg"

STOREYS = [8, 7, 6, 5, 4, 3]
PGAS = [0.05, 0.10, 0.15, 0.20, 0.30, 0.40]
CLIP = 0.30
INK = "#0b0b0b"
MUTED = "#52514e"
FAINT = "#898781"
GRID = "#e1e0d9"
PAPER = "#f7f6f2"
WHITE = "#ffffff"
MID = "#f0efec"
BLUE = "#2a78d6"
RED = "#e34948"
EMPTY = "#f7f6f2"

W, H = 1200, 600
CELL, GAP = 58, 8
PITCH = CELL + GAP
OX, OY = 548, 112


def _matrix(rows: list[dict], col: str) -> list[list[float | None]]:
    """Base-case ``col`` with storeys 8 at the top and PGA across. None where no building."""
    m: list[list[float | None]] = [[None] * len(PGAS) for _ in STOREYS]
    seen: set[tuple[int, int]] = set()
    for r in rows:
        i = STOREYS.index(int(r["storeys"]))
        j = PGAS.index(round(float(r["pga_g"]), 2))
        if (i, j) in seen:
            raise SystemExit(f"duplicate building at storeys {STOREYS[i]}, PGA {PGAS[j]}")
        seen.add((i, j))
        m[i][j] = float(r[col])
    return m


def _hex(rgba) -> str:
    return "#{:02x}{:02x}{:02x}".format(*(int(round(c * 255)) for c in rgba[:3]))


def _load():
    with BUILDINGS.open(encoding="utf-8", newline="") as f:
        base = [r for r in csv.DictReader(f) if r["case"] == "base"]
    with SUMMARY.open(encoding="utf-8", newline="") as f:
        h1 = next(r for r in csv.DictReader(f) if r["case"] == "base" and r["hypothesis"] == "H1")
    hero = __import__("json").loads(HERO.read_text(encoding="utf-8"))
    if len(base) != 33:
        raise SystemExit(f"expected 33 base buildings, found {len(base)}")
    sb = _matrix(base, "s_b")
    sf = _matrix(base, "s_f")
    if hero["rows_storeys_top_to_bottom"] != STOREYS or [round(float(p), 2) for p in hero["cols_pga_g"]] != PGAS:
        raise SystemExit("hero.json axes do not match the board")
    for name, grid, published in (("s_b", sb, hero["s_b"]), ("s_f", sf, hero["s_f"])):
        for i, row in enumerate(grid):
            for j, v in enumerate(row):
                got = None if v is None else round(v, 6)
                if got != published[i][j]:
                    raise SystemExit(f"hero.json {name}[{i}][{j}] is {published[i][j]}, csv rounds to {got}")
    values = [v for row in sb for v in row if v is not None]
    gaps = [(STOREYS[i], PGAS[j]) for i, row in enumerate(sb) for j, v in enumerate(row) if v is None]
    if gaps != [(8, 0.4), (7, 0.4), (5, 0.4)]:
        raise SystemExit(f"unexpected empty cells: {gaps}")
    if sum(v > 0 for v in values) != 32 or int(h1["n_s_b_positive"]) != 32 or int(h1["n_buildings"]) != 33:
        raise SystemExit("32 of 33 does not match the verdict file")
    med = statistics.median(values)
    if abs(med - float(h1["s_b_median"])) > 5e-7:
        raise SystemExit("S_b median disagrees with verdicts_summary.csv")
    if f"{100 * med:.1f}" != "5.7" or f"{100 * med:.2f}" != "5.66":
        raise SystemExit("published S_b rounding drifted")
    if f"{100 * min(values):.2f}" != "-0.33" or f"{100 * max(values):.2f}" != "30.68":
        raise SystemExit("published S_b range drifted")
    sf_values = [v for row in sf for v in row if v is not None]
    sf_med = statistics.median(sf_values)
    if abs(sf_med - float(h1["s_f_median"])) > 5e-7 or f"{100 * sf_med:.1f}" != "14.3":
        raise SystemExit("published S_f median drifted")
    neg = [(i, j) for i, row in enumerate(sb) for j, v in enumerate(row) if v is not None and v < 0]
    if len(neg) != 1:
        raise SystemExit(f"expected one increase, found {len(neg)}")
    return sb, med, sf_med, neg[0]


def _colour(v: float, cmap, norm) -> tuple[str, str]:
    paint = _hex(cmap(norm(float(np.clip(v, -CLIP, CLIP)))))
    ink = "#ffffff" if abs(v) > 0.6 * CLIP else INK
    return paint, ink


def build() -> str:
    sb, med, sf_med, (ni, nj) = _load()
    cmap = LinearSegmentedColormap.from_list("saving", [RED, MID, BLUE])
    norm = TwoSlopeNorm(vmin=-CLIP, vcenter=0.0, vmax=CLIP)
    track = 196.0
    floor_w = track * (sf_med / CLIP)
    bldg_w = track * (med / CLIP)
    sheen_floor = max(0.0, floor_w - 18)
    sheen_bldg = max(0.0, bldg_w - 16)
    block = 6 * CELL + 5 * GAP

    cells = []
    labels = []
    for i, row in enumerate(sb):
        cy = OY + i * PITCH
        for j, v in enumerate(row):
            cx = OX + j * PITCH
            if v is None:
                cells.append(
                    f'<rect x="{cx}" y="{cy}" width="{CELL}" height="{CELL}" rx="2" fill="url(#na)"/>'
                )
                labels.append(
                    f'<text class="cell na" x="{cx + CELL / 2}" y="{cy + CELL / 2 + 4}" text-anchor="middle">n/a</text>'
                )
            else:
                paint, ink = _colour(v, cmap, norm)
                cells.append(
                    f'<rect x="{cx}" y="{cy}" width="{CELL}" height="{CELL}" rx="2" fill="{paint}"/>'
                )
                labels.append(
                    f'<text class="cell" x="{cx + CELL / 2}" y="{cy + CELL / 2 + 4}" '
                    f'text-anchor="middle" fill="{ink}">{100 * v:.1f}</text>'
                )
    washes = [
        f'<rect class="wash" x="{OX + j * PITCH}" y="{OY}" width="{CELL}" height="{block}" opacity="0">'
        f'<animate attributeName="opacity" values="0;0;0.16;0.16;0;0" keyTimes="0;0.08;0.12;0.22;0.30;1" '
        f'dur="6.9s" begin="{j * 1.15}s" repeatCount="indefinite"/></rect>'
        for j in range(6)
    ]
    row_y = ";".join(str(OY + i * PITCH) for i in list(range(6)) + [0])

    ylabels = []
    for i, s in enumerate(STOREYS):
        ylabels.append(
            f'<text class="axis" x="{OX - 12}" y="{OY + i * PITCH + CELL / 2 + 4}" text-anchor="end">{s}</text>'
        )
    xlabels = []
    for j, p in enumerate(PGAS):
        xlabels.append(
            f'<text class="axis" x="{OX + j * PITCH + CELL / 2}" y="{OY + block + 22}" text-anchor="middle">{p:.2f}</text>'
        )

    ring_x = OX + nj * PITCH + CELL / 2
    ring_y = OY + ni * PITCH + CELL / 2
    pip_x = 52
    pip_y = 536
    pip_step = 11
    pips = []
    k = 0
    for i, row in enumerate(sb):
        for v in row:
            if v is None:
                continue
            fill = RED if v < 0 else INK
            pips.append(f'<rect x="{pip_x + k * pip_step}" y="{pip_y}" width="8" height="8" rx="1" fill="{fill}"/>')
            k += 1
    if k != 33:
        raise SystemExit(f"expected 33 pips, drew {k}")

    css = f"""
    .kicker {{ font: 600 12px Arial, "Liberation Sans", sans-serif; letter-spacing: 1.4px; fill: {MUTED}; }}
    .big {{ font: 700 78px Arial, "Liberation Sans", sans-serif; fill: {INK}; }}
    .sub {{ font: 16px Arial, "Liberation Sans", sans-serif; fill: {MUTED}; }}
    .ink {{ font: 16px Arial, "Liberation Sans", sans-serif; fill: {INK}; }}
    .small {{ font: 13px Arial, "Liberation Sans", sans-serif; fill: {MUTED}; }}
    .faint {{ font: 12px Arial, "Liberation Sans", sans-serif; fill: {FAINT}; }}
    .title {{ font: 700 22px Arial, "Liberation Sans", sans-serif; fill: {INK}; }}
    .axis {{ font: 12px Arial, "Liberation Sans", sans-serif; fill: {MUTED}; }}
    .cell {{ font: 600 13px Arial, "Liberation Sans", sans-serif; }}
    .cell.na {{ fill: {FAINT}; font-weight: 500; }}
    .trace {{ fill: none; stroke: {MUTED}; stroke-width: 1.6; stroke-linecap: round; stroke-dasharray: 14 86;
      animation: march 6.5s linear infinite; }}
    .trace.soft {{ stroke: {GRID}; stroke-width: 1.6; stroke-dasharray: 8 92; animation-duration: 8s; animation-direction: reverse; }}
    .wash {{ fill: {INK}; }}
    .sheen {{ fill: {WHITE}; }}
    .bracket, .play, .hold, .live {{ fill: {INK}; }}
    .hold {{ display: none; }}
    .ring {{ fill: none; stroke: {RED}; stroke-width: 1.5; stroke-dasharray: 9 140; animation: spin 2.6s linear infinite; }}
    @keyframes march {{ to {{ stroke-dashoffset: -100; }} }}
    @keyframes spin {{ to {{ stroke-dashoffset: -149; }} }}
    @media (prefers-reduced-motion: reduce) {{
      .trace, .ring {{ animation: none; }}
      .wash, .sheen, .ring, .bracket, .play, .live {{ display: none; }}
      .hold {{ display: inline; }}
    }}
    """

    left = f"""
    <rect x="28" y="24" width="460" height="552" rx="2" fill="{WHITE}" stroke="{GRID}"/>
    <path class="trace soft" pathLength="100" d="M28 24 H488 V576 H28 Z"/>
    <circle class="hold" cx="52" cy="58" r="4"/>
    <circle class="live" cx="52" cy="58" r="4">
      <animate attributeName="opacity" values="1;0.2;1" dur="2.4s" repeatCount="indefinite"/>
    </circle>
    <text class="kicker" x="66" y="62">WHOLE BUILDING</text>
    <text class="big" x="48" y="158">5.7%</text>
    <text class="sub" x="52" y="196">median saving</text>
    <text class="small" x="52" y="218">5.66 % to two decimal places</text>
    <text class="ink" x="52" y="252">32 of 33 buildings are lower in carbon</text>
    <path d="M52 276 H440" stroke="{GRID}" stroke-width="1"/>
    <text class="small" x="52" y="306">Median, against a conventional slab</text>
    <text class="small" x="52" y="338">Floor alone</text>
    <rect x="156" y="326" width="{track}" height="14" rx="2" fill="{MID}"/>
    <rect x="156" y="326" width="{floor_w:.2f}" height="14" rx="2" fill="{MUTED}"/>
    <rect class="sheen" x="156" y="326" width="16" height="14" rx="2" opacity="0">
      <animate attributeName="opacity" values="0;0.7;0" keyTimes="0;0.35;1" dur="2.8s" repeatCount="indefinite"/>
      <animate attributeName="x" values="156;{156 + sheen_floor:.1f}" dur="2.8s" repeatCount="indefinite"/>
    </rect>
    <text class="ink" x="448" y="338" text-anchor="end">14.3%</text>
    <text class="small" x="52" y="374">Whole building</text>
    <rect x="156" y="362" width="{track}" height="14" rx="2" fill="{MID}"/>
    <rect x="156" y="362" width="{bldg_w:.2f}" height="14" rx="2" fill="{INK}"/>
    <rect class="sheen" x="156" y="362" width="14" height="14" rx="2" opacity="0">
      <animate attributeName="opacity" values="0;0.75;0" keyTimes="0;0.35;1" dur="2.8s" begin="0.45s" repeatCount="indefinite"/>
      <animate attributeName="x" values="156;{156 + sheen_bldg:.1f}" dur="2.8s" begin="0.45s" repeatCount="indefinite"/>
    </rect>
    <text class="ink" x="448" y="374" text-anchor="end">5.7%</text>
    <text class="faint" x="156" y="394">0</text>
    <text class="faint" x="254" y="394" text-anchor="middle">15</text>
    <text class="faint" x="352" y="394" text-anchor="end">30 %</text>
    <text class="small" x="52" y="436">The saving shrinks because the floor is only</text>
    <text class="small" x="52" y="456">part of the building. The frame, footings</text>
    <text class="small" x="52" y="476">and the rest stay.</text>
    <text class="faint" x="52" y="518">33 buildings. Red is the one increase.</text>
    {''.join(pips)}
    <rect class="hold" x="{pip_x}" y="{pip_y - 5}" width="8" height="3" rx="1"/>
    <rect class="play" x="{pip_x}" y="{pip_y - 5}" width="8" height="3" rx="1">
      <animate attributeName="x" values="{pip_x};{pip_x + 32 * pip_step}" dur="11s" repeatCount="indefinite"/>
    </rect>
    """

    panel = f"""
    <text class="title" x="520" y="58">Whole-building saving, S_b</text>
    <text class="small" x="520" y="82">Storeys down the rows, 8 at the top. One building per cell.</text>
    <rect x="{OX - 28}" y="{OY - 16}" width="{block + 56}" height="{block + 44}" rx="2" fill="{WHITE}" stroke="{GRID}"/>
    <path class="trace" pathLength="100" d="M{OX - 28} {OY - 16} H{OX + block + 28} V{OY + block + 28} H{OX - 28} Z"/>
    {''.join(ylabels)}
    {''.join(cells)}
    {''.join(washes)}
    {''.join(labels)}
    <circle cx="{ring_x}" cy="{ring_y}" r="23" fill="none" stroke="{RED}" stroke-width="1.25"/>
    <circle class="ring" cx="{ring_x}" cy="{ring_y}" r="23"/>
    <rect class="hold" x="{OX - 14}" y="{OY}" width="3" height="{CELL}" rx="1"/>
    <rect class="bracket" x="{OX - 14}" y="{OY}" width="3" height="{CELL}" rx="1">
      <animate attributeName="y" values="{row_y}" keyTimes="0;0.16;0.32;0.48;0.64;0.80;1" dur="9.6s" repeatCount="indefinite" calcMode="discrete"/>
    </rect>
    {''.join(xlabels)}
    <text class="faint" x="{OX + block / 2}" y="{OY + block + 40}" text-anchor="middle">peak ground acceleration [g]</text>
    """

    rail = f"""
    <rect x="984" y="112" width="188" height="400" rx="2" fill="{WHITE}" stroke="{GRID}"/>
    <text class="kicker" x="1004" y="144">COLOUR</text>
    <text class="faint" x="1004" y="168">clipped at the ends</text>
    <rect x="1008" y="192" width="16" height="220" rx="2" fill="url(#scale)" stroke="{GRID}"/>
    <text class="small" x="1036" y="204">+30</text>
    <text class="faint" x="1036" y="222">less carbon</text>
    <text class="small" x="1036" y="306">0</text>
    <text class="small" x="1036" y="404">−30</text>
    <text class="faint" x="1036" y="422">more carbon</text>
    <text class="small" x="1004" y="452">n/a</text>
    <text class="faint" x="1004" y="472">no compliant slab</text>
    """

    foot = (
        f'<text class="faint" x="36" y="590">'
        f'The minimum is −0.33 % and the maximum is 30.68 %. '
        f'Cell numbers are one decimal place. '
        f'results/verdicts_buildings.csv, base case.</text>'
    )

    # The scale gradient has to live in one defs block at the top.
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img">
  <title>Whole-building carbon saving. Median 5.7 percent. 32 of 33 buildings are lower.</title>
  <desc>Storeys 8 to 3 against peak ground acceleration 0.05 to 0.40 g. Blue is less carbon than the slab, red is more. Colour is clipped at 30 percent. Three cells at 0.40 g have no compliant conventional design.</desc>
  <defs>
    <pattern id="na" width="6" height="6" patternUnits="userSpaceOnUse">
      <rect width="6" height="6" fill="{EMPTY}"/>
      <path d="M0 6 L6 0" stroke="#c3c2b7" stroke-width="1"/>
    </pattern>
    <linearGradient id="scale" x1="0" y1="1" x2="0" y2="0">
      <stop offset="0" stop-color="{RED}"/>
      <stop offset="0.5" stop-color="{MID}"/>
      <stop offset="1" stop-color="{BLUE}"/>
    </linearGradient>
    <style>{css}</style>
  </defs>
  <rect width="{W}" height="{H}" fill="{PAPER}"/>
  {left}
  {panel}
  {rail}
  {foot}
</svg>
"""
    _check(svg)
    return svg


def _check(svg: str) -> None:
    if "\u2014" in svg:
        raise SystemExit("em dash in the board")
    if svg.count('opacity="0"') < 8:
        raise SystemExit("an overlay can paint before its animation starts")
    ET.fromstring(svg)


def main() -> None:
    svg = build()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(svg, encoding="utf-8", newline="\n")
    print(OUT)


if __name__ == "__main__":
    main()
