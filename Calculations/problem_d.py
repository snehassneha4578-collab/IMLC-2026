import os
import numpy as np
import matplotlib.pyplot as plt

output = os.path.join("Calculations", "Problem-D-Graphs")
os.makedirs(output, exist_ok=True)

# Illustrative values for graphing
r = 2.0
betas = [0.25, 0.5, 1.0, 2.0, 4.0]
t = np.linspace(0, 8, 500)

# Graph 1: Loss curves for different beta values
plt.figure()
for beta in betas:
    loss = -r*t + beta*t**2
    plt.plot(t, loss, label=f"beta = {beta}")
plt.xlabel("t")
plt.ylabel("L(t)")
plt.title("Problem D: Loss curves for different beta values")
plt.axhline(0, linewidth=0.8)
plt.legend()
plt.grid(True)
plt.savefig(os.path.join(output, "01_loss_curves.png"), dpi=160)
plt.close()

# Graph 2: Optimal t* against beta
beta_range = np.linspace(0.1, 4, 400)
t_star = r / (2*beta_range)

plt.figure()
plt.plot(beta_range, t_star)
plt.xlabel("beta")
plt.ylabel("Optimal t*")
plt.title("Problem D: Optimal t* versus beta")
plt.grid(True)
plt.savefig(os.path.join(output, "02_optimal_t.png"), dpi=160)
plt.close()

# Graph 3: Minimum loss against beta
minimum_loss = -(r**2) / (4*beta_range)

plt.figure()
plt.plot(beta_range, minimum_loss)
plt.xlabel("beta")
plt.ylabel("Minimum loss")
plt.title("Problem D: Minimum loss versus beta")
plt.grid(True)
plt.savefig(os.path.join(output, "03_minimum_loss.png"), dpi=160)
plt.close()

# Graph 4: Verify the guarantee t* <= T
r_max = 4.0
T = 2.0
threshold = r_max / (2*T)
guarantee_t = r_max / (2*beta_range)

plt.figure()
plt.plot(beta_range, guarantee_t, label="t* for r = r_max")
plt.axhline(T, linestyle="--", label="Required limit T")
plt.axvline(threshold, linestyle=":", label=f"Threshold beta = {threshold}")
plt.xlabel("beta")
plt.ylabel("Optimal t*")
plt.title("Problem D: Guarantee condition")
plt.legend()
plt.grid(True)
plt.savefig(os.path.join(output, "04_guarantee_condition.png"), dpi=160)
plt.close()

# Numerical verification
print("PROBLEM D — NUMERICAL VERIFICATION")
print("r =", r)
for beta in betas:
    optimum = r / (2*beta)
    minimum = -(r**2) / (4*beta)
    print(f"beta={beta:>4}: t*={optimum:.4f}, L(t*)={minimum:.4f}")

print("\nGuarantee check:")
print("r_max =", r_max, "| T =", T)
print("Required beta >=", threshold)
print("All four graphs saved in:", output)
