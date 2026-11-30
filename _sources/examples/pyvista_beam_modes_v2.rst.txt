Interactive beam mode shapes (v2)
=================================

Version 2 adds sliders for the length, Young's modulus and density of a
clamped-free beam (20 mm x 20 mm section). The first three mode shapes and
their frequencies are updated live. Displacements are normalised and amplified
for visualisation only.

The browser scene uses the analytical Euler-Bernoulli solution, which matches
:class:`beamsolve.FEM.FEMModel` (e.g. 67.06 Hz for mode 1 at the default
values). Drag to rotate, use the mouse wheel to zoom, and right-drag to pan.

.. raw:: html

   <iframe src="../_static/pyvista/beam_modes_v2.html" title="Interactive beam mode shapes v2" width="100%" height="650" loading="lazy">
     <a href="../_static/pyvista/beam_modes_v2.html">Open the interactive beam modes</a>
   </iframe>

`Open the beam modes in a separate window <../_static/pyvista/beam_modes_v2.html>`_.

Python version
--------------

The FEM-based version with PyVista slider widgets, run locally with
``python examples/pyvista_beam_modes_v2.py``:

.. literalinclude:: ../../../examples/pyvista_beam_modes_v2.py
   :language: python
