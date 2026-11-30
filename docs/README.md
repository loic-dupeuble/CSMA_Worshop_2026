# CSMA_Worshop_2026

## Building the documentation

From the repository root, install the project and documentation dependencies,
then build the HTML documentation:

```sh
python -m pip install -e .
python -m pip install -r docs/requirements.txt
make -C docs html
```

The build exports the PyVista examples as standalone HTML scenes in
`docs/build/html/_static/pyvista/`. A working VTK OpenGL backend (such as
EGL or OSMesa on a headless Linux machine) is needed during the build. The
published scenes require WebGL in the browser, but no running Python server.
