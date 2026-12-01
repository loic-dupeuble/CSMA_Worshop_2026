"""Tests for the interactive examples shown on the documentation website."""

import math
import re
import sys
from pathlib import Path

import numpy as np
import pytest

pv = pytest.importorskip("pyvista")

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs" / "source"
STATIC = DOCS / "_static" / "pyvista"
sys.path.insert(0, str(ROOT / "examples"))

import pyvista_beam_modes_v2 as beam_v2  # noqa: E402
import pyvista_sphere_v2 as sphere_v2  # noqa: E402

pv.OFF_SCREEN = True


def fire(plotter, index, value):
    """Move a slider widget and trigger its live callback."""
    widget = plotter.widgets.slider_widgets[index]
    widget.GetRepresentation().SetValue(value)
    widget.InvokeEvent("InteractionEvent")


def dataset_points(renderer):
    for actor in renderer.actors.values():
        dataset = getattr(getattr(actor, "mapper", None), "dataset", None)
        if dataset is not None and dataset.n_points > 50:
            return dataset.points


def title(renderer):
    actor = next(a for n, a in renderer.actors.items() if "title" in n)
    return actor.GetText(2)


def test_sphere_slider_changes_radius():
    plotter = sphere_v2.main(off_screen=True)
    try:
        assert len(plotter.widgets.slider_widgets) == 1
        for radius in (0.5, 2.0):
            fire(plotter, 0, radius)
            points = dataset_points(plotter.renderer)
            assert np.linalg.norm(points, axis=1) == pytest.approx(radius)
    finally:
        plotter.close()


def test_beam_modes_default_frequencies_match_fem():
    _, _, freqs = beam_v2.compute_modes(0.5, 210e9, 7800.0)
    assert freqs == pytest.approx([67.06, 420.23, 1176.65], abs=0.01)


@pytest.mark.parametrize(
    "length, young, density",
    [(0.5, 210e9, 7800.0), (1.0, 100e9, 4000.0), (0.3, 70e9, 2700.0)],
)
def test_beam_fem_matches_analytical_formula(length, young, density):
    """The browser scene uses Euler-Bernoulli; it must agree with the FEM."""
    _, _, freqs = beam_v2.compute_modes(length, young, density)
    area = beam_v2.WIDTH * beam_v2.HEIGHT
    inertia = beam_v2.WIDTH * beam_v2.HEIGHT**3 / 12
    roots = [1.8751040687, 4.6940911330, 7.8547574382]
    expected = [
        b**2 / (2 * math.pi * length**2) * math.sqrt(young * inertia / (density * area))
        for b in roots
    ]
    assert freqs == pytest.approx(expected, rel=2e-3)


def test_beam_sliders_update_geometry_and_frequencies():
    plotter = beam_v2.main(off_screen=True)
    try:
        assert len(plotter.widgets.slider_widgets) == 3
        titles = lambda: [title(r) for r in plotter.renderers]  # noqa: E731
        assert titles()[0].startswith("Mode 1: 67.06 Hz")

        fire(plotter, 0, 1.0)  # length
        assert titles()[0].startswith("Mode 1: 16.76 Hz")
        for renderer in plotter.renderers:
            assert dataset_points(renderer)[:, 0].max() == pytest.approx(1.0)

        fire(plotter, 1, 100.0)  # Young modulus in GPa
        assert titles()[0].startswith("Mode 1: 11.57 Hz")

        fire(plotter, 2, 4000.0)  # density
        assert titles()[0].startswith("Mode 1: 16.15 Hz")
    finally:
        plotter.close()


def test_v1_scenes_build():
    sys.path.insert(0, str(DOCS / "examples"))
    import pyvista_scenes

    plotter = pyvista_scenes.sphere()
    plotter.close()
    freqs = [f for _, f in pyvista_scenes.beam_modes()]
    assert freqs == pytest.approx([67.06, 420.23, 1176.65], abs=0.01)


# Static HTML pages embedded by the documentation

@pytest.mark.parametrize(
    "page, ids",
    [
        ("sphere_v2.html", ["r", "rv"]),
        ("beam_modes_v2.html", ["L", "E", "rho", "info"]),
    ],
)
def test_html_scenes_have_controls(page, ids):
    html = (STATIC / page).read_text(encoding="utf-8")
    for element_id in ids:
        assert f'id="{element_id}"' in html
    assert 'addEventListener("input"' in html
    assert "common_v2.css" in html and (STATIC / "common_v2.css").exists()


def test_html_beam_constants_match_python_example():
    html = (STATIC / "beam_modes_v2.html").read_text(encoding="utf-8")
    width = float(re.search(r"const W=([\d.]+)", html).group(1))
    height = float(re.search(r"H=([\d.]+)", html).group(1))
    assert (width, height) == (beam_v2.WIDTH, beam_v2.HEIGHT)
    for default, name in [("0.5", "L"), ("210", "E"), ("7800", "rho")]:
        assert re.search(rf'id="{name}"[^>]*value="{default}"', html)


@pytest.mark.parametrize("rst", sorted((DOCS / "examples").glob("pyvista_*.rst")))
def test_rst_pages_reference_existing_files(rst):
    text = rst.read_text(encoding="utf-8")
    for src in re.findall(r'src="\.\./_static/pyvista/([^"]+)"', text):
        assert (STATIC / src).exists() or "v2" not in src, src
    for include in re.findall(r"literalinclude:: (\S+)", text):
        assert (rst.parent / include).exists(), include


def test_examples_toctree_lists_v2_pages():
    index = (DOCS / "examples.rst").read_text(encoding="utf-8")
    for name in ("pyvista_sphere_v2", "pyvista_beam_modes_v2"):
        assert f"examples/{name}" in index
        assert (DOCS / "examples" / f"{name}.rst").exists()

def test_echec_volontaire():
    assert 1 == 2