# Business Requirements Document (BRD): Narrative Diagnostic Lab Summary Module

## 1. Executive Objective
Reduce patient-reported diagnostic anxiety and non-emergent portal triage escalations in patient-facing lab portals (such as endocrine and primary-care mobile interfaces) by introducing plain-language narrative framing above raw biomarker tables.

## 2. RICE Prioritization Matrix (UX & Product Interventions)
| Feature / UX Intervention | Reach (Patients/Qtr) | Impact (1-3) | Confidence (%) | Effort (Person-Wks) | RICE Score | Priority |
|---|---|---|---|---|---|---|
| **Plain-Language Context Banner** (Grade <= 7 summary above lab table) | 10,000 | 3.0 | 95% | 1.5 | **19,000** | **P0 — Ship First** |
| **Severity-Calibrated Badge Redesign** (Amber for borderline vs. Crimson for critical) | 10,000 | 2.0 | 90% | 1.0 | **18,000** | **P0 — Ship First** |
| **Explicit Action Window Tag** ("Routine 6-8 wk retest" vs. "Urgent consult") | 10,000 | 2.0 | 85% | 1.5 | **11,333** | **P1 — Next Sprint** |
| **Interactive AI Lab Q&A Assistant** (Guardrailed LLM explainer) | 6,000 | 2.5 | 70% | 6.0 | **1,750** | **P2 — Phase 2** |

## 3. Functional Requirements & UAT Acceptance Criteria
| Req ID | Requirement Description | User Acceptance Testing (UAT) Pass Criteria |
|---|---|---|
| **FR-01** | **Readability Guardrail:** Every patient-facing biomarker explanation must score <= Grade 7.0 on the Flesch-Kincaid Grade Level scale. | Automated readability check passes on 100% of endocrine/metabolic copy templates before release. |
| **FR-02** | **Non-Alarmist Borderline Styling:** Values within +/- 15% of reference boundaries must render with neutral amber styling rather than crimson alert icons. | Visual regression test confirms zero crimson flags on borderline TSH, ferritin, or LDL test payloads. |
| **FR-03** | **Human-in-the-Loop Clinical Sign-Off:** Critical threshold results withhold automated reassurance copy and trigger direct clinician review workflows. | Simulated critical lab payload routes to clinician queue within < 5 seconds without displaying routine-retest copy. |
| **FR-04** | **Longitudinal Trend Framing:** Repeat tests display directional context ("Improved since last test" / "Stable") alongside current values. | Patient view renders comparative delta badge whenever >= 2 historical lab records exist. |
