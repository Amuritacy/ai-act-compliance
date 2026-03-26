"""
EU AI Act Compliance Checker — Main Entry Point
Demonstrates assessment of two sample AI systems:
  1. A high-risk CV screening tool (employment context)
  2. A customer service chatbot (limited risk)

Usage:
    python main.py

Author: Amra Gadzo | github.com/Amuritacy
"""

from ai_act_checker import (
    AISystem,
    assess_compliance,
    classify_risk_tier,
    generate_report,
    generate_csv,
    print_summary,
)

# ─── Sample System 1: High-Risk CV Screening Tool ────────────────────────────

CV_SCREENER = AISystem(
    name="TalentScore AI",
    version="2.1.0",
    provider="Example HR Tech GmbH",
    intended_purpose="Automated screening and ranking of job applications",
    deployment_context="Used by HR departments across financial services sector",
    risk_tier="High Risk",   # Employment/recruitment = Annex III, point 4
    is_gpai=False,
)

# (status 0-3, evidence, gap description)
CV_SCREENER_CONTROLS = {
    # Art. 9 — Risk Management
    "Risk management system documented and maintained":         (2, "Risk register v1.2 maintained", "Not reviewed since last model update"),
    "Known and foreseeable risks identified and analysed":      (1, "Initial risk list drafted", "Bias risks not systematically assessed"),
    "Risks estimated and evaluated for each intended purpose":  (1, "Partial evaluation only", "Evaluation not role-specific"),
    "Residual risks judged acceptable against benefits":        (0, "", "No residual risk sign-off process"),
    "Risk management system reviewed post-market":              (0, "", "Post-market review not established"),
    "Testing procedures to identify best risk management measures": (1, "Some A/B testing done", "No formal methodology"),
    "Serious incident feedback loop to risk management":        (0, "", "No incident feedback mechanism"),
    # Art. 10 — Data Governance
    "Data governance practices documented":                     (2, "Data governance policy v2.0", "Does not cover training data specifically"),
    "Training data examined for biases":                        (1, "Initial gender bias check only", "Ethnicity, age bias not assessed"),
    "Validation and testing datasets defined":                  (2, "80/20 train/test split documented", ""),
    "Data collection and processing methods documented":        (2, "Data pipeline documented", ""),
    "Relevance, representativeness, and completeness of data assessed": (1, "Relevance assessed", "Representativeness not validated"),
    "Special category data handled with additional safeguards": (0, "", "No policy for CV data containing health/disability info"),
    "Data quality metrics defined and tracked":                 (1, "Basic completeness checks", "No systematic quality KPIs"),
    # Art. 11 — Technical Documentation
    "General system description and intended purpose":          (3, "Product specification v2.1 published", ""),
    "Design specifications and development process documented": (2, "Documented in internal wiki", "Not version-controlled"),
    "System architecture and design choices explained":         (2, "Architecture diagram available", "Decision rationale not documented"),
    "Training methodologies and techniques described":          (2, "Model card published", ""),
    "Validation and testing procedures documented":             (2, "Test plan v1.0", ""),
    "Cybersecurity measures described":                         (1, "Basic description only", "No penetration test results included"),
    "Changes to system over lifecycle tracked":                 (1, "Changelog exists", "No formal change impact assessment"),
    # Art. 12 — Record Keeping
    "Automatic event logging enabled":                          (2, "Application-level logging active", ""),
    "Log integrity and confidentiality ensured":                (2, "Logs stored in restricted access system", ""),
    "Logs retained for appropriate period (min. 6 months)":     (3, "12-month retention policy", ""),
    "Logging captures: dates/times, reference database, input data identifier": (2, "All fields captured", "Input data identifier not always unique"),
    "Traceability of decisions to individual transactions":      (1, "Partial — batch decisions only traceable at batch level", "Individual decision traceability needed"),
    # Art. 13 — Transparency
    "Instructions for use provided to deployers":               (3, "User manual v2.1 provided", ""),
    "System identity and provider contact details disclosed":   (3, "Disclosed in all interfaces", ""),
    "Intended purpose and circumstances clearly described":     (2, "Described in product documentation", ""),
    "Performance levels and limitations documented":            (1, "Accuracy figures quoted", "Demographic performance breakdown missing"),
    "Human oversight measures described":                       (1, "Brief mention in user manual", "Procedures not operationalised"),
    "Expected lifetime and maintenance information provided":    (2, "SLA terms defined", ""),
    "Instructions describe foreseeable misuse scenarios":       (0, "", "Misuse scenarios not addressed"),
    # Art. 14 — Human Oversight
    "Human oversight measures built into system design":        (1, "HR reviewer required for final decision", "No system enforcement of review"),
    "Operators able to fully understand capabilities and limitations": (1, "Training provided", "No competency assessment"),
    "Operators able to monitor system operation effectively":   (1, "Dashboard available", "Monitoring guidance not documented"),
    "Override and stop functionality implemented":              (2, "Manual override available", ""),
    "Operators aware not to rely solely on AI output":          (1, "Mentioned in training", "Not enforced in workflow"),
    "Intervention point identified for each high-risk use case": (0, "", "Use-case specific intervention points not defined"),
    "Human oversight responsibilities assigned to specific roles": (1, "Informally assigned to HR manager", "Not in job descriptions or policies"),
    # Art. 15 — Accuracy & Robustness
    "Accuracy metrics defined and validated":                   (2, "Precision/recall reported at 84%/79%", ""),
    "Performance declared in accompanying documentation":       (2, "Metrics in model card", ""),
    "Resilience to errors, faults, and inconsistencies":        (1, "Basic error handling", "No formal fault tolerance testing"),
    "Resilience to adversarial attacks (where applicable)":     (0, "", "No adversarial robustness testing"),
    "Backup/fallback plans for failures":                       (1, "Manual process fallback", "Not documented or tested"),
    "Cybersecurity measures proportionate to risk":             (1, "Standard app security", "No AI-specific threat modelling"),
    "Feedback mechanism to improve accuracy post-deployment":   (0, "", "No feedback loop from deployers"),
    # Art. 16–17 — Quality Management
    "Quality management system (QMS) implemented":              (1, "Informal QA process", "ISO 9001 or equivalent not adopted"),
    "QMS covers all stages from design to post-market monitoring": (0, "", "QMS scope does not include post-market"),
    "Conformity assessment procedure completed":                (0, "", "Conformity assessment not yet initiated"),
    "EU declaration of conformity drawn up":                    (0, "", "Not yet prepared"),
    "CE marking affixed (where applicable)":                    (0, "", "Pending conformity assessment"),
    "Registration in EU AI database completed":                 (0, "", "Registration not yet completed"),
    "Post-market monitoring plan in place":                     (0, "", "No plan established"),
    # Art. 26 — Deployer
    "Technical and organisational measures to ensure instructions followed": (1, "Policy reference in contracts", "No verification mechanism"),
    "Human oversight assigned to competent natural persons":    (1, "Assigned informally", "Competency criteria not defined"),
    "Input data relevant to intended purpose monitored":        (0, "", "No input data monitoring"),
    "Deployer informs provider of serious incidents":           (1, "Contractual obligation exists", "No process defined"),
    "Data protection impact assessment conducted (where applicable)": (2, "DPIA completed 2024", ""),
    "Fundamental rights impact assessment conducted":           (0, "", "FRIA not yet conducted"),
    "Deployer registers use in EU database (public sector)":    (0, "", "N/A — private sector deployers only"),
}

# ─── Sample System 2: Customer Service Chatbot (Limited Risk) ─────────────────

CHATBOT = AISystem(
    name="HelpBot 360",
    version="1.4.2",
    provider="Example FinTech AG",
    intended_purpose="Customer service and FAQ responses for retail banking customers",
    deployment_context="Public-facing web and mobile banking application",
    risk_tier="Limited Risk",
    is_gpai=False,
)

# No high-risk mandatory controls — limited risk requires transparency only
CHATBOT_CONTROLS = {}


def main():
    print("\n" + "━" * 60)
    print("  EU AI ACT COMPLIANCE CHECKER")
    print("  Author: Amra Gadzo | github.com/Amuritacy")
    print("━" * 60)

    # ── System 1: High-risk CV screener ──
    print("\n[1/2] Assessing high-risk AI system...")
    tier, rationale = classify_risk_tier(
        use_case="automated CV screening and candidate ranking",
        sector="employment and recruitment",
        affects_individuals=True,
        makes_consequential_decisions=True,
        is_safety_critical=False,
        is_publicly_deployed=False,
    )
    print(f"      Risk tier: {tier}")
    print(f"      Rationale: {rationale}")

    assessment1 = assess_compliance(CV_SCREENER, CV_SCREENER_CONTROLS)
    print_summary(assessment1)
    r1 = generate_report(assessment1)
    c1 = generate_csv(assessment1)
    print(f"  Report: {r1}")
    print(f"  CSV:    {c1}\n")

    # ── System 2: Chatbot ──
    print("[2/2] Assessing limited-risk AI system...")
    tier2, rationale2 = classify_risk_tier(
        use_case="customer service chatbot for retail banking",
        sector="financial services",
        affects_individuals=True,
        makes_consequential_decisions=False,
        is_safety_critical=False,
        is_publicly_deployed=True,
    )
    print(f"      Risk tier: {tier2}")
    print(f"      Rationale: {rationale2}")
    CHATBOT.risk_tier = tier2

    assessment2 = assess_compliance(CHATBOT, CHATBOT_CONTROLS)
    print_summary(assessment2)
    r2 = generate_report(assessment2)
    print(f"  Report: {r2}\n")

    print("━" * 60)
    print("  Done. Check the outputs/ folder for full reports.")
    print("━" * 60 + "\n")


if __name__ == "__main__":
    main()
