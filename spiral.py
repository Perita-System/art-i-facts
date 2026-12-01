"""
Golden spiral galaxy
====================

Generative artwork built from elementary linear algebra.

A unit circle is deformed into an ellipse by a diagonal matrix, then
repeatedly scaled by powers of the golden ratio and rotated by a fixed
angle. Each transformed ellipse is filled with a translucent colour, and
the overlapping layers produce a spiral, galaxy-like pattern.

Author: Ángel Salazar Herrero
"""

import numpy as np
import matplotlib.pyplot as plt

# --- Figure setup -----------------------------------------------------------
fig, ax = plt.subplots()
fig.patch.set_facecolor('k')
ax.set_facecolor('k')

# --- Base shape: a unit circle sampled at 1001 points -----------------------
t = np.linspace(-np.pi, np.pi, 1001)
xy = np.vstack((np.cos(t), np.sin(t))).T          # shape (1001, 2)

# Deform the circle into an ellipse (diagonal matrix: x halved)
C = np.array([[0.5, 0.0],
              [0.0, 1.0]])
xy = xy @ C

# --- Parameters -------------------------------------------------------------
frames = 60                         # number of ellipses
phi = (1 + np.sqrt(5)) / 2          # golden ratio
rotation = np.pi / 40               # rotation step (radians)

# --- Build the sequence of transformed ellipses -----------------------------
galaxy = []
for i in range(frames):
    # Uniform scaling by a power of the golden ratio
    scale = phi ** (i * 0.12)
    S = np.array([[scale, 0.0],
                  [0.0, scale]])

    # Rotation by a growing angle
    theta = i * rotation
    R = np.array([[np.cos(theta), -np.sin(theta)],
                  [np.sin(theta),  np.cos(theta)]])

    # Compose the transformations (row vectors: scale first, then rotate)
    galaxy.append(xy @ S @ R)

# Draw the largest ellipses first, so the small ones stay visible on top
galaxy.reverse()

# --- Render -----------------------------------------------------------------
for i, ellipse in enumerate(galaxy):
    c = i / (frames - 1)            # colour ramp from black to magenta
    ax.fill(ellipse[:, 0], ellipse[:, 1],
            color=(c, 0, c), alpha=0.2, edgecolor='none')

ax.axis('off')
ax.set_aspect('equal')
plt.savefig('spiral.png', dpi=300, bbox_inches='tight', pad_inches=0)
plt.show()
