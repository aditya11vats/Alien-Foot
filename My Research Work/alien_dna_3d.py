import numpy as np
import matplotlib.pyplot as plt

# Fictional alien DNA: Project GENESIS-9

# Generate helix coordinates
t = np.linspace(0, 8 * np.pi, 600)

radius = 2
height = np.linspace(0, 12, len(t))

# Three fictional DNA strands
colors = ["cyan", "magenta", "gold"]
names = [
    "Genetic Instructions",
    "Repair System",
    "Ancestral Memory"
]

fig = plt.figure(figsize=(9, 11))
ax = fig.add_subplot(111, projection="3d")

# Draw the three helices
for i in range(3):
    phase = i * 2 * np.pi / 3

    x = radius * np.cos(t + phase)
    y = radius * np.sin(t + phase)

    ax.plot(
        x, y, height,
        color=colors[i],
        linewidth=3,
        label=names[i]
    )

# Add fictional molecular connections
for j in range(0, len(t), 20):
    points = []

    for i in range(3):
        phase = i * 2 * np.pi / 3

        x = radius * np.cos(t[j] + phase)
        y = radius * np.sin(t[j] + phase)
        z = height[j]

        points.append((x, y, z))

    # Connect the three strands
    for k in range(3):
        p1 = points[k]
        p2 = points[(k + 1) % 3]

        ax.plot(
            [p1[0], p2[0]],
            [p1[1], p2[1]],
            [p1[2], p2[2]],
            color="lime",
            alpha=0.5,
            linewidth=1.5
        )

# Set labels and title
ax.set_title(
    "PROJECT GENESIS-9\n"
    "Fictional Alien Memory DNA",
    fontsize=16
)

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Molecular Axis")

ax.legend()

# Save image
plt.savefig(
    "alien_dna_3d.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()