"""Interactive beam mode shapes (v2): sliders for L, E and rho update modes live."""

import numpy as np
import pyvista as pv

from beamsolve.beam import Beam, rectangular_section
from beamsolve.FEM import FEMModel

WIDTH = HEIGHT = 0.02
NE = 40
N_MODES = 3
AMPLITUDE = 0.08  # max displacement relative to the beam length (visualisation only)


def compute_modes(length, young, density):
    """Solve the clamped-free beam and return (x_nodes, shapes, frequencies)."""
    area, inertia = rectangular_section(b=WIDTH, h=HEIGHT)
    beam = Beam(
        L=length, E=young, rho=density, A=area, I=inertia,
        bc_left="clamped", bc_right="free",
    )
    solution = FEMModel(beam=beam, ne=NE).solve_modes(n_modes=N_MODES)
    return solution.x_nodes, solution.Phi, solution.frequencies


def main(off_screen=False):
    state = {"L": 0.5, "E": 210e9, "rho": 7800.0}

    x = np.linspace(0, 1, NE + 1)
    y = np.linspace(-WIDTH / 2, WIDTH / 2, 4)
    z = np.linspace(-HEIGHT / 2, HEIGHT / 2, 4)
    xx, yy, zz = np.meshgrid(x, y, z, indexing="ij")
    base = pv.StructuredGrid(xx, yy, zz).points.copy()
    grids = [pv.StructuredGrid(xx, yy, zz) for _ in range(N_MODES)]

    plotter = pv.Plotter(shape=(N_MODES, 1), off_screen=off_screen, window_size=(1000, 800))
    for i, grid in enumerate(grids):
        plotter.subplot(i, 0)
        plotter.add_mesh(grid, color="lightblue", show_edges=True)
        plotter.add_text("", name=f"title{i}", font_size=10)
        plotter.camera_position = "xz"

    def refresh():
        length = state["L"]
        x_nodes, phi, freqs = compute_modes(length, state["E"], state["rho"])
        for i, grid in enumerate(grids):
            points = base.copy()
            points[:, 0] *= length
            shape = phi[:, i] / np.max(np.abs(phi[:, i]))
            points[:, 2] += AMPLITUDE * length * np.interp(points[:, 0], x_nodes, shape)
            grid.points = points
            plotter.subplot(i, 0)
            plotter.add_text(f"Mode {i + 1}: {freqs[i]:.2f} Hz", name=f"title{i}", font_size=10)
            plotter.camera.focal_point = (length / 2, 0, 0)
            plotter.camera.position = (length / 2, -3 * length, 0)
            plotter.camera.up = (0, 0, 1)
            plotter.reset_camera()

    def setter(key, scale=1.0):
        def callback(value):
            state[key] = value * scale
            refresh()
        return callback

    def add_slider(row, callback, rng, value, title):
        plotter.subplot(0, 0)
        y0 = 0.9 - 0.08 * row
        plotter.add_slider_widget(
            callback, rng=rng, value=value, title=title,
            pointa=(0.02, y0), pointb=(0.3, y0), style="modern", title_height=0.02,
            interaction_event="always",
        )

    add_slider(0, setter("L"), [0.2, 1.0], state["L"], "Length (m)")
    add_slider(1, setter("E", 1e9), [50, 400], state["E"] / 1e9, "Young modulus (GPa)")
    add_slider(2, setter("rho"), [1000, 10000], state["rho"], "Density (kg/m3)")
    refresh()
    return plotter


if __name__ == "__main__":
    main().show()
