"""Interactive PyVista sphere (v2): a slider changes the radius live."""

import pyvista as pv

THETA_RES = PHI_RES = 40


def sphere_points(radius):
    """Return the points of a sphere with the given radius."""
    return pv.Sphere(
        radius=radius, theta_resolution=THETA_RES, phi_resolution=PHI_RES
    ).points


def main(off_screen=False):
    mesh = pv.Sphere(radius=1.0, theta_resolution=THETA_RES, phi_resolution=PHI_RES)
    plotter = pv.Plotter(off_screen=off_screen)
    plotter.add_mesh(mesh, color="lightblue", show_edges=True, smooth_shading=True)
    plotter.show_bounds(bounds=(-2, 2, -2, 2, -2, 2), grid="back")

    def update_radius(radius):
        mesh.points = sphere_points(radius)

    plotter.add_slider_widget(
        update_radius, rng=[0.2, 2.0], value=1.0, title="Radius", pointa=(0.25, 0.08),
        pointb=(0.75, 0.08),
        interaction_event="always",
    )
    return plotter


if __name__ == "__main__":
    main().show()
