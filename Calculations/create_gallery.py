import os
import matplotlib.pyplot as plt
import matplotlib.image as mpimg

folders = [
    os.path.join("Calculations", "Graphs"),
    os.path.join("Calculations", "Problem-D-Graphs")
]

files = []
for folder in folders:
    if os.path.isdir(folder):
        for name in os.listdir(folder):
            if name.lower().endswith(".png"):
                files.append(os.path.join(folder, name))

files.sort()

if not files:
    raise RuntimeError("No PNG graphs found.")

columns = 3
rows = (len(files) + columns - 1) // columns

fig, axes = plt.subplots(rows, columns, figsize=(16, rows * 5))
axes = axes.flatten() if hasattr(axes, "flatten") else [axes]

for ax, path in zip(axes, files):
    img = mpimg.imread(path)
    ax.imshow(img)
    ax.set_title(os.path.basename(path), fontsize=9)
    ax.axis("off")

for ax in axes[len(files):]:
    ax.axis("off")

fig.suptitle("IMLC 2026 — Qualification Round Visual Gallery",
             fontsize=16, weight="bold")
plt.tight_layout()

output = os.path.join("Calculations", "IMLC-All-Graphs-Gallery.png")
plt.savefig(output, dpi=160, bbox_inches="tight")
plt.close()

print("Gallery created:", output)
print("Number of graphs:", len(files))
