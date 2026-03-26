# EU AI Act Compliance Checker

A Python toolkit for classifying AI systems by risk tier and assessing compliance against the **EU Artificial Intelligence Act** (EU 2024/1689) — the world's first comprehensive AI regulation.

## What It Does

1. **Classifies** any AI system into the correct risk tier (Unacceptable / High / Limited / Minimal)
2. **Scores** high-risk AI systems against all applicable Articles (9–17, 26)
3. **Prioritises** gaps as Critical / High / Medium
4. **Exports** compliance registers to CSV and generates executive reports

## Risk Tiers Covered

| Tier | Legal Basis | Mandatory Requirements |
|------|-------------|----------------------|
| 🔴 Unacceptable Risk | Art. 5 | Prohibited — no path to compliance |
| 🟠 High Risk | Art. 6–49, Annex III | Full conformity assessment required |
| 🟡 Limited Risk | Art. 50–52 | Transparency obligations only |
| 🟢 Minimal Risk | Art. 69 | Voluntary codes of conduct |

## High-Risk Articles Assessed

| Article | Requirement Area | Controls |
|---------|-----------------|----------|
| Art. 9  | Risk Management System | 7 |
| Art. 10 | Data & Data Governance | 7 |
| Art. 11 | Technical Documentation | 7 |
| Art. 12 | Record Keeping & Logging | 5 |
| Art. 13 | Transparency | 7 |
| Art. 14 | Human Oversight | 7 |
| Art. 15 | Accuracy & Robustness | 7 |
| Art. 16–17 | Quality Management & Conformity | 7 |
| Art. 26 | Deployer Obligations | 7 |

## Usage

```bash
# Run built-in demo (CV screening tool + chatbot)
python main.py

# Assess your own system — edit main.py:
my_system = AISystem(
    name="My AI Tool",
    version="1.0",
    provider="My Company",
    intended_purpose="...",
    deployment_context="...",
    risk_tier="High Risk",
)
```

## Output

```
outputs/
  ai_act_<system>_YYYY-MM-DD.csv    # Full control register
  ai_act_<system>_YYYY-MM-DD.txt    # Executive compliance report
```

## Sample Output

```
  EU AI ACT — TALENTSCORE AI
  Risk tier:       High Risk
  Overall score:   37.7%
  Critical gaps:   17

  Article Scores:
    Art. 9  — Risk Management     ████░░░░░░░░  23.8%
    Art. 16 — Quality Mgmt        ░░░░░░░░░░░░   4.8%  ← conformity assessment urgent
```

## Application Timeline

| Date | Milestone |
|------|-----------|
| Feb 2025 | Prohibited AI practices apply |
| Aug 2025 | GPAI model rules apply |
| **Aug 2026** | **High-risk AI requirements fully apply** |
| Aug 2027 | Annex I (existing products) fully apply |

## Project Structure

```
ai-act-compliance/
├── main.py               # Entry point with two sample systems
├── ai_act_framework.py   # Full framework: risk tiers, articles, timelines
├── ai_act_checker.py     # Classifier, compliance engine, reporting
└── outputs/              # Generated reports and CSV exports
```

---
*Author: Amra Gadzo · [LinkedIn](https://linkedin.com/in/amra-gadzo-98447533) · [GitHub](https://github.com/Amuritacy)*

> This tool is for compliance awareness and gap assessment purposes. It does not constitute legal advice. Formal AI Act conformity assessment requires engagement with a Notified Body.
