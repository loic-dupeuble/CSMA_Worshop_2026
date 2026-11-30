"""Generate standalone PyVista scenes for the documentation."""

from html import escape
from itertools import chain

import numpy as np
import pyvista as pv

from beamsolve.beam import Beam, rectangular_section
from beamsolve.FEM import FEMModel


def sphere():
    """Create the sphere used in the PyVista example."""
    plotter = pv.Plotter(off_screen=True)
    mesh = pv.Sphere(radius=1.0, theta_resolution=40, phi_resolution=40)
    plotter.add_mesh(mesh, color="lightblue", show_edges=True, smooth_shading=True)
    return plotter


def beam_modes():
    """Create three FEM mode shapes for a clamped-free beam."""
    length, width, height = 0.5, 0.02, 0.02
    area, inertia = rectangular_section(b=width, h=height)
    beam = Beam(
        L=length, E=210e9, rho=7800, A=area, I=inertia,
        bc_left="clamped", bc_right="free",
    )
    solution = FEMModel(beam=beam, ne=40).solve_modes(n_modes=3)

    x = np.linspace(0, length, 41)
    y = np.linspace(-width / 2, width / 2, 4)
    z = np.linspace(-height / 2, height / 2, 4)
    xx, yy, zz = np.meshgrid(x, y, z, indexing="ij")
    grid = pv.StructuredGrid(xx, yy, zz)

    for mode in range(3):
        deformed = grid.copy(deep=True)
        points = deformed.points.copy()
        displacement = np.interp(points[:, 0], solution.x_nodes, solution.Phi[:, mode])
        points[:, 2] += 0.04 * displacement
        deformed.points = points

        plotter = pv.Plotter(off_screen=True)
        plotter.add_mesh(deformed, color="lightblue", show_edges=True)
        yield plotter, solution.frequencies[mode]


def export_scenes(output_dir):
    """Write self-contained HTML scenes for the static documentation."""
    output_dir.mkdir(parents=True, exist_ok=True)
    plots = chain(
        [("sphere", "PyVista sphere", sphere())],
        ((f"beam-mode-{i}", f"Mode {i} - {frequency:.2f} Hz", plotter)
         for i, (plotter, frequency) in enumerate(beam_modes(), 1)),
    )
    for name, title, plotter in plots:
        try:
            path = output_dir / f"{name}.html"
            plotter.trame.export_html(path)
            content = path.read_text(encoding="utf-8")
            if "<body>" not in content or "</body>" not in content:
                raise ValueError(f"PyVista export has no body tag: {path}")
            label = (
                '<div style="position:absolute;top:1em;left:1em;z-index:1;'
                'pointer-events:none;color:#111;background:#fff;padding:0.25em">'
                f'{escape(title)}</div>'
            )
            content = content.replace(
                "<body>", '<body>\n<div class="content" style="width:100%;height:100%"></div>',
                1,
            )
            path.write_text(content.replace("</body>", label + "\n</body>", 1), encoding="utf-8")
        finally:
            plotter.close()
