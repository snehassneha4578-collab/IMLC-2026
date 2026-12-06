import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

output = os.path.join("Calculations", "Graphs")
os.makedirs(output, exist_ok=True)

fig, ax = plt.subplots(figsize=(14, 7))
ax.set_xlim(0, 14)
ax.set_ylim(0, 7)
ax.axis("off")

stages = [
    ("1. Data collection", "Gather labelled\nsound recordings"),
    ("2. Training", "Learn patterns and\nadjust parameters"),
    ("3. Evaluation", "Test using unseen\nrecordings"),
    ("4. Deployment", "Install the model\nin the school"),
    ("5. Inference", "Predict whether a\nnew sound is an alarm")
]

positions = [0.3, 3.05, 5.8, 8.55, 11.3]

for x, (title, desc) in zip(positions, stages):
    box = FancyBboxPatch(
        (x, 3.8), 2.2, 1.4,
        boxstyle="round,pad=0.12",
        facecolor="white", edgecolor="black", linewidth=1.5
    )
    ax.add_patch(box)
    ax.text(x+1.1, 4.75, title, ha="center",
            va="center", fontsize=10, weight="bold")
    ax.text(x+1.1, 4.25, desc, ha="center",
            va="center", fontsize=9)

for i in range(4):
    ax.add_patch(FancyArrowPatch(
        (positions[i]+2.2, 4.5),
        (positions[i+1], 4.5),
        arrowstyle="->", mutation_scale=15, linewidth=1.5
    ))

# Feedback and retraining
feedback = FancyBboxPatch(
    (4.2, 0.8), 5.6, 1.35,
    boxstyle="round,pad=0.12",
    facecolor="white", edgecolor="black", linewidth=1.5
)
ax.add_patch(feedback)
ax.text(7, 1.75, "6. Feedback and retraining",
        ha="center", va="center", fontsize=11, weight="bold")
ax.text(7, 1.25,
        "Label newly recorded sounds and update the model",
        ha="center", va="center", fontsize=9)

# Feedback from inference to new training
ax.add_patch(FancyArrowPatch(
    (12.4, 3.8), (9.7, 2.15),
    connectionstyle="arc3,rad=-0.2",
    arrowstyle="->", mutation_scale=15, linewidth=1.5
))
ax.add_patch(FancyArrowPatch(
    (4.2, 1.45), (4.15, 3.8),
    connectionstyle="arc3,rad=-0.25",
    arrowstyle="->", mutation_scale=15, linewidth=1.5
))

ax.text(7, 6.2, "Machine Learning Lifecycle",
        ha="center", fontsize=16, weight="bold")
ax.text(7, 0.25,
        "Feedback allows the model to learn from newly labelled examples.",
        ha="center", fontsize=9)

plt.tight_layout()
path = os.path.join(output, "Problem-A-ML-Lifecycle.png")
plt.savefig(path, dpi=180, bbox_inches="tight")
plt.close()

print("Problem A lifecycle diagram generated.")
print("Saved:", path)
