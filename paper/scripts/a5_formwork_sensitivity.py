# paper/scripts/a5_formwork_sensitivity.py
"""A5 formwork break-even on the frozen 33-frame verdicts.

Reads ``results/verdicts_buildings.csv`` only. Does not open the 5,184-row
shell file and does not run OpenSees or CalculiX.

The whole-building saving in the frozen file is

    S_b = 1 - s_bld / c_bld

with ``c_bld`` and ``s_bld`` in kgCO2e per square metre of strip floor.
An extra formwork term δ, added only to the shell, erases that saving when

    δ = c_bld - s_bld.

That δ is the maximum additional A5 formwork carbon, in kgCO2e/m^2 of floor.
It is a property of the frozen rows. It is not a formwork quantity.

Published first-use factors are then spread over 1, 5, 10, 20 and 50 uses:

    charge(n) = F / n

under the explicit assumption that one square metre of formwork contact
covers one square metre of floor. A vault soffit is larger than the floor
plan, so this assumption understates a shell mould. The frozen CSVs have
no formwork area, so no better factor is available. The charge is
exploratory in the same sense as the 1.3125 strip bound.

Factors, production and construction, first use, per square metre of
formwork (a 3.0 m by 3.6 m panel, 10.8 m^2):

* timber 55 kgCO2eq/m^2
* plywood 76 kgCO2eq/m^2
* plastic 194 kgCO2eq/m^2
* steel 262.9 kgCO2eq/m^2

Source: Tighnavard Balasbaneh, Sher and Ibrahim, Ain Shams Engineering
Journal 15 (2024) 102585, doi:10.1016/j.asej.2023.102585. The same paper
limits timber and plywood to 7 uses and evaluates plastic and steel at 50
uses. A reuse count above that life is reported, and it is flagged.

No GFRP shell-mould factor in kgCO2e/m^2 was verified for this sheet, so
none is used. The plastic row is the polymer formwork in that paper. It is
not a GFRP mould. The timber row is conventional timber formwork. It is not
a CNC-milled shell mould.

"Net carbon-negative" in the output means the shell take-off plus this A5
term is still below the conventional A1-A3 take-off. It does not mean the
building emits less than zero.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
VERDICTS = ROOT / "results" / "verdicts_buildings.csv"
OUT_CSV = ROOT / "paper" / "tables" / "a5_sensitivity.csv"
OUT_TEX = ROOT / "paper" / "tables" / "tab_a5_sensitivity.tex"

#: First-use production and construction GWP [kgCO2eq/m^2 of formwork].
FACTOR_KGCO2E_M2: dict[str, float] = {
    "timber": 55.0,
    "plywood": 76.0,
    "plastic": 194.0,
    "steel": 262.9,
}

#: Published use limit before a new set is required [-].
SERVICE_LIFE: dict[str, int] = {
    "timber": 7,
    "plywood": 7,
    "plastic": 50,
    "steel": 50,
}

#: Reuse counts requested for the sheet [-].
CYCLES: tuple[int, ...] = (1, 5, 10, 20, 50)

SOURCE = (
    "Tighnavard Balasbaneh, Sher and Ibrahim, "
    "Ain Shams Engineering Journal 15 (2024) 102585, "
    "doi:10.1016/j.asej.2023.102585"
)


def load_base_rows(path: Path) -> list[dict[str, str]]:
    """Read the base-case verdict rows.

    Args:
        path: Frozen ``verdicts_buildings.csv``.

    Returns:
        The 33 base rows. Any other case is ignored.
    """
    with path.open(newline="", encoding="utf-8") as handle:
        rows = [row for row in csv.DictReader(handle) if row["case"] == "base"]
    if len(rows) != 33:
        raise RuntimeError(f"expected 33 base rows, found {len(rows)}")
    return rows


def maximum_additional(conventional: float, shell: float) -> float:
    """Formwork addition that erases S_b [kgCO2e/m^2 of floor].

    Args:
        conventional: Conventional whole-building A1-A3 carbon [kgCO2e/m^2].
        shell: Shell whole-building A1-A3 carbon [kgCO2e/m^2].

    Returns:
        c_bld - s_bld. Negative means the shell is already above the
        conventional take-off before any formwork is added.
    """
    return conventional - shell


def minimum_reuses(factor: float, allowance: float) -> int | None:
    """Smallest reuse count that keeps the shell below the conventional frame.

    Args:
        factor: First-use formwork factor [kgCO2e/m^2].
        allowance: Maximum additional formwork [kgCO2e/m^2].

    Returns:
        Smallest integer n with factor / n <= allowance, or None when the
        allowance is not positive.
    """
    if allowance <= 0.0:
        return None
    if factor <= allowance:
        return 1
    return int(math.ceil(factor / allowance - 1.0e-12))


def build_rows(verdicts: list[dict[str, str]]) -> list[dict[str, str]]:
    """One output row per frame, with every material and every cycle.

    Args:
        verdicts: Base-case rows.

    Returns:
        Flat rows for the CSV.
    """
    out = []
    for verdict in verdicts:
        conventional = float(verdict["c_bld"])
        shell = float(verdict["s_bld"])
        saving = float(verdict["s_b"])
        rebuilt = 1.0 - shell / conventional
        # The frozen CSV rounds c_bld and s_bld. Rebuilding S_b from those
        # rounded carbons moves the fraction by a few millionths.
        if abs(rebuilt - saving) > 1.0e-4:
            raise RuntimeError(f"{verdict['building_id']} S_b does not match c_bld and s_bld")
        allowance = maximum_additional(conventional, shell)
        for material, factor in FACTOR_KGCO2E_M2.items():
            n_min = minimum_reuses(factor, allowance)
            life = SERVICE_LIFE[material]
            for cycles in CYCLES:
                charge = factor / cycles
                out.append({
                    "building_id": verdict["building_id"],
                    "storeys": verdict["storeys"],
                    "pga_g": verdict["pga_g"],
                    "seismic_grade": verdict["seismic_grade"],
                    "s_b": f"{saving:.8g}",
                    "c_bld_kgco2e_m2": f"{conventional:.8g}",
                    "s_bld_kgco2e_m2": f"{shell:.8g}",
                    "delta_max_kgco2e_m2": f"{allowance:.8g}",
                    "material": material,
                    "factor_first_use_kgco2e_m2": f"{factor:.8g}",
                    "published_service_life": str(life),
                    "reuse_cycles": str(cycles),
                    "charge_kgco2e_m2": f"{charge:.8g}",
                    "saving_remains": str(allowance > charge),
                    "n_min_reuses": "" if n_min is None else str(n_min),
                    "n_min_exceeds_published_life": (
                        "" if n_min is None else str(n_min > life)
                    ),
                    "formwork_area_assumption": "1 m^2 formwork contact per 1 m^2 floor",
                    "source": SOURCE,
                })
    return out


def write_csv(rows: list[dict[str, str]]) -> None:
    """Write the long CSV.

    Args:
        rows: Rows from ``build_rows``.
    """
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def _tex_id(building_id: str) -> str:
    """Escape a building id for a LaTeX cell.

    Args:
        building_id: Frozen id such as ``s07-p030-tg35-C40``.

    Returns:
        The id with underscores escaped. Hyphens are left as printed.
    """
    return building_id.replace("_", r"\_")


def write_tex(verdicts: list[dict[str, str]]) -> None:
    """Write a 33-row break-even table and a cycle-count summary.

    Args:
        verdicts: Base-case rows, in file order.
    """
    lines = [
        "% paper/tables/tab_a5_sensitivity.tex",
        "% Exploratory A5 formwork sheet. Not a new simulation.",
        "% Factors: Tighnavard Balasbaneh, Sher and Ibrahim,",
        "% Ain Shams Engineering Journal 15 (2024) 102585.",
        r"\begin{tabular}{lrrrrrr}",
        r"\toprule",
        r"Frame & $S_b$ [\%] & $\delta_{\max}$ & $n$ timber & $n$ plywood & $n$ plastic & $n$ steel \\",
        r" &  & [kgCO$_2$e/m$^2$] &  &  &  &  \\",
        r"\midrule",
    ]
    allowances = []
    for verdict in verdicts:
        conventional = float(verdict["c_bld"])
        shell = float(verdict["s_bld"])
        saving = 100.0 * float(verdict["s_b"])
        allowance = maximum_additional(conventional, shell)
        allowances.append(allowance)
        cells = []
        for material, factor in FACTOR_KGCO2E_M2.items():
            n_min = minimum_reuses(factor, allowance)
            cells.append("--" if n_min is None else str(n_min))
        lines.append(
            f"{_tex_id(verdict['building_id'])} & {saving:.2f} & {allowance:.2f} & "
            + " & ".join(cells) + r" \\"
        )
    lines += [r"\bottomrule", r"\end{tabular}", ""]
    lines += [
        r"\begin{tabular}{lrrrrr}",
        r"\toprule",
        r"Material & 1 use & 5 uses & 10 uses & 20 uses & 50 uses \\",
        r"\midrule",
    ]
    for material, factor in FACTOR_KGCO2E_M2.items():
        counts = []
        for cycles in CYCLES:
            charge = factor / cycles
            kept = sum(1 for allowance in allowances if allowance > charge)
            counts.append(str(kept))
        lines.append(material + " & " + " & ".join(counts) + r" \\")
    lines += [
        r"\bottomrule",
        r"\end{tabular}",
        "",
        "% The second table counts how many of the 33 frames still have",
        "% s_bld + F/n < c_bld. Timber and plywood are published for 7 uses;",
        "% counts past that life assume one mould is spread further than the paper allows.",
    ]
    OUT_TEX.write_text("\n".join(lines) + "\n", encoding="utf-8")


def summarise(verdicts: list[dict[str, str]]) -> None:
    """Print the break-even figures used in the audit note.

    Args:
        verdicts: Base-case rows.
    """
    allowances = []
    for verdict in verdicts:
        allowance = maximum_additional(float(verdict["c_bld"]), float(verdict["s_bld"]))
        allowances.append((verdict["building_id"], allowance, float(verdict["s_b"])))
    positive = [item for item in allowances if item[1] > 0.0]
    ordered = sorted(positive, key=lambda item: item[1])
    print(f"frames {len(allowances)}")
    print(f"already_erased {len(allowances) - len(positive)}")
    print(f"delta_min_positive {ordered[0][0]} {ordered[0][1]:.4f}")
    print(f"delta_median {sorted(item[1] for item in allowances)[16]:.4f}")
    for material, factor in FACTOR_KGCO2E_M2.items():
        n_values = [minimum_reuses(factor, allowance) for _, allowance, _ in positive]
        n_at_tight = minimum_reuses(factor, ordered[0][1])
        n_at_median = minimum_reuses(factor, sorted(item[1] for item in positive)[len(positive) // 2])
        print(
            f"{material} factor {factor} tightest_n {n_at_tight} "
            f"median_frame_n {n_at_median} max_n {max(n_values)}"
        )


def main() -> None:
    """Read the frozen verdicts and write the CSV and the LaTeX table."""
    verdicts = load_base_rows(VERDICTS)
    rows = build_rows(verdicts)
    write_csv(rows)
    write_tex(verdicts)
    summarise(verdicts)
    print(f"csv_rows {len(rows)}")
    print(f"csv {OUT_CSV}")
    print(f"tex {OUT_TEX}")


if __name__ == "__main__":
    main()
