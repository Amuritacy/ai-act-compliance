"""
EU AI Act Framework (EU 2024/1689)
Risk classification system and compliance requirements.
Author: Amra Gadzo | github.com/Amuritacy
"""

# ─── Risk Tiers ───────────────────────────────────────────────────────────────

RISK_TIERS = {
    "Unacceptable Risk": {
        "description": "AI systems that pose an unacceptable risk to safety, livelihoods, "
                       "and rights — prohibited outright under Article 5.",
        "examples": [
            "Social scoring by public authorities",
            "Real-time remote biometric identification in public spaces (with narrow exceptions)",
            "Subliminal manipulation exploiting vulnerabilities",
            "Emotion recognition in workplace/education (with exceptions)",
            "Predictive policing based on profiling",
            "Scraping facial images from internet/CCTV to build databases",
        ],
        "legal_basis": "Article 5",
        "enforcement": "Complete prohibition — no path to compliance",
    },
    "High Risk": {
        "description": "AI systems with significant potential impact on safety or fundamental rights. "
                       "Subject to the most stringent requirements before market placement.",
        "examples": [
            "Biometric identification and categorisation",
            "Critical infrastructure management (water, gas, electricity)",
            "Education and vocational training assessment",
            "Employment and worker management (CV screening, performance monitoring)",
            "Access to essential services (credit scoring, insurance risk assessment)",
            "Law enforcement (crime prediction, evidence evaluation)",
            "Migration and border control",
            "Administration of justice and democratic processes",
        ],
        "legal_basis": "Articles 6–49, Annexes III–IV",
        "enforcement": "Conformity assessment, CE marking, registration in EU database",
    },
    "Limited Risk": {
        "description": "AI systems with specific transparency obligations — "
                       "users must be informed they are interacting with AI.",
        "examples": [
            "Chatbots and conversational AI",
            "Deepfake generation systems",
            "Emotion recognition systems (outside high-risk contexts)",
            "AI-generated content (text, images, audio, video)",
        ],
        "legal_basis": "Articles 50–52",
        "enforcement": "Transparency disclosure obligations only",
    },
    "Minimal Risk": {
        "description": "The vast majority of AI systems — spam filters, AI in video games, "
                       "recommendation systems. No mandatory requirements, voluntary codes of conduct encouraged.",
        "examples": [
            "AI-enabled video games",
            "Spam filters",
            "Inventory management",
            "Basic recommendation systems (non-critical)",
        ],
        "legal_basis": "Article 69 (voluntary codes of conduct)",
        "enforcement": "No mandatory requirements",
    },
}

# ─── High-Risk Requirements (Art. 8–15) ──────────────────────────────────────

HIGH_RISK_REQUIREMENTS = {
    "Art. 9 — Risk Management System": {
        "description": "Continuous, iterative risk management process throughout lifecycle",
        "requirements": [
            "Risk management system documented and maintained",
            "Known and foreseeable risks identified and analysed",
            "Risks estimated and evaluated for each intended purpose",
            "Residual risks judged acceptable against benefits",
            "Risk management system reviewed post-market",
            "Testing procedures to identify best risk management measures",
            "Serious incident feedback loop to risk management",
        ],
    },
    "Art. 10 — Data and Data Governance": {
        "description": "Training, validation, and testing data must meet quality criteria",
        "requirements": [
            "Data governance practices documented",
            "Training data examined for biases",
            "Validation and testing datasets defined",
            "Data collection and processing methods documented",
            "Relevance, representativeness, and completeness of data assessed",
            "Special category data handled with additional safeguards",
            "Data quality metrics defined and tracked",
        ],
    },
    "Art. 11 — Technical Documentation": {
        "description": "Comprehensive documentation before market placement (Annex IV)",
        "requirements": [
            "General system description and intended purpose",
            "Design specifications and development process documented",
            "System architecture and design choices explained",
            "Training methodologies and techniques described",
            "Validation and testing procedures documented",
            "Cybersecurity measures described",
            "Changes to system over lifecycle tracked",
        ],
    },
    "Art. 12 — Record Keeping": {
        "description": "Automatic logging of events throughout operational lifetime",
        "requirements": [
            "Automatic event logging enabled",
            "Log integrity and confidentiality ensured",
            "Logs retained for appropriate period (min. 6 months)",
            "Logging captures: dates/times, reference database, input data identifier",
            "Traceability of decisions to individual transactions",
        ],
    },
    "Art. 13 — Transparency and Provision of Information": {
        "description": "Sufficient transparency to enable deployers to interpret outputs correctly",
        "requirements": [
            "Instructions for use provided to deployers",
            "System identity and provider contact details disclosed",
            "Intended purpose and circumstances clearly described",
            "Performance levels and limitations documented",
            "Human oversight measures described",
            "Expected lifetime and maintenance information provided",
            "Instructions describe foreseeable misuse scenarios",
        ],
    },
    "Art. 14 — Human Oversight": {
        "description": "Effective human oversight by natural persons during deployment",
        "requirements": [
            "Human oversight measures built into system design",
            "Operators able to fully understand capabilities and limitations",
            "Operators able to monitor system operation effectively",
            "Override and stop functionality implemented",
            "Operators aware not to rely solely on AI output",
            "Intervention point identified for each high-risk use case",
            "Human oversight responsibilities assigned to specific roles",
        ],
    },
    "Art. 15 — Accuracy, Robustness and Cybersecurity": {
        "description": "Appropriate levels of accuracy and resilience throughout lifecycle",
        "requirements": [
            "Accuracy metrics defined and validated",
            "Performance declared in accompanying documentation",
            "Resilience to errors, faults, and inconsistencies",
            "Resilience to adversarial attacks (where applicable)",
            "Backup/fallback plans for failures",
            "Cybersecurity measures proportionate to risk",
            "Feedback mechanism to improve accuracy post-deployment",
        ],
    },
    "Art. 16–17 — Provider Obligations & Quality Management": {
        "description": "Quality management system and conformity assessment obligations",
        "requirements": [
            "Quality management system (QMS) implemented",
            "QMS covers all stages from design to post-market monitoring",
            "Conformity assessment procedure completed",
            "EU declaration of conformity drawn up",
            "CE marking affixed (where applicable)",
            "Registration in EU AI database completed",
            "Post-market monitoring plan in place",
        ],
    },
    "Art. 26 — Deployer Obligations": {
        "description": "Obligations on organisations deploying high-risk AI systems",
        "requirements": [
            "Technical and organisational measures to ensure instructions followed",
            "Human oversight assigned to competent natural persons",
            "Input data relevant to intended purpose monitored",
            "Deployer informs provider of serious incidents",
            "Data protection impact assessment conducted (where applicable)",
            "Fundamental rights impact assessment conducted",
            "Deployer registers use in EU database (public sector)",
        ],
    },
}

# ─── GPAI Model Requirements (Art. 51–55) ────────────────────────────────────

GPAI_REQUIREMENTS = {
    "All GPAI Models (Art. 53)": [
        "Technical documentation drawn up and kept up to date",
        "Information and documentation provided to downstream providers",
        "Copyright compliance policy established",
        "Summary of training data content published",
    ],
    "Systemic Risk GPAI Models (Art. 55)": [
        "Model evaluation conducted including adversarial testing",
        "Serious incidents reported to AI Office within 2 weeks",
        "Cybersecurity protections in place",
        "Energy efficiency metrics reported",
    ],
}

# ─── Governance Structure ─────────────────────────────────────────────────────

GOVERNANCE_ACTORS = {
    "EU Level": {
        "AI Office": "Supervises GPAI models; enforces against systemic risk models",
        "AI Board": "Coordinates national authorities; issues guidance",
        "Scientific Panel": "Technical advice on GPAI systemic risk designation",
        "Advisory Forum": "Stakeholder input from industry, academia, civil society",
    },
    "National Level": {
        "National Competent Authority": "Designates market surveillance authority and notifying authority",
        "Market Surveillance Authority": "Supervises high-risk AI in national market",
        "Notifying Authority": "Assesses and monitors conformity assessment bodies",
        "Notified Bodies": "Third-party conformity assessment for high-risk AI (Annex VII)",
    },
}

# ─── Key Timelines ────────────────────────────────────────────────────────────

AI_ACT_TIMELINE = {
    "01 Aug 2024": "Entry into force",
    "02 Feb 2025": "Chapter I (definitions) and Chapter II (prohibited AI) apply",
    "02 Aug 2025": "Rules on GPAI models apply; AI Office established",
    "02 Aug 2026": "Most provisions apply (high-risk AI, transparency, governance)",
    "02 Aug 2027": "High-risk AI in Annex I (existing products) fully apply",
}
