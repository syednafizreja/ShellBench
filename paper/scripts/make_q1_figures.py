"""Publication figures for the Journal of Building Engineering submission.

File: paper/scripts/make_q1_figures.py

Draws the missing workflow schematic, the solver-verification figure, the A5
formwork decision figure, and the Elsevier graphical abstract. Numbers are
read from the named CSV files. Nothing under results/ is written.

Units in the plotted quantities are kilograms of CO2e per square metre of
strip floor, metres, seconds, and kilonewton-metres, as stored in the sources.
"""

from __future__ import annotations

import math
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, FancyArrowPatch, FancyBboxPatch, Rectangle
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
PAPER_DIR = ROOT / "figures" / "paper"
PREVIEW_DIR = ROOT / "paper" / "figures" / "preview"
SUBMISSION_DIR = ROOT / "paper" / "submission"

FRAME_CSV = ROOT / "validation" / "independent_frame_benchmark.csv"
SHELL_CARD_CSV = ROOT / "validation" / "benchmarks.csv"
SHELL_RUN_CSV = ROOT / "results" / "benchmarks_convergence.csv"
A5_CSV = ROOT / "paper" / "tables" / "a5_sensitivity.csv"

# House colours, muted to sit with figures/paper/.
NAVY = "#1c3d5a"
TERRACOTTA = "#b85c38"
TEAL = "#1f6f6a"
SLATE = "#5c656e"
INK = "#1a1a1a"
GRID = "#e6e4df"
PALE = "#f4f2ee"
WHITE = "#ffffff"

PREVIEW_DPI = 150
GA_DPI = 300
SPINE_PT = 0.8

# Closure sentences in paper/audit/RISK_CLOSURES.md. The script checks the
# CSV against these before it draws them.
EXPECT_MEDIAN_DELTA = 6.35
EXPECT_TIGHTEST = 3.92
EXPECT_ERASED = -0.50
EXPECT_S07 = 46.72
EXPECT_S08 = 82.78
EXPECT_TIMBER_AT_7 = 9
EXPECT_PLYWOOD_AT_7 = 5
EXPECT_PLASTIC_FULL = 50
EXPECT_STEEL_FULL = 68
N_SAVING_FRAMES = 32
N_COMPARED = 33
REUSE_MIN = 1
REUSE_MAX = 70


def r2(value: float) -> float:
    """Round half away from zero to two decimal places, as the closure table does."""
    quantized = Decimal(str(value)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return float(quantized)


def apply_style() -> None:
    """Set serif type, thin spines, and PDF fonts that stay as text."""
    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
            "font.size": 9,
            "axes.labelsize": 9.5,
            "axes.titlesize": 10,
            "xtick.labelsize": 8.5,
            "ytick.labelsize": 8.5,
            "legend.fontsize": 8.5,
            "axes.linewidth": SPINE_PT,
            "axes.edgecolor": INK,
            "axes.labelcolor": INK,
            "xtick.color": INK,
            "ytick.color": INK,
            "text.color": INK,
            "axes.unicode_minus": False,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
            "figure.facecolor": WHITE,
            "savefig.facecolor": WHITE,
            "mathtext.fontset": "stix",
        }
    )


def polish(ax: plt.Axes) -> None:
    """Drop the top and right spines and add a light grid."""
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    for name in ("left", "bottom"):
        ax.spines[name].set_linewidth(SPINE_PT)
        ax.spines[name].set_color(INK)
    ax.tick_params(width=SPINE_PT, length=3.0, colors=INK)
    ax.grid(True, color=GRID, linewidth=0.45, zorder=0)
    ax.set_axisbelow(True)


def strip_pdf(path: Path) -> None:
    """Remove the document-information dictionary so no date is stored."""
    import pymupdf

    doc = pymupdf.open(path)
    empty = {key: "" for key in doc.metadata}
    doc.set_metadata(empty)
    tmp = path.with_suffix(".tmp.pdf")
    doc.save(tmp, garbage=4, deflate=True, clean=True)
    doc.close()
    raw = tmp.read_bytes()
    # Same-length tokens so the cross-reference offsets stay valid.
    raw = raw.replace(b"CreationDate", b"UnusedFieldA")
    raw = raw.replace(b"ModDate", b"UnusedB")
    tmp.write_bytes(raw)
    tmp.replace(path)


def save_pair(fig: plt.Figure, pdf_path: Path, png_path: Path, dpi: int) -> None:
    """Write a tight vector PDF and a raster preview, then close the figure."""
    pdf_path.parent.mkdir(parents=True, exist_ok=True)
    png_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(pdf_path, format="pdf", bbox_inches="tight")
    fig.savefig(png_path, format="png", dpi=dpi, bbox_inches="tight")
    plt.close(fig)
    strip_pdf(pdf_path)


def _box(ax: plt.Axes, x: float, y: float, w: float, h: float, text: str, face: str) -> None:
    """Draw one labelled rounded box in data coordinates."""
    patch = FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle="round,pad=0.012,rounding_size=0.08",
        facecolor=face,
        edgecolor=NAVY,
        linewidth=0.8,
        mutation_aspect=0.6,
        zorder=2,
    )
    ax.add_patch(patch)
    ax.text(
        x + w / 2,
        y + h / 2,
        text,
        ha="center",
        va="center",
        fontsize=8.5,
        color=INK,
        zorder=3,
        linespacing=1.25,
    )


def fig_workflow() -> None:
    """Schematic of the frame geometry and the coupled analysis pipeline.

    Spans, storey heights, shell thickness band, and tie spacing are the
    values recorded in paper/audit/FACTS.md. The 120 mm slab is Change C4
    in paper/audit/RISK_CLOSURES.md. The pipeline does not claim a
    deflection or crack-width check: FACTS records those as not applied.
    """
    fig, axes = plt.subplots(1, 2, figsize=(7.48, 4.35))
    ax_g, ax_p = axes
    for ax in axes:
        ax.set_xlim(0, 10)
        ax.set_ylim(0, 10)
        ax.set_axis_off()

    ax_g.text(0.15, 9.82, "(a)  Frame geometry", fontsize=10, fontweight="bold", color=NAVY, ha="left", va="top")

    # Plan sits in its own band, clear of the elevation. Bays are 7.2 / 6.6 / 7.2 m.
    plan_x, plan_y, plan_w, plan_h = 0.55, 7.15, 7.6, 1.55
    ax_g.add_patch(Rectangle((plan_x, plan_y), plan_w, plan_h, facecolor=PALE, edgecolor=NAVY, linewidth=0.8, zorder=1))
    bay_m = (7.2, 6.6, 7.2)
    total_m = sum(bay_m)
    cursor = plan_x
    for span in bay_m:
        width = plan_w * span / total_m
        ax_g.plot([cursor, cursor], [plan_y, plan_y + plan_h], color=NAVY, linewidth=0.6, zorder=2)
        ax_g.text(cursor + width / 2, plan_y + plan_h + 0.08, f"{span:.1f} m", ha="center", va="bottom", fontsize=8)
        cursor += width
    ax_g.plot([cursor, cursor], [plan_y, plan_y + plan_h], color=NAVY, linewidth=0.6, zorder=2)
    ax_g.text(plan_x + plan_w + 0.18, plan_y + plan_h / 2, "7.2 m", ha="left", va="center", fontsize=8)
    ax_g.text(plan_x, 6.88, "Plan, one frame strip", ha="left", va="top", fontsize=8, color=SLATE)

    # Elevation band, below the plan. Ground storey 4.55 m, typical storey 3.6 m.
    scale = 0.38
    y0 = 0.55
    heights = (4.55, 3.6, 3.6)
    levels = [y0]
    for height in heights:
        levels.append(levels[-1] + height * scale)
    cols = (1.15, 4.05, 6.95)
    for x in cols:
        ax_g.plot([x, x], [levels[0], levels[-1]], color=NAVY, linewidth=1.6, solid_capstyle="butt", zorder=2)
    for y in levels:
        ax_g.plot([cols[0], cols[-1]], [y, y], color=NAVY, linewidth=1.1, zorder=2)
    ax_g.text((cols[0] + cols[-1]) / 2, levels[-1] + 0.18, "3 to 8 storeys", ha="center", va="bottom", fontsize=8.5, color=NAVY)

    for y_top in levels[1:]:
        span = cols[1] - cols[0]
        rise = 0.28
        ax_g.add_patch(
            Arc(
                (cols[0] + span / 2, y_top - rise),
                span * 0.86,
                rise * 2.1,
                theta1=0,
                theta2=180,
                edgecolor=TEAL,
                linewidth=1.3,
                zorder=3,
            )
        )
    ax_g.text((cols[0] + cols[1]) / 2, levels[1] + 0.16, "Shell + tie", ha="center", va="bottom", fontsize=7.5, color=TEAL)

    for y_top in levels[1:]:
        ax_g.plot([cols[1], cols[2]], [y_top - 0.06, y_top - 0.06], color=TERRACOTTA, linewidth=2.0, zorder=3)
        for tick in np.linspace(cols[1] + 0.4, cols[2] - 0.4, 3):
            ax_g.plot([tick, tick], [y_top - 0.22, y_top - 0.02], color=TERRACOTTA, linewidth=0.7, zorder=3)
    ax_g.text((cols[1] + cols[2]) / 2, levels[2] + 0.16, "120 mm slab", ha="center", va="bottom", fontsize=7.5, color=TERRACOTTA)

    ax_g.annotate(
        "",
        xy=(0.72, levels[1]),
        xytext=(0.72, levels[0]),
        arrowprops={"arrowstyle": "<->", "color": SLATE, "lw": 0.6},
    )
    ax_g.text(0.55, (levels[0] + levels[1]) / 2, "4.55 m", ha="right", va="center", fontsize=7.5, color=SLATE, rotation=90)
    ax_g.text(cols[2] + 0.15, (levels[1] + levels[2]) / 2, "3.6 m", ha="left", va="center", fontsize=7.5, color=SLATE)

    # Pipeline.
    ax_p.text(0.05, 9.65, "(b)  Coupled pipeline", fontsize=10, fontweight="bold", color=NAVY, ha="left", va="top")
    boxes = [
        (1.15, 7.55, "GB 50011 sizing\nbase shear, drift 1/550"),
        (1.15, 5.35, "OpenSeesPy seismic frame\nlinear elastic beam elements"),
        (1.15, 3.15, "CalculiX shell\nbuckling and section checks"),
        (1.15, 0.85, "A1–A3 whole-building LCA\n+ A5 formwork break-even"),
    ]
    for x, y, text in boxes:
        _box(ax_p, x, y, 7.5, 1.35, text, PALE)
    for y_from, y_to in ((7.55, 6.70), (5.35, 4.50), (3.15, 2.20)):
        ax_p.add_patch(
            FancyArrowPatch(
                (4.9, y_from),
                (4.9, y_to),
                arrowstyle="-|>",
                mutation_scale=9,
                linewidth=0.8,
                color=NAVY,
                zorder=4,
            )
        )
    ax_p.text(
        5.0,
        0.35,
        "5,184 designs     36 frames     287 pytest checks",
        ha="center",
        va="center",
        fontsize=8.5,
        color=SLATE,
    )
    save_pair(fig, PAPER_DIR / "fig1_workflow_geometry.pdf", PREVIEW_DIR / "fig1_workflow_geometry.png", PREVIEW_DPI)


def _frame_labels(frame: pd.DataFrame) -> pd.DataFrame:
    """Keep the twelve independent checks and give each a short axis label."""
    names = {
        ("a_cantilever", "tip_displacement_m"): "Cantilever tip displacement",
        ("a_cantilever", "base_moment_knm"): "Cantilever base moment",
        ("b_fixed_beam", "left_end_moment_knm"): "Fixed beam, wL²/12",
        ("b_portal", "beam_left_moment_knm"): "Portal beam-end moment",
        ("b_portal", "column_top_moment_knm"): "Portal column-top moment",
        ("a_shear3", "period_T1_s"): "Shear building, T1",
        ("a_shear3", "period_T2_s"): "Shear building, T2",
        ("a_shear3", "roof_displacement_m"): "Shear building, roof drift",
        ("a_shear3", "base_shear_kn"): "Shear building, base shear",
        ("a_moment2", "displacement_norm_m"): "Two-storey, displacement",
        ("a_moment2", "base_shear_kn"): "Two-storey, base shear",
        ("a_moment2", "period_T1_s"): "Two-storey, T1",
    }
    rows = []
    for _, row in frame.iterrows():
        key = (row["benchmark"], row["quantity"])
        rows.append(
            {
                "label": names[key],
                "error_percent": 100.0 * float(row["abs_rel_error"]),
            }
        )
    out = pd.DataFrame(rows)
    # Largest error at the top of a horizontal bar chart.
    return out.sort_values("error_percent", ascending=True)


def _shell_references(card: pd.DataFrame) -> dict[str, float]:
    """Reference displacements used for normalisation, from the benchmark card."""
    want = {
        "scordelis_lo": "reference_displacement",
        "hemisphere": "reference_displacement",
    }
    found: dict[str, float] = {}
    for problem, quantity in want.items():
        part = card[(card["problem"] == problem) & (card["quantity"] == quantity)]
        if len(part) != 1:
            raise RuntimeError(f"Missing shell reference for {problem}")
        found[problem] = float(part["value"].iloc[0])
    return found


def fig_verification() -> None:
    """OpenSeesPy frame errors and CalculiX shell ratios.

    Panel A reads validation/independent_frame_benchmark.csv. Panel B reads
    results/benchmarks_convergence.csv and checks the reference displacement
    against validation/benchmarks.csv. The run file is read only.
    """
    frame = pd.read_csv(FRAME_CSV)
    card = pd.read_csv(SHELL_CARD_CSV)
    shell = pd.read_csv(SHELL_RUN_CSV)
    shell.columns = [c.split(" ")[0] for c in shell.columns]
    refs = _shell_references(card)
    for problem, ref in refs.items():
        stored = shell.loc[shell["problem"] == problem, "reference"].unique()
        if len(stored) != 1 or not math.isclose(float(stored[0]), ref, rel_tol=0, abs_tol=1e-9):
            raise RuntimeError(f"Shell reference mismatch for {problem}: card {ref}, run {stored}")

    plotted = _frame_labels(frame)
    portal = plotted.loc[plotted["label"] == "Portal beam-end moment", "error_percent"].iloc[0]
    if not math.isclose(portal, 0.19607228, rel_tol=0, abs_tol=5e-4):
        raise RuntimeError(f"Portal error is {portal} %, expected about 0.196 %")

    fig, (ax_a, ax_b) = plt.subplots(1, 2, figsize=(7.48, 3.85), gridspec_kw={"width_ratios": [1.15, 1]})

    y = np.arange(len(plotted))
    errors = plotted["error_percent"].to_numpy()
    # A zero error cannot sit on a log axis. The fixed-beam row is stored as 0.
    draw = np.where(errors > 0, errors, 1e-16)
    colours = [TERRACOTTA if e > 0.01 else NAVY for e in errors]
    ax_a.barh(y, draw, color=colours, height=0.62, zorder=2, edgecolor="none")
    ax_a.set_yticks(y)
    ax_a.set_yticklabels(plotted["label"].tolist())
    ax_a.set_xscale("log")
    ax_a.set_xlabel("Absolute relative error [%]")
    ax_a.set_xlim(1e-16, 1.0)
    ax_a.set_title("(a)  Independent frame check", loc="left", color=NAVY, fontsize=10, fontweight="bold")
    polish(ax_a)
    ax_a.grid(True, axis="x", color=GRID, linewidth=0.45)
    ax_a.grid(False, axis="y")

    style = {
        "scordelis_lo": ("Scordelis–Lo roof", TEAL, "o"),
        "hemisphere": ("Pinched hemisphere", TERRACOTTA, "s"),
    }
    for problem, (name, colour, marker) in style.items():
        part = shell[shell["problem"] == problem].sort_values("elements_per_side")
        ax_b.plot(
            part["elements_per_side"],
            part["normalised"],
            color=colour,
            marker=marker,
            markersize=5.5,
            markerfacecolor=WHITE,
            markeredgewidth=0.9,
            markeredgecolor=colour,
            linewidth=1.1,
            label=name,
            zorder=3,
        )
    ax_b.axhline(1.0, color=SLATE, linewidth=0.7, linestyle=(0, (4, 2)), zorder=1)
    ax_b.set_xticks([4, 8, 16])
    ax_b.set_xlim(3, 17.5)
    ax_b.set_ylim(0.75, 1.04)
    ax_b.set_xlabel("Elements per side of the modelled patch")
    ax_b.set_ylabel("Computed / reference displacement")
    ax_b.set_title("(b)  CalculiX shell benchmarks", loc="left", color=NAVY, fontsize=10, fontweight="bold")
    ax_b.legend(frameon=False, loc="lower right")
    polish(ax_b)
    sc = shell[(shell["problem"] == "scordelis_lo") & (shell["elements_per_side"] == 16)]["normalised"].iloc[0]
    he = shell[(shell["problem"] == "hemisphere") & (shell["elements_per_side"] == 16)]["normalised"].iloc[0]
    ax_b.text(
        0.03,
        0.97,
        f"At 16 elements: roof {sc:.4f}, hemisphere {he:.4f}\n"
        f"References {refs['scordelis_lo']:.4f} and {refs['hemisphere']:.4f}",
        transform=ax_b.transAxes,
        ha="left",
        va="top",
        fontsize=7.5,
        color=SLATE,
    )
    fig.tight_layout(w_pad=1.6)
    save_pair(fig, PAPER_DIR / "fig2_verification.pdf", PREVIEW_DIR / "fig2_verification.png", PREVIEW_DPI)


def _allowance(a5: pd.DataFrame) -> pd.DataFrame:
    """One row per frame: the carbon allowance before the A1–A3 saving disappears."""
    cols = ["building_id", "seismic_grade", "delta_max_kgco2e_m2"]
    frames = a5[cols].drop_duplicates()
    if len(frames) != N_COMPARED:
        raise RuntimeError(f"Expected {N_COMPARED} frames, found {len(frames)}")
    return frames.sort_values("delta_max_kgco2e_m2").reset_index(drop=True)


def _factors(a5: pd.DataFrame) -> dict[str, float]:
    """First-use formwork factors, kgCO2e per square metre of formwork."""
    table = a5.groupby("material")["factor_first_use_kgco2e_m2"].unique()
    out: dict[str, float] = {}
    for material, values in table.items():
        if len(values) != 1:
            raise RuntimeError(f"More than one factor for {material}")
        out[str(material)] = float(values[0])
    return out


def _remaining(savers: np.ndarray, factor: float, n: int) -> int:
    """How many of the 32 saving frames stay below the conventional take-off.

    The charge at n uses is F/n. The saving remains when that charge is
    strictly inside the allowance, which is how saving_remains is stored.
    """
    return int(np.sum(factor / n < savers))


def fig_a5(a5: pd.DataFrame) -> None:
    """Allowance across 33 frames, and the reuse count that keeps 32 of them negative.

    'Negative' here means the shell A1–A3 take-off plus F/n is still below
    the conventional A1–A3 take-off. It does not mean the building emits
    less than zero. That wording is in paper/audit/RISK_CLOSURES.md.
    """
    frames = _allowance(a5)
    factors = _factors(a5)
    delta = frames["delta_max_kgco2e_m2"].to_numpy()
    median = float(np.median(delta))
    if r2(median) != EXPECT_MEDIAN_DELTA:
        raise RuntimeError(f"Median allowance {median} does not round to {EXPECT_MEDIAN_DELTA}")

    def one(prefix: str) -> float:
        part = frames[frames["building_id"].str.startswith(prefix)]
        if len(part) != 1:
            raise RuntimeError(f"Expected one frame for {prefix}")
        return float(part["delta_max_kgco2e_m2"].iloc[0])

    tight = one("s03-p030")
    erased = one("s05-p030")
    tail7 = one("s07-p030")
    tail8 = one("s08-p030")
    for got, exp, name in (
        (tight, EXPECT_TIGHTEST, "s03-p030"),
        (erased, EXPECT_ERASED, "s05-p030"),
        (tail7, EXPECT_S07, "s07-p030"),
        (tail8, EXPECT_S08, "s08-p030"),
    ):
        if r2(got) != exp:
            raise RuntimeError(f"{name} allowance {got} does not round to {exp}")

    savers = delta[delta > 0]
    if len(savers) != N_SAVING_FRAMES:
        raise RuntimeError(f"Expected {N_SAVING_FRAMES} positive allowances, found {len(savers)}")
    if _remaining(savers, factors["timber"], 7) != EXPECT_TIMBER_AT_7:
        raise RuntimeError("Timber count at 7 uses does not match the closure table")
    if _remaining(savers, factors["plywood"], 7) != EXPECT_PLYWOOD_AT_7:
        raise RuntimeError("Plywood count at 7 uses does not match the closure table")

    def full_cover(factor: float) -> int:
        for n in range(REUSE_MIN, REUSE_MAX + 1):
            if _remaining(savers, factor, n) == N_SAVING_FRAMES:
                return n
        raise RuntimeError(f"No full cover by {REUSE_MAX} uses for factor {factor}")

    if full_cover(factors["plastic"]) != EXPECT_PLASTIC_FULL:
        raise RuntimeError("Plastic full-coverage reuse does not match the closure")
    if full_cover(factors["steel"]) != EXPECT_STEEL_FULL:
        raise RuntimeError("Steel full-coverage reuse does not match the closure")

    fig = plt.figure(figsize=(7.48, 3.7))
    ax_a = fig.add_axes((0.08, 0.16, 0.40, 0.72))
    ax_b = fig.add_axes((0.58, 0.16, 0.38, 0.72))

    body = frames[frames["delta_max_kgco2e_m2"] < 20].reset_index(drop=True)
    x = np.arange(len(body))
    colours = []
    for _, row in body.iterrows():
        value = float(row["delta_max_kgco2e_m2"])
        if value < 0:
            colours.append(TERRACOTTA)
        elif row["building_id"].startswith("s03-p030"):
            colours.append(TEAL)
        else:
            colours.append(NAVY)
    ax_a.vlines(x, 0, body["delta_max_kgco2e_m2"], color=SLATE, linewidth=0.6, zorder=2)
    ax_a.scatter(x, body["delta_max_kgco2e_m2"], c=colours, s=16, zorder=3, linewidths=0)
    ax_a.axhline(median, color=SLATE, linewidth=0.7, linestyle=(0, (4, 2)), zorder=1)
    ax_a.set_xlim(-1, len(body))
    ax_a.set_ylim(-2.2, 14.5)
    ax_a.set_xticks([])
    ax_a.set_ylabel("A5 allowance  δ  [kgCO2e/m²]")
    ax_a.set_xlabel(
        f"33 frames, sorted. Off this scale: s07-p030 {r2(tail7):.2f}, s08-p030 {r2(tail8):.2f}"
    )
    ax_a.set_title("(a)  Whole-building carbon allowance", loc="left", color=NAVY, fontsize=10, fontweight="bold")
    polish(ax_a)
    ax_a.annotate(
        f"median {r2(median):.2f}",
        xy=(6, median),
        xytext=(0.4, 9.6),
        fontsize=7.5,
        color=SLATE,
        arrowprops={"arrowstyle": "-", "color": SLATE, "lw": 0.5},
        ha="left",
    )
    ax_a.annotate(
        f"s05-p030  {r2(erased):.2f}",
        xy=(0, erased),
        xytext=(2.2, -1.35),
        fontsize=7.5,
        color=TERRACOTTA,
        arrowprops={"arrowstyle": "-", "color": TERRACOTTA, "lw": 0.5},
        ha="left",
        va="center",
    )
    ax_a.text(0.4, 12.3, f"s03-p030  {r2(tight):.2f}", color=TEAL, fontsize=7.5, ha="left", va="center")


    reuse = np.arange(REUSE_MIN, REUSE_MAX + 1)
    series = (
        ("timber", "Timber, 55", NAVY, "-"),
        ("plywood", "Plywood, 76", TERRACOTTA, "-"),
        ("plastic", "Plastic, 194", TEAL, "-"),
        ("steel", "Steel, 262.9", SLATE, (0, (4, 1.6))),
    )
    for key, label, colour, linestyle in series:
        counts = [_remaining(savers, factors[key], int(n)) / N_SAVING_FRAMES for n in reuse]
        ax_b.plot(reuse, counts, color=colour, linewidth=1.25, linestyle=linestyle, label=label, zorder=3)
    ax_b.axvline(7, color="#d9d6cf", linewidth=0.7, zorder=1)
    ax_b.set_xlim(1, 70)
    ax_b.set_ylim(-0.02, 1.08)
    ax_b.set_xlabel("Mould reuses")
    ax_b.set_ylabel(f"Fraction of {N_SAVING_FRAMES} saving frames still below")
    ax_b.set_title("(b)  Reuse needed to keep the saving", loc="left", color=NAVY, fontsize=10, fontweight="bold")
    ax_b.legend(frameon=False, loc="lower right", ncol=1)
    polish(ax_b)
    ax_b.text(
        18,
        0.52,
        f"7 uses: timber {EXPECT_TIMBER_AT_7}/32, plywood {EXPECT_PLYWOOD_AT_7}/32",
        fontsize=7.5,
        color=INK,
        ha="left",
        va="center",
    )
    ax_b.text(44, 0.90, "plastic 50", fontsize=7.5, color=TEAL, ha="right", va="top")
    ax_b.text(67, 0.90, "steel 68", fontsize=7.5, color=SLATE, ha="right", va="top")
    save_pair(fig, PAPER_DIR / "fig_a5_formwork.pdf", PREVIEW_DIR / "fig_a5_formwork.png", PREVIEW_DPI)


def _ga_column(ax: plt.Axes, title: str, face: str) -> None:
    """One column of the graphical abstract, with the axes turned off."""
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.set_axis_off()
    ax.add_patch(
        FancyBboxPatch(
            (0.25, 0.35),
            9.5,
            9.3,
            boxstyle="round,pad=0.02,rounding_size=0.18",
            facecolor=face,
            edgecolor=NAVY,
            linewidth=1.0,
        )
    )
    ax.text(5.0, 8.85, title, ha="center", va="center", fontsize=20, color=NAVY, fontweight="bold")


def fig_graphical_abstract() -> None:
    """Wide three-column abstract. Key lines are large enough to survive shrinking.

    The 14.3 %, 5.66 %, and 5.65 % figures are the case-base and
    drop-grade-I medians in paper/audit/RISK_CLOSURES.md. The reuse gate is
    the same count the A5 figure asserts against the sensitivity CSV.
    """
    fig, axes = plt.subplots(1, 3, figsize=(13.0, 5.0))
    fig.subplots_adjust(left=0.015, right=0.985, top=0.97, bottom=0.03, wspace=0.04)
    _ga_column(axes[0], "Coupled benchmark", "#f7f5f2")
    _ga_column(axes[1], "Whole-building A1–A3", "#f7f5f2")
    _ga_column(axes[2], "A5 formwork gate", "#f7f5f2")

    left = axes[0]
    # Small frame icon.
    for x in (1.6, 3.3, 5.0):
        left.plot([x, x], [4.3, 7.3], color=NAVY, linewidth=2.0, solid_capstyle="butt")
    for y in (4.3, 5.5, 6.7):
        left.plot([1.6, 5.0], [y, y], color=NAVY, linewidth=1.4)
    left.add_patch(Arc((2.45, 6.35), 1.45, 0.7, theta1=0, theta2=180, edgecolor=TEAL, linewidth=1.8))
    left.plot([3.3, 5.0], [6.55, 6.55], color=TERRACOTTA, linewidth=2.4)
    left.text(5.0, 3.55, "3–8 storey seismic RC frames", ha="center", va="center", fontsize=15)
    left.text(5.0, 2.75, "33 comparable frames", ha="center", va="center", fontsize=15)
    left.text(5.0, 1.95, "5,184 designs", ha="center", va="center", fontsize=15)
    left.text(5.0, 1.05, "Thin shell    vs    120 mm beam-slab", ha="center", va="center", fontsize=14, color=SLATE)

    mid = axes[1]
    # Two bars: floor median and whole-building median, same scale.
    mid.add_patch(Rectangle((2.0, 2.15), 1.7, 4.6, facecolor=TEAL, edgecolor="none"))
    mid.add_patch(Rectangle((5.3, 2.15), 1.7, 1.82, facecolor=NAVY, edgecolor="none"))
    mid.text(2.85, 6.95, "14.3%", ha="center", va="bottom", fontsize=16, color=TEAL, fontweight="bold")
    mid.text(6.15, 4.15, "5.66%", ha="center", va="bottom", fontsize=16, color=NAVY, fontweight="bold")
    mid.text(2.85, 1.55, "Floor only", ha="center", va="center", fontsize=13)
    mid.text(6.15, 1.55, "Whole building", ha="center", va="center", fontsize=13)
    mid.text(5.0, 0.75, "5.65% without the grade-I column jumps", ha="center", va="center", fontsize=13, color=SLATE)

    right = axes[2]
    right.text(5.0, 6.7, "1 use", ha="center", va="center", fontsize=18, color=TERRACOTTA, fontweight="bold")
    right.text(5.0, 5.7, "fails 31 of 32 frames", ha="center", va="center", fontsize=16)
    right.annotate(
        "",
        xy=(7.6, 4.55),
        xytext=(2.4, 4.55),
        arrowprops={"arrowstyle": "-|>", "color": NAVY, "lw": 1.2, "mutation_scale": 14},
    )
    right.text(5.0, 3.45, "Plastic  ≤  50 uses", ha="center", va="center", fontsize=16, color=TEAL)
    right.text(5.0, 2.45, "Steel  ≤  68 uses", ha="center", va="center", fontsize=16, color=NAVY)
    right.text(5.0, 1.15, "then every saving frame stays below", ha="center", va="center", fontsize=13, color=SLATE)

    save_pair(
        fig,
        SUBMISSION_DIR / "graphical_abstract.pdf",
        SUBMISSION_DIR / "graphical_abstract.png",
        GA_DPI,
    )


def assert_outputs() -> None:
    """Every new PDF and PNG must exist and be non-empty, and carry no date mark."""
    paths = [
        PAPER_DIR / "fig1_workflow_geometry.pdf",
        PAPER_DIR / "fig2_verification.pdf",
        PAPER_DIR / "fig_a5_formwork.pdf",
        PREVIEW_DIR / "fig1_workflow_geometry.png",
        PREVIEW_DIR / "fig2_verification.png",
        PREVIEW_DIR / "fig_a5_formwork.png",
        SUBMISSION_DIR / "graphical_abstract.pdf",
        SUBMISSION_DIR / "graphical_abstract.png",
    ]
    for path in paths:
        size = path.stat().st_size if path.exists() else 0
        if size <= 0:
            raise RuntimeError(f"Missing or empty: {path}")
        blob = path.read_bytes()
        for mark in (b"CreationDate", b"ModDate", b"/Date"):
            if mark in blob:
                raise RuntimeError(f"{path.name} still contains {mark.decode()}")
        print(f"ok  {size:8d}  {path.relative_to(ROOT)}")


def main() -> None:
    """Draw the four new figures and check the files."""
    apply_style()
    a5 = pd.read_csv(A5_CSV)
    fig_workflow()
    fig_verification()
    fig_a5(a5)
    fig_graphical_abstract()
    assert_outputs()


if __name__ == "__main__":
    main()
