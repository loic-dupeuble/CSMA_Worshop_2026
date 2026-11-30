Test de Thebe
=============

Cette page vérifie la connexion entre Sphinx, Thebe et Binder.

.. thebe-button::

Premier test Python
-------------------

.. code-block:: python
   :class: thebe

   print("Bonjour depuis Binder !")

Deuxième test
-------------

.. code-block:: python
   :class: thebe

   import numpy as np

   x = np.linspace(0, 10, 100)

   print("Nombre de points :", len(x))
   print("Moyenne :", np.mean(x))