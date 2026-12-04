import pandas as pd

df = pd.read_csv("data/patient_comprehension_study.csv")
bio_seg = (
    df.groupby(["biomarker_flag", "report_variant"])
    .agg(
        patients=("patient_id", "count"),
        mean_anxiety=("anxiety_score_1_to_10", "mean"),
        comprehension_pct=("comprehension_pass", lambda x: x.mean() * 100),
        escalation_pct=("unnecessary_escalation_24h", lambda x: x.mean() * 100),
    )
    .round(2)
)

open("analysis/biomarker_subgroup_audit.md", "w").write("# Biomarker Subgroup Sensitivity Audit\n\n" + bio_seg.to_string() + "\n")
print(bio_seg.to_string())
