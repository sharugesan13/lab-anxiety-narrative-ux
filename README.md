# Panic-to-Clarity: Narrative UX & Cognitive Load Audit of Diagnostic Lab Reports

A **Health Humanities & Product UX** case study examining how clinical jargon, raw reference intervals, and uncontextualized visual flags (```HIGH``` / ```ABNORMAL```) induce acute patient anxiety—and how structured narrative framing improves comprehension while reducing unnecessary clinical support escalations.

## 1. The Human & Operational Problem
Diagnostic portals often deliver complex biomarker results (e.g., borderline TSH or mild iron deficiency) directly to patients before a clinician consultation.
- **For Patients:** High lexical complexity (Grade 13+ medical prose) triggers catastrophic self-diagnosis and somatic anxiety.
- **For Clinics:** Confused patients flood asynchronous messaging portals and nurse triage lines with urgent escalation requests for routine, non-emergent findings.

## 2. As-Is vs. To-Be Patient Experience Flow

```mermaid
flowchart LR
    subgraph AsIs["As-Is: Raw Clinical Portal"]
        A1["Portal Alert: ABNORMAL VALUE"] --> A2["Unexplained Jargon & Red Flag"]
        A2 --> A3["Catastrophic Search / Panic"]
        A3 --> A4["Urgent Triage Call Overload"]
    end

    subgraph ToBe["To-Be: Narrative-Framed Lab UX"]
        B1["Contextual Summary Banner"] --> B2["Plain-Language Meaning + Trend"]
        B2 --> B3["Clear Action Window (Routine Retest)"]
        B3 --> B4["Calm, Informed Consultation"]
    end
```

## 3. Key Quantitative Results (n = 600 Simulated Cohort)
| Metric | Standard Clinical Report (n = 288) | Narrative-Framed Summary (n = 312) | Impact |
|---|---|---|---|
| **Flesch-Kincaid Reading Grade** | 13.8 | 6.4 | **-7.4 grade levels** |
| **Mean Patient Anxiety (1–10)** | 7.81 | 4.13 | **-47% distress reduction** (p = 1.55e-158) |
| **Action Comprehension Rate** | 46.9% | 87.2% | **+40.3 percentage points** |
| **24h Panic Escalation Rate** | 34.0% | 10.9% | **-68% support ticket drop** |

## 4. Product & UX Copywriting Guardrails (BRD Summary)
1. **Lead with Clinical Meaning, Not Raw Numbers:** Anchor every out-of-range value with a one-sentence plain-language interpretation before displaying reference intervals.
2. **Replace Alarmist Red Badges on Borderline Results:** Reserve high-contrast crimson alerts strictly for critical action thresholds; use neutral amber for borderline monitoring flags.
3. **Explicit Temporal Framing:** Always pair a flagged biomarker with a concrete timeframe (e.g., *"Discuss at your next scheduled visit"* vs. *"Seek same-day care"*).
