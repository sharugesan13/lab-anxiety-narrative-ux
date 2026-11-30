import numpy as np
import pandas as pd

np.random.seed(42)
n = 600

group = np.random.choice(["Standard_Clinical", "Narrative_Framed"], size=n)
biomarker_status = np.random.choice(
    ["Borderline_TSH", "Mild_Anemia", "Elevated_LDL"], size=n, p=[0.45, 0.30, 0.25]
)
health_literacy = np.random.choice(["Low", "Moderate", "High"], size=n, p=[0.30, 0.45, 0.25])

flesch_kincaid_grade = np.where(
    group == "Standard_Clinical",
    np.random.normal(13.8, 1.1, n).round(1),
    np.random.normal(6.4, 0.8, n).round(1),
)

base_anxiety = np.where(group == "Standard_Clinical", 7.4, 4.1)
literacy_penalty = np.where(
    (group == "Standard_Clinical") & (health_literacy == "Low"), 1.3, 0.0
)
anxiety_score = np.clip(
    np.random.normal(base_anxiety + literacy_penalty, 1.2, n), 1.0, 10.0
).round(1)

comp_prob = np.where(group == "Standard_Clinical", 0.44, 0.86)
comprehension_pass = np.random.binomial(1, comp_prob)

panic_call_prob = np.where(group == "Standard_Clinical", 0.34, 0.11)
unnecessary_escalation = np.random.binomial(1, panic_call_prob)

df = pd.DataFrame({
    "patient_id": [f"PT-{1001+i}" for i in range(n)],
    "report_variant": group,
    "biomarker_flag": biomarker_status,
    "health_literacy_tier": health_literacy,
    "flesch_kincaid_grade": flesch_kincaid_grade,
    "anxiety_score_1_to_10": anxiety_score,
    "comprehension_pass": comprehension_pass,
    "unnecessary_escalation_24h": unnecessary_escalation,
})

df.to_csv("data/patient_comprehension_study.csv", index=False)
print("Saved data/patient_comprehension_study.csv with", len(df), "records.")
