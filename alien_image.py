import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Ellipse, Circle, Polygon

# Create image
fig, ax = plt.subplots(figsize=(8, 10))

# Dark background
fig.patch.set_facecolor("#050510")
ax.set_facecolor("#050510")

# Alien body
body = Ellipse(
    (0, -2.5),
    width=3,
    height=5,
    color="#2ecc71"
)
ax.add_patch(body)

# Alien head
head = Ellipse(
    (0, 1.5),
    width=5,
    height=6,
    color="#7dff9b"
)
ax.add_patch(head)

# Left eye
left_eye = Ellipse(
    (-1.2, 2),
    width=1.5,
    height=2.3,
    angle=25,
    color="black"
)
ax.add_patch(left_eye)

# Right eye
right_eye = Ellipse(
    (1.2, 2),
    width=1.5,
    height=2.3,
    angle=-25,
    color="black"
)
ax.add_patch(right_eye)

# Eye reflections
ax.add_patch(Circle((-1.4, 2.5), 0.2, color="white"))
ax.add_patch(Circle((1.0, 2.5), 0.2, color="white"))

# Small nose
ax.add_patch(Circle((-0.15, 0.8), 0.07, color="#145a32"))
ax.add_patch(Circle((0.15, 0.8), 0.07, color="#145a32"))

# Mouth
x = np.linspace(-0.5, 0.5, 100)
y = 0.2 - 0.15 * (1 - (x / 0.5) ** 2)

ax.plot(x, y, color="#145a32", linewidth=3)

# Alien arms
left_arm = Polygon(
    [(-1.2, -1.5), (-2.8, -4), (-2.4, -4.2), (-0.8, -2)],
    color="#2ecc71"
)
ax.add_patch(left_arm)

right_arm = Polygon(
    [(1.2, -1.5), (2.8, -4), (2.4, -4.2), (0.8, -2)],
    color="#2ecc71"
)
ax.add_patch(right_arm)

# Random stars
np.random.seed(42)

stars_x = np.random.uniform(-5, 5, 100)
stars_y = np.random.uniform(-5, 6, 100)

ax.scatter(
    stars_x,
    stars_y,
    color="white",
    s=3,
    alpha=0.6
)

# Title
ax.text(
    0, 5.5,
    "PROJECT GENESIS-9",
    color="cyan",
    fontsize=18,
    ha="center",
    fontweight="bold"
)

ax.text(
    0, -5.3,
    "EXTRATERRESTRIAL SPECIMEN X-07",
    color="lime",
    fontsize=12,
    ha="center"
)

# Image settings
ax.set_xlim(-5, 5)
ax.set_ylim(-6, 6)
ax.set_aspect("equal")
ax.axis("off")

# Save image
plt.savefig(
    "alien_specimen.png",
    dpi=300,
    bbox_inches="tight",
    facecolor=fig.get_facecolor()
)

plt.show()