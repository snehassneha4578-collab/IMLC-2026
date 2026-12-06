import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

OUT = os.path.join(os.path.dirname(__file__), "Graphs")
os.makedirs(OUT, exist_ok=True)

def box(ax, x, y, w, h, text):
    p = FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.04",
                       facecolor="white",edgecolor="black",linewidth=1.5)
    ax.add_patch(p)
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",fontsize=9)

def arrow(ax, a, b):
    ax.add_patch(FancyArrowPatch(a,b,arrowstyle="->",
                                mutation_scale=14,linewidth=1.4))

# 1. Problem A — ML feedback and retraining loop
fig, ax = plt.subplots(figsize=(10,5))
ax.set_xlim(0,10); ax.set_ylim(0,5); ax.axis("off")
box(ax,0.3,2,1.7,1,"New labelled\nrecordings")
box(ax,2.5,2,1.7,1,"Training /\nretraining")
box(ax,4.8,2,1.7,1,"Model")
box(ax,7.1,2,1.7,1,"Predictions")
for x in [2.0,4.2,6.5]:
    arrow(ax,(x,2.5),(x+0.5,2.5))
box(ax,4.8,0.2,1.7,0.8,"Evaluation")
arrow(ax,(7.9,2),(6.2,1))
arrow(ax,(4.8,0.6),(1.1,2))
ax.text(5,4.2,"ML FEEDBACK AND RETRAINING LOOP",
        ha="center",fontsize=14,weight="bold")
ax.text(5,0.05,"Evaluation results guide improvements using labelled data",
        ha="center",fontsize=9)
fig.savefig(os.path.join(OUT,"Problem-A-Feedback-Retraining-Loop.png"),
            dpi=180,bbox_inches="tight")
plt.close(fig)

# 2. Problem B — Sensor input and greenhouse decision diagram
fig, ax = plt.subplots(figsize=(9,5))
ax.axis("off"); ax.set_xlim(0,10); ax.set_ylim(0,6)
ax.text(5,5.6,"GREENHOUSE SENSOR DECISION FLOW",
        ha="center",fontsize=14,weight="bold")
box(ax,3.5,4.2,3,0.8,"Read temperature, humidity,\nand CO2")
box(ax,3.5,2.8,3,0.8,"Temperature > 28°C?")
box(ax,0.5,1.1,2.5,0.9,"OPEN")
box(ax,3.75,1.1,2.5,0.9,"Humidity > 70%?")
box(ax,7,1.1,2.5,0.9,"CO2 > 1250 ppm?")
arrow(ax,(5,4.2),(5,3.6))
arrow(ax,(3.5,3.2),(1.75,2))
arrow(ax,(5,2.8),(5,2))
arrow(ax,(6.25,1.55),(7,1.55))
ax.text(2.2,2.35,"YES",ha="center")
ax.text(5.3,2.25,"NO",ha="center")
ax.text(8.25,0.55,"YES: OPEN\nNO: KEEP CLOSED",
        ha="center",fontsize=9)
ax.text(5,0.15,"Illustrative rule based on the six supplied observations",
        ha="center",fontsize=8)
fig.savefig(os.path.join(OUT,"Problem-B-Sensor-Decision-Flow.png"),
            dpi=180,bbox_inches="tight")
plt.close(fig)

# 3. Problem C — Residual error comparison
x = [0,1,2,3]
y = [1,3.2,4.8,7]
m1 = [1,3.2,4.8,7]
m2 = [1,3,5,7]
r1 = [a-b for a,b in zip(y,m1)]
r2 = [a-b for a,b in zip(y,m2)]
fig, ax = plt.subplots(figsize=(8,5))
ax.axhline(0,linewidth=1)
ax.plot(x,r1,"o-",label="Model M1 residuals")
ax.plot(x,r2,"s--",label="Model M2 residuals")
ax.set(title="PROBLEM C — RESIDUAL ERROR COMPARISON",
       xlabel="Input x",ylabel="Residual (actual - predicted)")
ax.set_xticks(x); ax.grid(True,alpha=.3); ax.legend()
fig.savefig(os.path.join(OUT,"Problem-C-Residual-Error-Plot.png"),
            dpi=180,bbox_inches="tight")
plt.close(fig)

# 4. Problem D — Sensitivity of optimal t to beta
import numpy as np
beta = np.linspace(0.1,4,200)
r = 2
tstar = r/(2*beta)
fig, ax = plt.subplots(figsize=(8,5))
ax.plot(beta,tstar,label="t* = r / (2 beta)")
ax.set(title="PROBLEM D — OPTIMAL t* VS REGULARIZATION beta",
       xlabel="Regularization parameter beta",ylabel="Optimal t*")
ax.grid(True,alpha=.3); ax.legend()
fig.savefig(os.path.join(OUT,"Problem-D-Optimal-t-Sensitivity.png"),
            dpi=180,bbox_inches="tight")
plt.close(fig)

# 5. Problem E — Farming AI opportunities and risks
fig, ax = plt.subplots(figsize=(10,5))
ax.axis("off"); ax.set_xlim(0,10); ax.set_ylim(0,6)
ax.text(5,5.5,"AI FARMING ADVICE: OPPORTUNITIES AND RISKS",
        ha="center",fontsize=13,weight="bold")
box(ax,0.5,3.7,4,1.1,
    "OPPORTUNITIES\nLocal-language help\nCrop and irrigation information\nDecision support")
box(ax,5.5,3.7,4,1.1,
    "RISKS\nIncorrect / hallucinated advice\nLocal context mismatch\nConnectivity and access gaps")
box(ax,2.8,1.2,4.4,1.1,
    "SAFEGUARDS\nVerified local sources • Context checks\nUncertainty warnings • Expert referral")
arrow(ax,(2.5,3.7),(4,2.3))
arrow(ax,(7.5,3.7),(6,2.3))
fig.savefig(os.path.join(OUT,"Problem-E-Farming-AI-Opportunities-Risks.png"),
            dpi=180,bbox_inches="tight")
plt.close(fig)

print("Generated files:")
for name in sorted(os.listdir(OUT)):
    if name.endswith(".png"):
        print(name, "-", os.path.getsize(os.path.join(OUT,name)), "bytes")
print("ADDITIONAL VISUAL GENERATION COMPLETE")
