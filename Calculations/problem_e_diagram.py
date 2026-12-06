import os
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

output = os.path.join("Calculations", "Graphs")
os.makedirs(output, exist_ok=True)

fig, ax = plt.subplots(figsize=(13, 7))
ax.set_xlim(0, 13)
ax.set_ylim(0, 7)
ax.axis("off")

def add_box(x, y, w, h, title, description):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.15",
        linewidth=1.5,
        facecolor="white",
        edgecolor="black"
    )
    ax.add_patch(box)
    ax.text(x+w/2, y+h*0.68, title,
            ha="center", va="center", fontsize=11, weight="bold")
    ax.text(x+w/2, y+h*0.32, description,
            ha="center", va="center", fontsize=8, wrap=True)

def arrow(x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle="->", mutation_scale=15, linewidth=1.5
    ))

add_box(0.3, 4.5, 2.2, 1.3, "Farmer",
        "Question about crops,\nirrigation or treatment")
add_box(3.2, 4.5, 2.2, 1.3, "Language model",
        "Understands question\nand prepares guidance")
add_box(6.1, 4.5, 2.4, 1.3, "Verified knowledge",
        "Local crop guidance,\nweather and soil information")
add_box(9.2, 4.5, 2.5, 1.3, "Safety check",
        "Check uncertainty,\nlocation and risk")

arrow(2.5, 5.15, 3.2, 5.15)
arrow(5.4, 5.15, 6.1, 5.15)
arrow(8.5, 5.15, 9.2, 5.15)

add_box(2.0, 1.3, 3.2, 1.4, "Farmer receives guidance",
        "Simple language and\nclear next steps")
add_box(7.8, 1.3, 3.2, 1.4, "Human expert",
        "Escalate uncertain or\nhigh-risk situations")

arrow(10.4, 4.5, 9.4, 2.7)
arrow(9.2, 4.5, 4.0, 2.7)

ax.text(6.5, 6.5, "Safe LLM-Based Agricultural Advisory Workflow",
        ha="center", fontsize=15, weight="bold")
ax.text(6.5, 0.55,
        "Important: AI guidance should not replace qualified local agricultural advice.",
        ha="center", fontsize=10)

plt.tight_layout()
path = os.path.join(output, "Problem-E-Farming-AI-Workflow.png")
plt.savefig(path, dpi=180, bbox_inches="tight")
plt.close()

print("Problem E diagram generated successfully.")
print("Saved:", path)
