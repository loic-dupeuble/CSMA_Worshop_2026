Interactive beam mode shapes
============================

This example adapts the PyVista beam notebook using actual mode shapes computed
by :class:`beamsolve.FEM.FEMModel` for a clamped-free steel beam. The
displacement is normalised and amplified to a maximum of 0.04 m for
visualisation; it is not a physical vibration amplitude.

Select one of the first three modes, then drag to rotate, use the mouse wheel
to zoom, or right-drag to pan. The frequency is shown in the scene. The
precomputed scenes run in the browser without Binder or a Python server; they
do not recompute the model or change the amplification interactively.

.. raw:: html

   <p>
     <a href="../_static/pyvista/beam-mode-1.html" target="beam-mode-view">Mode 1</a> |
     <a href="../_static/pyvista/beam-mode-2.html" target="beam-mode-view">Mode 2</a> |
     <a href="../_static/pyvista/beam-mode-3.html" target="beam-mode-view">Mode 3</a>
   </p>
   <iframe name="beam-mode-view" src="../_static/pyvista/beam-mode-1.html" title="Interactive beam mode shape" width="100%" height="500" loading="lazy">
     <a href="../_static/pyvista/beam-mode-1.html">Open the first mode</a>
   </iframe>

Python code
-----------

.. code-block:: python

   import numpy as np
   import pyvista as pv
   from beamsolve.beam import Beam, rectangular_section
   from beamsolve.FEM import FEMModel

.. literalinclude:: pyvista_scenes.py
   :language: python
   :pyobject: beam_modes
