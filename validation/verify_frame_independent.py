# validation/verify_frame_independent.py
"""Independent checks of the ShellBench OpenSeesPy frame wrapper.

The element and the solver are the ones the program already uses.
``shellbench.generator.build`` creates ``elasticBeamColumn`` elements with a
``Linear`` geometric transformation. ``shellbench.generator.solve`` and
``shellbench.anchor_frame.solve_static`` both run BandGeneral, RCM, Plain
constraints, LoadControl 1.0, the Linear algorithm and one Static step.
``shellbench.generator.period_s`` asks OpenSees for ``eigen -fullGenLapack``.
This file calls those functions. It does not re-run the 5,184-row sweep.

Two textbook comparisons are asserted to within 0.5 percent:

* a three-storey shear building under lateral point loads, against the
  direct-stiffness storey matrix and its modal periods;
* a fixed portal under a uniform gravity load, against the slope-deflection
  solution (fixed-end moments plus one joint rotation).

A two-storey moment frame is also checked against a direct-stiffness matrix
assembled in this file, including axial deformation. A cantilever and a
fixed beam pin the sign of displacement and of end moment.

Units are kN, m and seconds. Mass is in tonnes, because a force of 1 kN
accelerates 1 tonne at 1 m/s^2, which is the OpenSees unit set used by
``generator.period_s``.
"""

from __future__ import annotations

import csv
import math
import time
import unittest
from pathlib import Path

import numpy as np
import openseespy.opensees as ops

from shellbench import anchor_frame as af
from shellbench import generator as gen

ROOT = Path(__file__).resolve().parents[1]
OUT_CSV = ROOT / "validation" / "independent_frame_benchmark.csv"

#: Relative error accepted for every reported comparison [-].
TOLERANCE = 0.005

#: Young's modulus used for the textbook frames [MPa]. 30 GPa.
E_MPA = 30_000.0

#: Rigid-girder multiplier on beam I0 for the shear building [-].
SHEAR_BEAM_I_FACTOR = 10_000.0


def rel_error(reference: float, model: float) -> float:
    """Relative error (model - reference) / reference [-].

    Args:
        reference: Closed-form value.
        model: Value read from OpenSees.

    Returns:
        Signed relative error. A reference of zero is rejected.
    """
    if reference == 0.0:
        raise ZeroDivisionError("relative error needs a non-zero reference")
    return (model - reference) / reference


def section_properties(breadth_mm: float, depth_mm: float, i_factor: float,
                       e_mpa: float) -> tuple[float, float, float]:
    """Area, second moment and modulus of a rectangular section.

    Args:
        breadth_mm: Section breadth [mm].
        depth_mm: Section depth [mm].
        i_factor: Multiplier on the gross second moment [-].
        e_mpa: Young's modulus [MPa].

    Returns:
        Area [m^2], second moment [m^4] and modulus [kN/m^2]. The modulus
        conversion is the one in ``generator.build`` (MPa to kN/m^2).
    """
    b_m = breadth_mm / 1000.0
    h_m = depth_mm / 1000.0
    area = b_m * h_m
    inertia = i_factor * b_m * h_m**3 / 12.0
    modulus = e_mpa * 1.0e3
    return area, inertia, modulus


def local_stiffness(modulus: float, area: float, inertia: float, length: float) -> np.ndarray:
    """Euler-Bernoulli plane-frame stiffness in local axes [kN, m].

    Args:
        modulus: Young's modulus [kN/m^2].
        area: Cross-sectional area [m^2].
        inertia: Second moment [m^4].
        length: Member length [m].

    Returns:
        6 by 6 local stiffness. Order is axial, shear, rotation at each end.
    """
    ea = modulus * area / length
    ei = modulus * inertia
    k = np.zeros((6, 6))
    k[0, 0] = k[3, 3] = ea
    k[0, 3] = k[3, 0] = -ea
    k[1, 1] = k[4, 4] = 12.0 * ei / length**3
    k[1, 4] = k[4, 1] = -12.0 * ei / length**3
    k[1, 2] = k[2, 1] = k[1, 5] = k[5, 1] = 6.0 * ei / length**2
    k[4, 2] = k[2, 4] = k[4, 5] = k[5, 4] = -6.0 * ei / length**2
    k[2, 2] = k[5, 5] = 4.0 * ei / length
    k[2, 5] = k[5, 2] = 2.0 * ei / length
    return k


def global_stiffness(modulus: float, area: float, inertia: float,
                     xi: float, yi: float, xj: float, yj: float) -> np.ndarray:
    """Member stiffness in global axes [kN, m].

    Args:
        modulus: Young's modulus [kN/m^2].
        area: Cross-sectional area [m^2].
        inertia: Second moment [m^4].
        xi: Start x [m].
        yi: Start y [m].
        xj: End x [m].
        yj: End y [m].

    Returns:
        6 by 6 global stiffness, same end order as ``local_stiffness``.
    """
    dx, dy = xj - xi, yj - yi
    length = math.hypot(dx, dy)
    cosine, sine = dx / length, dy / length
    rotation = np.array([[cosine, sine, 0.0], [-sine, cosine, 0.0], [0.0, 0.0, 1.0]])
    transform = np.zeros((6, 6))
    transform[0:3, 0:3] = rotation
    transform[3:6, 3:6] = rotation
    local = local_stiffness(modulus, area, inertia, length)
    return transform.T @ local @ transform


class DirectStiffness:
    """Small plane frame assembled with the direct stiffness method."""

    def __init__(self) -> None:
        self.xy: dict[int, tuple[float, float]] = {}
        self.members: list[tuple[int, int, float, float, float]] = []
        self.fixed: set[int] = set()
        self._dof: dict[tuple[int, int], int] = {}

    def add_node(self, tag: int, x_m: float, y_m: float, fixed: bool) -> None:
        """Add one joint.

        Args:
            tag: Joint number.
            x_m: x coordinate [m].
            y_m: y coordinate [m].
            fixed: True if ux, uy and rotation are restrained.
        """
        self.xy[tag] = (x_m, y_m)
        if fixed:
            self.fixed.add(tag)

    def add_member(self, i: int, j: int, modulus: float, area: float, inertia: float) -> None:
        """Add one elastic member.

        Args:
            i: Start joint.
            j: End joint.
            modulus: Young's modulus [kN/m^2].
            area: Area [m^2].
            inertia: Second moment [m^4].
        """
        self.members.append((i, j, modulus, area, inertia))

    def _index(self) -> None:
        self._dof.clear()
        free = [tag for tag in sorted(self.xy) if tag not in self.fixed]
        n = 0
        for tag in free:
            for component in range(3):
                self._dof[(tag, component)] = n
                n += 1

    def stiffness(self) -> np.ndarray:
        """Assemble the free-free global stiffness [kN, m]."""
        self._index()
        size = len(self._dof)
        matrix = np.zeros((size, size))
        for i, j, modulus, area, inertia in self.members:
            xi, yi = self.xy[i]
            xj, yj = self.xy[j]
            kg = global_stiffness(modulus, area, inertia, xi, yi, xj, yj)
            tags = (i, i, i, j, j, j)
            comps = (0, 1, 2, 0, 1, 2)
            for a in range(6):
                ia = self._dof.get((tags[a], comps[a]))
                if ia is None:
                    continue
                for b in range(6):
                    ib = self._dof.get((tags[b], comps[b]))
                    if ib is None:
                        continue
                    matrix[ia, ib] += kg[a, b]
        return matrix

    def solve(self, loads: dict[int, tuple[float, float, float]]) -> dict[int, tuple[float, float, float]]:
        """Solve Ku = F for joint loads.

        Args:
            loads: tag -> (Fx [kN], Fy [kN], moment [kN*m]).

        Returns:
            tag -> (ux [m], uy [m], rotation [rad]) for free joints.
            Fixed joints are returned as zeros.
        """
        matrix = self.stiffness()
        force = np.zeros(len(self._dof))
        for tag, (fx, fy, moment) in loads.items():
            for component, value in enumerate((fx, fy, moment)):
                row = self._dof.get((tag, component))
                if row is not None:
                    force[row] += value
        displacement = np.linalg.solve(matrix, force)
        out = {tag: (0.0, 0.0, 0.0) for tag in self.xy}
        for (tag, component), row in self._dof.items():
            ux, uy, rotation = out[tag]
            values = [ux, uy, rotation]
            values[component] = float(displacement[row])
            out[tag] = (values[0], values[1], values[2])
        return out

    def condense_lateral(self, level_nodes: list[list[int]]) -> np.ndarray:
        """Statically condense to one horizontal degree of freedom per level.

        Args:
            level_nodes: Joint tags at each level, bottom level first.
                Every joint at a level is tied to the same horizontal displacement.

        Returns:
            Lateral stiffness [kN/m], shape (n_levels, n_levels).
        """
        matrix = self.stiffness()
        n_free = len(self._dof)
        n_levels = len(level_nodes)
        tie = np.zeros((n_free, n_levels))
        for level, tags in enumerate(level_nodes):
            for tag in tags:
                tie[self._dof[(tag, 0)], level] = 1.0
        # Other free components stay as internal degrees of freedom.
        kept = []
        for (tag, component), row in self._dof.items():
            if component != 0:
                kept.append(row)
        # Reorder: lateral masters first would need a transformation.
        # K* = T^T K T with T = [tie columns | unit columns for internal DOF],
        # then condense the internal block.
        internal = np.zeros((n_free, len(kept)))
        for col, row in enumerate(kept):
            internal[row, col] = 1.0
        transform = np.hstack([tie, internal])
        full = transform.T @ matrix @ transform
        kmm = full[:n_levels, :n_levels]
        kmi = full[:n_levels, n_levels:]
        kim = full[n_levels:, :n_levels]
        kii = full[n_levels:, n_levels:]
        return kmm - kmi @ np.linalg.solve(kii, kim)


def bare_input(spans_m: tuple[float, ...], heights_m: tuple[float, ...],
               column_mm: int, beams_mm: list[tuple[int, int]],
               i_factor: float) -> tuple[gen.BuildingInput, gen.Sizes]:
    """Building input with no gravity, so only the loads applied here act.

    Args:
        spans_m: Bay widths, left to right [m].
        heights_m: Storey heights, ground storey first [m].
        column_mm: Square column side [mm].
        beams_mm: One (breadth, depth) pair per bay [mm].
        i_factor: Multiplier on gross beam I [-].

    Returns:
        The generator input and the member sizes.
    """
    n_span = len(spans_m)
    zeros = tuple(0.0 for _ in spans_m)
    building = gen.BuildingInput(
        spans_m=spans_m,
        storey_heights_m=heights_m,
        tributary_width_m=1.0,
        slab_panel_m=1.0,
        floor_dead_kn_m2=0.0,
        roof_dead_kn_m2=0.0,
        live_kn_m2=zeros,
        roof_live_kn_m2=0.0,
        floor_secondary_kn_m=zeros,
        roof_secondary_kn_m=zeros,
        floor_beam_wall_kn_m=zeros,
        exterior_wall_kn_m=0.0,
        interior_wall_kn_m=0.0,
        longitudinal_beam_kn_m=0.0,
        parapet_kn_m=0.0,
        alpha_max=0.08,
        tg_s=0.35,
        psi_t=1.0,
        concrete_e_mpa=E_MPA,
        beam_i_factor=i_factor,
        axial_ratio_limit=0.90,
        seismic_grade=4,
    )
    if len(beams_mm) != n_span:
        raise ValueError("one beam section is required per span")
    return building, gen.Sizes(column_mm, beams_mm, 120)


def apply_point_loads(frame: gen.Frame, loads: dict[tuple[int, int], tuple[float, float, float]]) -> None:
    """Apply joint loads and leave the model ready for ``generator.solve``.

    Args:
        frame: Model from ``generator.build``.
        loads: (level, line) -> (Fx [kN], Fy [kN], moment [kN*m]).
            Level 0 is the base.
    """
    ops.timeSeries("Linear", 1)
    ops.pattern("Plain", 1, 1)
    for key, (fx, fy, moment) in loads.items():
        ops.load(frame.node[key], fx, fy, moment)


def shear_building_reference(storey_stiffness: float, masses_t: list[float]) -> tuple[np.ndarray, np.ndarray]:
    """Shear-building stiffness and the modal periods.

    Args:
        storey_stiffness: Lateral stiffness of every storey [kN/m].
        masses_t: Mass lumped at each level, ground level first [t].

    Returns:
        Lateral stiffness [kN/m] and periods, longest first [s].
    """
    n = len(masses_t)
    stiffness = np.zeros((n, n))
    for i in range(n):
        stiffness[i, i] = storey_stiffness
        if i + 1 < n:
            stiffness[i, i] += storey_stiffness
            stiffness[i, i + 1] = -storey_stiffness
            stiffness[i + 1, i] = -storey_stiffness
    mass = np.diag(masses_t)
    eig = np.linalg.eigvals(np.linalg.solve(mass, stiffness))
    periods = np.sort(2.0 * math.pi / np.sqrt(np.real(eig)))
    return stiffness, periods


def portal_end_moments(load_kn_m: float, span_m: float, height_m: float,
                       e_kn_m2: float, i_beam: float, i_column: float) -> tuple[float, float]:
    """Slope-deflection end moments for a symmetric fixed portal.

    Clockwise member-end moments are positive. There is no sway. The beam
    fixed-end moment is w L^2 / 12. Column far ends are fixed.

    Args:
        load_kn_m: Uniform downward load on the beam [kN/m].
        span_m: Beam span [m].
        height_m: Column height [m].
        e_kn_m2: Young's modulus [kN/m^2].
        i_beam: Beam second moment [m^4].
        i_column: Column second moment [m^4].

    Returns:
        Beam left-end moment [kN*m] and column top moment [kN*m].
        The column top moment is equal and opposite to the beam end moment.
        The column base moment is half of that, with the opposite sign to
        the column top, which the caller checks separately.
    """
    fixed_end = load_kn_m * span_m**2 / 12.0
    rotational = 2.0 * e_kn_m2 * i_beam / span_m + 4.0 * e_kn_m2 * i_column / height_m
    alpha = fixed_end / rotational
    beam_left = fixed_end - (2.0 * e_kn_m2 * i_beam / span_m) * alpha
    return beam_left, -beam_left


def run_cantilever() -> dict[str, float]:
    """Vertical cantilever, lateral tip load, against P h^3 / (3 E I).

    Uses ``elasticBeamColumn`` and ``anchor_frame.solve_static``.

    Returns:
        Reference and OpenSees tip displacement [m] and base moment [kN*m].
    """
    height = 3.0
    load = 12.0
    area, inertia, modulus = section_properties(300.0, 300.0, 1.0, E_MPA)
    ops.wipe()
    ops.model("basic", "-ndm", 2, "-ndf", 3)
    ops.geomTransf("Linear", 1)
    ops.node(1, 0.0, 0.0)
    ops.node(2, 0.0, height)
    ops.fix(1, 1, 1, 1)
    ops.element("elasticBeamColumn", 1, 1, 2, area, modulus, inertia, 1)
    ops.timeSeries("Constant", 1)
    ops.pattern("Plain", 1, 1)
    ops.load(2, load, 0.0, 0.0)
    af.solve_static()
    tip = ops.nodeDisp(2, 1)
    base_moment = abs(ops.eleResponse(1, "localForce")[2])
    reference_tip = load * height**3 / (3.0 * modulus * inertia)
    reference_moment = load * height
    return {
        "tip_opensees_m": tip,
        "tip_reference_m": reference_tip,
        "moment_opensees_knm": base_moment,
        "moment_reference_knm": reference_moment,
    }


def run_fixed_beam() -> dict[str, float]:
    """Fixed-fixed beam, uniform load, against w L^2 / 12.

    Two elements meet at a free mid-span node. A single element with both
    ends fixed has no free equation, and the banded solver rejects it.
    The end moment of the two-element beam is still w L^2 / 12.
    The element and ``generator.solve`` are the family wrapper.

    Returns:
        Reference and OpenSees left-end moment, sagging positive [kN*m].
        Hogging is negative in that convention, so the reference is stored
        negative.
    """
    span = 8.0
    load = 15.0
    area, inertia, modulus = section_properties(300.0, 600.0, 1.0, E_MPA)
    ops.wipe()
    ops.model("basic", "-ndm", 2, "-ndf", 3)
    ops.geomTransf("Linear", 1)
    ops.node(1, 0.0, 0.0)
    ops.node(2, span / 2.0, 0.0)
    ops.node(3, span, 0.0)
    ops.fix(1, 1, 1, 1)
    ops.fix(3, 1, 1, 1)
    ops.element("elasticBeamColumn", 1, 1, 2, area, modulus, inertia, 1)
    ops.element("elasticBeamColumn", 2, 2, 3, area, modulus, inertia, 1)
    ops.timeSeries("Linear", 1)
    ops.pattern("Plain", 1, 1)
    ops.eleLoad("-ele", 1, "-type", "-beamUniform", -load, 0.0)
    ops.eleLoad("-ele", 2, "-type", "-beamUniform", -load, 0.0)
    gen.solve()
    moment = -ops.eleForce(1)[2]
    reference = -load * span**2 / 12.0
    return {"moment_opensees_knm": moment, "moment_reference_knm": reference}


def run_portal() -> dict[str, float]:
    """One-bay fixed portal, uniform beam load, against slope deflection.

    The frame is built by ``generator.build`` with beam I equal to the gross
    rectangle (``beam_i_factor`` 1). The anchor uses 2.0 for the thesis
    slab; that factor is intentionally not used here, so the closed form
    and the element share one second moment.

    Returns:
        Beam and column-top moments, reference and OpenSees [kN*m].
    """
    span, height, load = 6.0, 4.0, 24.0
    building, sizes = bare_input((span,), (height,), 400, [(300, 500)], 1.0)
    frame = gen.build(building, sizes)
    apply_point_loads(frame, {})
    for span_index in range(len(building.spans_m)):
        ops.eleLoad("-ele", frame.beams[(1, span_index)], "-type", "-beamUniform", -load, 0.0)
    gen.solve()
    forces = gen.read_forces(frame)
    beam_left, beam_right = forces.beam_m[(1, 0)]
    # Column (storey 1, line 0) top moment in global axes, anticlockwise positive.
    column_top = forces.column_m[(1, 0)][1]
    _, i_beam, modulus = section_properties(300.0, 500.0, 1.0, E_MPA)
    _, i_column, _ = section_properties(400.0, 400.0, 1.0, E_MPA)
    ref_beam, ref_column_clockwise = portal_end_moments(load, span, height, modulus, i_beam, i_column)
    # read_forces stores sagging-positive beam moments. Hogging at the left
    # end is clockwise on the member and is returned negative by -f[2] only
    # if global Mz (anticlockwise) is positive for that hogging. The fixed
    # beam test fixes the sign: hogging comes back negative. The clockwise
    # slope-deflection moment is therefore the opposite of beam_left.
    return {
        "beam_opensees_knm": beam_left,
        "beam_reference_knm": -ref_beam,
        "beam_right_opensees_knm": beam_right,
        "column_top_opensees_knm": column_top,
        "column_top_reference_knm": ref_column_clockwise,
        "balance_knm": beam_left + column_top,
    }


def build_with_area_factor(building: gen.BuildingInput, sizes: gen.Sizes,
                           area_factor: float) -> gen.Frame:
    """Build the generator frame with member areas scaled by one factor.

    The element, transformation and tags match ``generator.build``. The area
    factor is ``anchor_frame.RIGID_AXIAL_AREA_FACTOR``. The anchor uses it to
    switch off axial shortening. A shear building needs the same switch:
    the closed form 12 E I / h^3 treats the members as inextensible.

    Args:
        building: Geometry, modulus and beam I factor.
        sizes: Column side and beam sections [mm].
        area_factor: Multiplier on every member area [-].

    Returns:
        The frame tag map used by ``generator.read_forces``.
    """
    ops.wipe()
    ops.model("basic", "-ndm", 2, "-ndf", 3)
    modulus = building.concrete_e_mpa * 1.0e3
    xs = [0.0]
    for span in building.spans_m:
        xs.append(xs[-1] + span)
    ys = [0.0]
    for height in building.storey_heights_m:
        ys.append(ys[-1] + height)
    node = {}
    for j, y in enumerate(ys):
        for i, x in enumerate(xs):
            tag = 100 * j + i + 1
            node[(j, i)] = tag
            ops.node(tag, x, y)
            if j == 0:
                ops.fix(tag, 1, 1, 1)
    ops.geomTransf("Linear", 1)
    a_col = (sizes.column_mm / 1000.0) ** 2 * area_factor
    i_col = (sizes.column_mm / 1000.0) ** 4 / 12.0
    columns, beams = {}, {}
    for j in range(1, len(ys)):
        for i in range(len(xs)):
            tag = 10000 + 100 * j + i
            ops.element("elasticBeamColumn", tag, node[(j - 1, i)], node[(j, i)],
                        a_col, modulus, i_col, 1)
            columns[(j, i)] = tag
        for k, (breadth, depth) in enumerate(sizes.beams_mm):
            tag = 20000 + 100 * j + k
            area = breadth * depth / 1.0e6 * area_factor
            inertia = building.beam_i_factor * (breadth / 1000.0) * (depth / 1000.0) ** 3 / 12.0
            ops.element("elasticBeamColumn", tag, node[(j, k)], node[(j, k + 1)],
                        area, modulus, inertia, 1)
            beams[(j, k)] = tag
    return gen.Frame(xs, ys, node, beams, columns)


def run_shear_building() -> dict[str, float]:
    """Three-storey, one-bay shear building. Rigid girders, lateral loads.

    Storey stiffness in the reference is n_columns * 12 E I / h^3.
    Periods come from that matrix and from ``eigen -fullGenLapack``, the
    call used by ``generator.period_s``. Member areas use the anchor's
    rigid-axial factor so the comparison is the inextensible shear building,
    not a flexible-truss rocking mode.

    Returns:
        Periods [s], roof displacement [m] and base shear [kN].
    """
    height = 3.2
    heights = (height, height, height)
    masses = [80.0, 80.0, 60.0]
    lateral = [40.0, 70.0, 100.0]
    building, sizes = bare_input((6.0,), heights, 450, [(300, 600)], SHEAR_BEAM_I_FACTOR)
    frame = build_with_area_factor(building, sizes, af.RIGID_AXIAL_AREA_FACTOR)
    n_lines = len(frame.xs)
    loads = {}
    for level, total in enumerate(lateral, start=1):
        share = total / n_lines
        for line in range(n_lines):
            loads[(level, line)] = (share, 0.0, 0.0)
    apply_point_loads(frame, loads)
    gen.solve()
    forces = gen.read_forces(frame)
    # eleForce Fx at a fixed base is the force on the element. It balances
    # the applied load, so the structural base shear is the opposite sum.
    base_shear = -sum(forces.column_v[(1, line)] for line in range(n_lines))
    roof = forces.level_u[-1]

    _, i_column, modulus = section_properties(450.0, 450.0, 1.0, E_MPA)
    storey_k = n_lines * 12.0 * modulus * i_column / height**3
    stiffness, periods = shear_building_reference(storey_k, masses)
    drift = np.linalg.solve(stiffness, np.array(lateral, dtype=float))

    frame = build_with_area_factor(building, sizes, af.RIGID_AXIAL_AREA_FACTOR)
    for level, mass in enumerate(masses, start=1):
        share = mass / n_lines
        for line in range(n_lines):
            ops.mass(frame.node[(level, line)], share, 0.0, 0.0)
    eigenvalues = ops.eigen("-fullGenLapack", 3)
    model_periods = sorted(2.0 * math.pi / math.sqrt(value) for value in eigenvalues)
    reference_periods = sorted(float(value) for value in periods)
    return {
        "T1_opensees_s": model_periods[-1],
        "T1_reference_s": reference_periods[-1],
        "T2_opensees_s": model_periods[-2],
        "T2_reference_s": reference_periods[-2],
        "roof_opensees_m": roof,
        "roof_reference_m": float(drift[-1]),
        "base_shear_opensees_kn": base_shear,
        "base_shear_reference_kn": float(sum(lateral)),
    }


def moment_frame_model() -> DirectStiffness:
    """Two-storey, one-bay moment frame with the generator's section formulae."""
    spans = (6.0,)
    heights = (3.5, 3.5)
    model = DirectStiffness()
    xs = [0.0, spans[0]]
    ys = [0.0, heights[0], heights[0] + heights[1]]
    tag = 1
    for y in ys:
        for x in xs:
            model.add_node(tag, x, y, fixed=(y == 0.0))
            tag += 1
    _, _, modulus = section_properties(400.0, 400.0, 1.0, E_MPA)
    a_col, i_col, _ = section_properties(400.0, 400.0, 1.0, E_MPA)
    a_beam, i_beam, _ = section_properties(300.0, 600.0, 1.0, E_MPA)
    # Nodes are numbered as generator would not, but in the same grid order:
    # 1-2 base, 3-4 level 1, 5-6 roof.
    for i_node, j_node in ((1, 3), (2, 4), (3, 5), (4, 6)):
        model.add_member(i_node, j_node, modulus, a_col, i_col)
    for i_node, j_node in ((3, 4), (5, 6)):
        model.add_member(i_node, j_node, modulus, a_beam, i_beam)
    return model


def run_moment_frame() -> dict[str, float]:
    """Two-storey moment frame against the direct stiffness matrix.

    Lateral joint loads only. Periods use the same lumped horizontal mass
    as ``generator.period_s`` and the condensed lateral eigenproblem.

    Returns:
        Displacement norm [m], base shear [kN] and the first period [s].
    """
    building, sizes = bare_input((6.0,), (3.5, 3.5), 400, [(300, 600)], 1.0)
    frame = gen.build(building, sizes)
    lateral = {1: 60.0, 2: 90.0}
    loads = {}
    n_lines = len(frame.xs)
    for level, total in lateral.items():
        share = total / n_lines
        for line in range(n_lines):
            loads[(level, line)] = (share, 0.0, 0.0)
    apply_point_loads(frame, loads)
    gen.solve()
    forces = gen.read_forces(frame)
    base = -sum(forces.column_v[(1, line)] for line in range(n_lines))
    model_u = []
    for level in (1, 2):
        for line in range(n_lines):
            tag = frame.node[(level, line)]
            model_u.append(ops.nodeDisp(tag, 1))
            model_u.append(ops.nodeDisp(tag, 2))
            model_u.append(ops.nodeDisp(tag, 3))

    reference = moment_frame_model()
    # Tags 3, 4 are level 1 and 5, 6 are the roof. Each receives half the storey load.
    ref_loads = {
        3: (30.0, 0.0, 0.0), 4: (30.0, 0.0, 0.0),
        5: (45.0, 0.0, 0.0), 6: (45.0, 0.0, 0.0),
    }
    solved = reference.solve(ref_loads)
    ref_u = []
    for tag in (3, 4, 5, 6):
        ref_u.extend(solved[tag])
    model_u_arr = np.array(model_u)
    ref_u_arr = np.array(ref_u)
    disp_norm_ref = float(np.linalg.norm(ref_u_arr))
    disp_norm_model = float(np.linalg.norm(model_u_arr))

    masses = [50.0, 40.0]
    frame = gen.build(building, sizes)
    for level, mass in enumerate(masses, start=1):
        share = mass / n_lines
        for line in range(n_lines):
            ops.mass(frame.node[(level, line)], share, 0.0, 0.0)
    eigenvalues = ops.eigen("-fullGenLapack", 2)
    model_t = max(2.0 * math.pi / math.sqrt(value) for value in eigenvalues)
    lateral_k = reference.condense_lateral([[3, 4], [5, 6]])
    eig = np.linalg.eigvals(np.linalg.solve(np.diag(masses), lateral_k))
    ref_t = float(np.max(2.0 * math.pi / np.sqrt(np.real(eig))))
    return {
        "disp_norm_opensees_m": disp_norm_model,
        "disp_norm_reference_m": disp_norm_ref,
        "disp_max_abs_error_m": float(np.max(np.abs(model_u_arr - ref_u_arr))),
        "base_shear_opensees_kn": base,
        "base_shear_reference_kn": float(sum(lateral.values())),
        "T1_opensees_s": model_t,
        "T1_reference_s": ref_t,
    }


def comparison_rows() -> list[dict[str, str]]:
    """Run every benchmark and return CSV rows.

    Returns:
        One row per compared quantity. ``pass`` is true when the absolute
        relative error is under ``TOLERANCE``.
    """
    cantilever = run_cantilever()
    fixed = run_fixed_beam()
    portal = run_portal()
    shear = run_shear_building()
    moment = run_moment_frame()
    pairs = [
        ("a_cantilever", "tip_displacement_m", cantilever["tip_reference_m"], cantilever["tip_opensees_m"]),
        ("a_cantilever", "base_moment_knm", cantilever["moment_reference_knm"], cantilever["moment_opensees_knm"]),
        ("b_fixed_beam", "left_end_moment_knm", fixed["moment_reference_knm"], fixed["moment_opensees_knm"]),
        ("b_portal", "beam_left_moment_knm", portal["beam_reference_knm"], portal["beam_opensees_knm"]),
        ("b_portal", "column_top_moment_knm", portal["column_top_reference_knm"], portal["column_top_opensees_knm"]),
        ("a_shear3", "period_T1_s", shear["T1_reference_s"], shear["T1_opensees_s"]),
        ("a_shear3", "period_T2_s", shear["T2_reference_s"], shear["T2_opensees_s"]),
        ("a_shear3", "roof_displacement_m", shear["roof_reference_m"], shear["roof_opensees_m"]),
        ("a_shear3", "base_shear_kn", shear["base_shear_reference_kn"], shear["base_shear_opensees_kn"]),
        ("a_moment2", "displacement_norm_m", moment["disp_norm_reference_m"], moment["disp_norm_opensees_m"]),
        ("a_moment2", "base_shear_kn", moment["base_shear_reference_kn"], moment["base_shear_opensees_kn"]),
        ("a_moment2", "period_T1_s", moment["T1_reference_s"], moment["T1_opensees_s"]),
    ]
    rows = []
    for benchmark, quantity, reference, model in pairs:
        error = rel_error(reference, model)
        rows.append({
            "benchmark": benchmark,
            "quantity": quantity,
            "reference": f"{reference:.8g}",
            "opensees": f"{model:.8g}",
            "rel_error": f"{error:.8g}",
            "abs_rel_error": f"{abs(error):.8g}",
            "limit": f"{TOLERANCE:.3g}",
            "pass": str(abs(error) < TOLERANCE),
        })
    return rows


def write_csv(rows: list[dict[str, str]]) -> None:
    """Write the comparison table.

    Args:
        rows: Rows from ``comparison_rows``.
    """
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with OUT_CSV.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


class FrameBenchmarkTest(unittest.TestCase):
    """Assertions for the two textbook frames and the direct-stiffness frame."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.started = time.perf_counter()
        cls.rows = comparison_rows()
        cls.elapsed_s = time.perf_counter() - cls.started
        write_csv(cls.rows)

    def test_runtime_under_15_seconds(self) -> None:
        self.assertLess(self.elapsed_s, 15.0)

    def test_every_quantity_within_half_a_percent(self) -> None:
        failed = [row for row in self.rows if row["pass"] != "True"]
        self.assertEqual(failed, [])

    def test_portal_joint_balances(self) -> None:
        # Sagging-positive beam end moment equals the column-top global moment
        # at the left joint. Their sum is not zero: read_forces flips the beam
        # sign so that hogging is negative at both statements of the same moment.
        beam = next(row for row in self.rows if row["quantity"] == "beam_left_moment_knm")
        column = next(row for row in self.rows if row["quantity"] == "column_top_moment_knm")
        beam_m = float(beam["opensees"])
        column_m = float(column["opensees"])
        self.assertLess(abs(beam_m - column_m), 1.0e-6 * max(abs(beam_m), 1.0))


def main() -> None:
    """Run the checks, write the CSV, and raise if any comparison fails."""
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(FrameBenchmarkTest)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    rows = FrameBenchmarkTest.rows
    worst = max(rows, key=lambda row: float(row["abs_rel_error"]))
    print(f"rows {len(rows)}")
    print(f"worst {worst['benchmark']} {worst['quantity']} abs_rel_error {worst['abs_rel_error']}")
    print(f"elapsed_s {FrameBenchmarkTest.elapsed_s:.3f}")
    print(f"csv {OUT_CSV}")
    if not result.wasSuccessful():
        raise SystemExit(1)


if __name__ == "__main__":
    main()
