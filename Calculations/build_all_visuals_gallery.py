import os
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
folders = [
    os.path.join(root, "Calculations", "Graphs"),
    os.path.join(root, "Calculations", "Problem-D-Graphs")
]

files = []
for folder in folders:
    if os.path.isdir(folder):
        for name in sorted(os.listdir(folder)):
            if name.lower().endswith(".png"):
                files.append(os.path.join(folder, name))

if not files:
    raise SystemExit("ERROR: No PNG images found.")

cols = 3
rows = math.ceil(len(files) / cols)
fig, axes = plt.subplots(rows, cols, figsize=(18, rows * 5))
axes = list(axes.flat) if hasattr(axes, "flat") else [axes]

for ax, path in zip(axes, files):
    img = mpimg.imread(path)
    ax.imshow(img)
    ax.set_title(os.path.basename(path), fontsize=9)
    ax.axis("off")

for ax in axes[len(files):]:
    ax.axis("off")

fig.suptitle(
    f"IMLC 2026 — Complete Graphs and Diagrams ({len(files)} visuals)",
    fontsize=17, weight="bold"
)
fig.tight_layout(rect=[0, 0, 1, 0.98])

output = os.path.join(root, "Calculations", "IMLC-All-Visuals-Gallery.png")
fig.savefig(output, dpi=120, bbox_inches="tight")
plt.close(fig)

print("Total visuals:", len(files))
print("Gallery:", output)
print("Gallery size:", os.path.getsize(output), "bytes")
