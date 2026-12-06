import os
import matplotlib.pyplot as plt

output = os.path.join("Calculations", "Graphs")
os.makedirs(output, exist_ok=True)

# Given problem data
x = [0, 1, 2, 3]
actual = [1, 3.2, 4.8, 7]

m1 = [1, 3.2, 4.8, 7]
m2 = [1, 3, 5, 7]

# Graph 1: Predictions compared with actual data
plt.figure(figsize=(9, 6))
plt.plot(x, actual, "o-", label="Actual values")
plt.plot(x, m1, "s--", label="Model M1")
plt.plot(x, m2, "^--", label="Model M2")

plt.xlabel("Input x")
plt.ylabel("Output y")
plt.title("Problem C: Actual Values vs Model Predictions")
plt.xticks(x)
plt.grid(True, alpha=0.3)
plt.legend()
plt.tight_layout()

path1 = os.path.join(output, "Problem-C-Prediction-Comparison.png")
plt.savefig(path1, dpi=180, bbox_inches="tight")
plt.close()

# Graph 2: Regularized score comparison
models = ["M1", "M2"]
scores = [9.26, 4.08]

plt.figure(figsize=(8, 6))
bars = plt.bar(models, scores, edgecolor="black")

plt.ylabel("Regularized score")
plt.title("Problem C: Regularized Model Score Comparison")
plt.grid(axis="y", alpha=0.3)

for bar, score in zip(bars, scores):
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height() + 0.15,
        f"{score:.2f}",
        ha="center",
        fontsize=11
    )

plt.tight_layout()

path2 = os.path.join(output, "Problem-C-Regularized-Score.png")
plt.savefig(path2, dpi=180, bbox_inches="tight")
plt.close()

print("Problem C graphs generated successfully.")
print("Saved:", path1)
print("Saved:", path2)
