import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon

output = os.path.join("Calculations", "Graphs")
os.makedirs(output, exist_ok=True)

fig, ax = plt.subplots(figsize=(12, 9))
ax.set_xlim(0, 12)
ax.set_ylim(0, 10)
ax.axis("off")

def box(x, y, w, h, text, fontsize=10):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.12",
        facecolor="white", edgecolor="black", linewidth=1.5
    )
    ax.add_patch(patch)
    ax.text(x+w/2, y+h/2, text,
            ha="center", va="center", fontsize=fontsize)

def arrow(start, end, label=None, label_pos=None):
    ax.annotate(
        "", xy=end, xytext=start,
        arrowprops=dict(arrowstyle="->", linewidth=1.5)
    )
    if label and label_pos:
        ax.text(*label_pos, label, fontsize=9,
                ha="center", va="center")

ax.text(6, 9.5, "Greenhouse Decision Tree",
        ha="center", fontsize=16, weight="bold")

box(4.2, 8.0, 3.6, 0.8, "Temperature > 28°C?")
box(0.4, 6.3, 2.5, 0.8, "OPEN")
box(4.2, 6.3, 3.6, 0.8, "Humidity > 70%?")
box(8.9, 6.3, 2.5, 0.8, "OPEN")
box(4.2, 4.5, 3.6, 0.8, "CO₂ > 1250 ppm?")
box(2.0, 2.7, 2.5, 0.8, "KEEP CLOSED")
box(7.5, 2.7, 2.5, 0.8, "OPEN")

arrow((4.2, 8.3), (2.9, 6.7), "Yes", (3.2, 7.65))
arrow((6, 8.0), (6, 7.1), "No", (6.3, 7.55))
arrow((7.8, 6.7), (8.9, 6.7), "Yes", (8.35, 6.95))
arrow((6, 6.3), (6, 5.3), "No", (6.3, 5.8))
arrow((4.2, 4.9), (3.5, 3.5), "No", (3.65, 4.35))
arrow((7.8, 4.9), (8.5, 3.5), "Yes", (8.25, 4.35))

ax.text(6, 1.5,
        "This rule fits the six supplied training examples.\n"
        "It is not a validated real-world greenhouse safety controller.",
        ha="center", fontsize=9)

plt.tight_layout()
path = os.path.join(output, "Problem-B-Greenhouse-Decision-Tree.png")
plt.savefig(path, dpi=180, bbox_inches="tight")
plt.close()

print("Problem B decision tree generated.")
print("Saved:", path)
