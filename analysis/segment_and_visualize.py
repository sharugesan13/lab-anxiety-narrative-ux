import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv("data/patient_comprehension_study.csv")

# 1. Segment analysis across Health Literacy Tiers (Equity Audit)
order = ["Low", "Moderate", "High"]
seg = (
    df.groupby(["health_literacy_tier", "report_variant"])
    .agg(
        patients=("patient_id", "count"),
        mean_anxiety=("anxiety_score_1_to_10", "mean"),
        comprehension_pct=("comprehension_pass", lambda x: x.mean() * 100),
        escalation_pct=("unnecessary_escalation_24h", lambda x: x.mean() * 100),
    )
    .reindex(order, level=0)
    .round(2)
)

with open("analysis/literacy_equity_breakdown.md", "w") as f:
    f.write("# Health Literacy Equity Breakdown\n\n")
    f.write(seg.to_string())
    f.write("\n")

print(seg)

# 2. Chart 1: Anxiety Score by Health Literacy Tier
plt.style.use("seaborn-v0_8-whitegrid")
fig, ax = plt.subplots(figsize=(8, 4.8), dpi=200)

x = np.arange(len(order))
width = 0.35

std_vals = [seg.loc[(tier, "Standard_Clinical"), "mean_anxiety"] for tier in order]
nar_vals = [seg.loc[(tier, "Narrative_Framed"), "mean_anxiety"] for tier in order]

bars1 = ax.bar(x - width/2, std_vals, width, label="Standard Clinical Report", color="#C0392B")
bars2 = ax.bar(x + width/2, nar_vals, width, label="Narrative-Framed Summary", color="#1F618D")

ax.set_title("Patient Anxiety Score by Health Literacy Tier (Lower is Better)", fontsize=12, fontweight="bold", pad=12)
ax.set_ylabel("Mean Anxiety Score (1-10 Scale)", fontsize=10)
ax.set_xticks(x)
ax.set_xticklabels(["Low Literacy", "Moderate Literacy", "High Literacy"], fontsize=10)
ax.set_ylim(0, 10.5)
ax.legend(frameon=True)

for bar in bars1:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2, f"{bar.get_height():.1f}", ha="center", fontsize=9, fontweight="bold")
for bar in bars2:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.2, f"{bar.get_height():.1f}", ha="center", fontsize=9, fontweight="bold")

plt.tight_layout()
plt.savefig("assets/anxiety_by_literacy.png")
plt.close()

# 3. Chart 2: Action Comprehension vs. 24h Panic Escalation Rates
fig, ax = plt.subplots(figsize=(8, 4.8), dpi=200)
metrics = ["Action Comprehension Rate (%)", "24h Panic Escalation Rate (%)"]
std_m = [
    df[df["report_variant"] == "Standard_Clinical"]["comprehension_pass"].mean() * 100,
    df[df["report_variant"] == "Standard_Clinical"]["unnecessary_escalation_24h"].mean() * 100,
]
nar_m = [
    df[df["report_variant"] == "Narrative_Framed"]["comprehension_pass"].mean() * 100,
    df[df["report_variant"] == "Narrative_Framed"]["unnecessary_escalation_24h"].mean() * 100,
]

x2 = np.arange(len(metrics))
b1 = ax.bar(x2 - width/2, std_m, width, label="Standard Clinical Report", color="#7F8C8D")
b2 = ax.bar(x2 + width/2, nar_m, width, label="Narrative-Framed Summary", color="#117A65")

ax.set_title("Operational Impact: Comprehension Lift vs. Triage Escalation Drop", fontsize=12, fontweight="bold", pad=12)
ax.set_ylabel("Percentage of Patients (%)", fontsize=10)
ax.set_xticks(x2)
ax.set_xticklabels(metrics, fontsize=10)
ax.set_ylim(0, 105)
ax.legend(frameon=True)

for bar in b1:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.8, f"{bar.get_height():.1f}%", ha="center", fontsize=9, fontweight="bold")
for bar in b2:
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1.8, f"{bar.get_height():.1f}%", ha="center", fontsize=9, fontweight="bold")

plt.tight_layout()
plt.savefig("assets/operational_impact.png")
plt.close()
print("Charts exported to assets/")
