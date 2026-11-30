Interactive PyVista sphere
==========================

This example adapts the PyVista sphere notebook into a standalone interactive
scene. Drag to rotate, use the mouse wheel to zoom, and right-drag to pan.
The scene runs in the browser without Binder or a Python server.

.. raw:: html

   <iframe src="../_static/pyvista/sphere.html" title="Interactive PyVista sphere" width="100%" height="500" loading="lazy">
     <a href="../_static/pyvista/sphere.html">Open the interactive sphere</a>
   </iframe>

`Open the sphere in a separate window <../_static/pyvista/sphere.html>`_.

Python code
-----------

.. code-block:: python

   import pyvista as pv

.. literalinclude:: pyvista_scenes.py
   :language: python
   :pyobject: sphere
