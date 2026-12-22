"""Draws pond.png: the pond in cross-section, and how its volume grows with depth."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

from pond import H, a, pond_volume

fig, (left, right) = plt.subplots(1, 2, figsize=(10, 3.8), dpi=160)

R = np.sqrt(a * H)
r = np.linspace(-R, R, 400)
for h, shade in ((3, "#cfe3f5"), (2, "#8dbbe3"), (1, "#3f83c4")):
    inside = r**2 / a <= h
    left.fill_between(r[inside], r[inside]**2 / a, h, color=shade)
    left.text(0, h - 0.12, f"{h} m deep: {pond_volume(h):,.0f} m³", ha="center", va="top", fontsize=9,
              color="white" if h == 1 else "#16324f")
left.plot(r, r**2 / a, color="#7a5230", lw=2.5)
left.set(title="Pond cross-section (height stretched)", xlabel="Distance from centre (m)", ylabel="Height (m)", ylim=(0, 3.2))

h = np.linspace(0, H, 100)
right.plot(h, pond_volume(h), color="#3f83c4", lw=2.5)
right.scatter([1, 2, 3], [pond_volume(x) for x in (1, 2, 3)], color="#16324f", zorder=3)
right.set(title="Volume grows with depth squared", xlabel="Water depth (m)", ylabel="Volume (m³)", xlim=(0, 3.1), ylim=(0, 3000))
right.grid(color="#e5e8ec")
for ax in (left, right):
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    ax.title.set_fontsize(11)
fig.tight_layout()
fig.savefig("pond.png")
