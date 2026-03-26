"""
EU AI Act Compliance Checker
Classifies AI systems by risk tier and scores compliance
against applicable requirements.

Author: Amra Gadzo | github.com/Amuritacy
"""

import csv
import os
from dataclasses import dataclass, field
from datetime import date
from typing import Dict, List, Optional, Tuple

from ai_act_framework import (
    RISK_TIERS,
    HIGH_RISK_REQUIREMENTS,
    GPAI_REQUIREMENTS,
    AI_ACT_TIMELINE,
)


# ─── Data Structures ─────────────────────────────────────────────────────────

COMPLIANCE_SCALE = {
    0: "Not Compliant",
    1: "Partially Compliant",
    2: "Largely Compliant",
    3: "Fully Compliant",
}


@dataclass
class AISystem:
    """Represents an AI system under assessment."""
    name: str
    version: str
    provider: str
    intended_purpose: str
    deployment_context: str
    risk_tier: str                        # Set after classification
    is_gpai: bool = False
    is_gpai_systemic: bool = False
    notes: str = ""


@dataclass
class ComplianceControl:
    article: str
    requirement: str
    status: int            # 0–3
    status_label: str
    evidence: str
    gap: str
    priority: str          # Critical / High / Medium / Compliant

    @property
    def score_pct(self) -> float:
        return round((self.status / 3) * 100, 1)


@dataclass
class ArticleResult:
    article: str
    description: str
    controls: List[ComplianceControl] = field(default_factory=list)

    @property
    def avg_score(self) -> float:
        if not self.controls:
            return 0.0
        return round(sum(c.status for c in self.controls) / (len(self.controls) * 3) * 100, 1)

    @property
    def gaps(self) -> List[ComplianceControl]:
        return [c for c in self.controls if c.status < 2]


@dataclass
class AssessmentResult:
    system: AISystem
    article_results: Dict[str, ArticleResult] = field(default_factory=dict)

    @property
    def overall_score(self) -> float:
        all_controls = [c for r in self.article_results.values() for c in r.controls]
        if not all_controls:
            return 0.0
        return round(sum(c.status for c in all_controls) / (len(all_controls) * 3) * 100, 1)

    @property
    def critical_gaps(self) -> List[ComplianceControl]:
        return [
            c for r in self.article_results.values()
            for c in r.controls if c.priority == "Critical"
        ]

    @property
    def high_gaps(self) -> List[ComplianceControl]:
        return [
            c for r in self.article_results.values()
            for c in r.controls if c.priority == "High"
        ]


# ─── Classifier ──────────────────────────────────────────────────────────────

def classify_risk_tier(
    use_case: str,
    sector: str,
    affects_individuals: bool,
    makes_consequential_decisions: bool,
    is_safety_critical: bool,
    is_publicly_deployed: bool,
) -> Tuple[str, str]:
    """
    Classify an AI system into a risk tier based on key characteristics.
    Returns (risk_tier, rationale).

    This is a simplified heuristic — formal classification requires
    legal review against Annex III of the EU AI Act.
    """
    use_case_lower = use_case.lower()
    sector_lower = sector.lower()

    # Prohibited indicators
    prohibited_keywords = [
        "social scoring", "social credit", "subliminal", "exploit vulnerabilit",
        "real-time biometric", "predictive policing", "mass surveillance",
        "emotion recognition workplace", "emotion recognition school",
    ]
    if any(kw in use_case_lower for kw in prohibited_keywords):
        return "Unacceptable Risk", "Use case matches prohibited AI practices under Article 5."

    # High-risk sector indicators (Annex III)
    high_risk_sectors = [
        "biometric", "critical infrastructure", "education", "employment",
        "recruitment", "credit", "insurance", "law enforcement", "border",
        "migration", "justice", "social benefit", "medical device",
        "safety component", "water", "energy", "transport",
    ]
    high_risk_match = any(kw in sector_lower or kw in use_case_lower for kw in high_risk_sectors)

    if high_risk_match and (makes_consequential_decisions or is_safety_critical):
        return (
            "High Risk",
            f"System operates in a high-risk sector ('{sector}') and makes "
            f"consequential decisions or is safety-critical — likely covered by Annex III.",
        )

    if is_safety_critical:
        return (
            "High Risk",
            "System is safety-critical — assess against Annex I (product safety legislation) "
            "and Annex III sector list.",
        )

    # Limited risk indicators
    limited_risk_keywords = [
        "chatbot", "conversational", "deepfake", "synthetic media",
        "ai-generated", "virtual assistant", "emotion detection",
    ]
    if any(kw in use_case_lower for kw in limited_risk_keywords):
        return (
            "Limited Risk",
            "System involves direct human interaction or AI-generated content — "
            "transparency obligations apply under Article 50.",
        )

    return (
        "Minimal Risk",
        "No indicators of prohibited, high-risk, or limited-risk classification. "
        "Voluntary codes of conduct apply.",
    )


# ─── Compliance Checker ───────────────────────────────────────────────────────

def _priority(status: int) -> str:
    if status == 0:
        return "Critical"
    if status == 1:
        return "High"
    if status == 2:
        return "Medium"
    return "Compliant"


def assess_compliance(
    system: AISystem,
    control_responses: Dict[str, Tuple[int, str, str]],
) -> AssessmentResult:
    """
    Score an AI system's compliance against applicable requirements.

    control_responses: {requirement_text: (status 0-3, evidence, gap_description)}
    """
    result = AssessmentResult(system=system)

    if system.risk_tier == "High Risk":
        framework = HIGH_RISK_REQUIREMENTS
    elif system.is_gpai:
        framework = GPAI_REQUIREMENTS
    else:
        return result  # No mandatory controls for minimal/limited risk

    for article, article_data in framework.items():
        if isinstance(article_data, dict):
            description = article_data.get("description", "")
            requirements = article_data.get("requirements", [])
        else:
            description = ""
            requirements = article_data

        art_result = ArticleResult(article=article, description=description)

        for req in requirements:
            if req in control_responses:
                status, evidence, gap = control_responses[req]
            else:
                status, evidence, gap = 0, "", "Not assessed"

            control = ComplianceControl(
                article=article,
                requirement=req,
                status=status,
                status_label=COMPLIANCE_SCALE[status],
                evidence=evidence,
                gap=gap,
                priority=_priority(status),
            )
            art_result.controls.append(control)

        result.article_results[article] = art_result

    return result


# ─── Reporting ────────────────────────────────────────────────────────────────

def generate_report(assessment: AssessmentResult, output_dir: str = "outputs") -> str:
    os.makedirs(output_dir, exist_ok=True)
    today = date.today()
    safe_name = assessment.system.name.replace(" ", "_").lower()
    filepath = os.path.join(output_dir, f"ai_act_{safe_name}_{today}.txt")

    with open(filepath, "w", encoding="utf-8") as f:
        w = lambda s="": f.write(s + "\n")

        w("=" * 72)
        w("  EU AI ACT COMPLIANCE ASSESSMENT")
        w(f"  System:   {assessment.system.name} v{assessment.system.version}")
        w(f"  Provider: {assessment.system.provider}")
        w(f"  Purpose:  {assessment.system.intended_purpose}")
        w(f"  Context:  {assessment.system.deployment_context}")
        w(f"  Risk Tier: {assessment.system.risk_tier}")
        w(f"  Date:     {today}")
        w("=" * 72)
        w()

        tier_info = RISK_TIERS.get(assessment.system.risk_tier, {})
        w(f"RISK CLASSIFICATION: {assessment.system.risk_tier.upper()}")
        w("-" * 72)
        w(f"  Legal basis: {tier_info.get('legal_basis', 'N/A')}")
        w(f"  Enforcement: {tier_info.get('enforcement', 'N/A')}")
        w(f"  Description: {tier_info.get('description', '')}")
        w()

        if assessment.system.risk_tier in ("Unacceptable Risk",):
            w("  ⛔  This system falls under PROHIBITED AI practices.")
            w("      Immediate cessation of development/deployment required.")
            w()
            w("─" * 72)
            w("EU AI Act Compliance Checker | github.com/Amuritacy")
            w("─" * 72)
            return filepath

        if not assessment.article_results:
            w("  ✓  No mandatory compliance requirements for this risk tier.")
            w("      Voluntary codes of conduct under Article 69 are recommended.")
            w()
            w("─" * 72)
            w("EU AI Act Compliance Checker | github.com/Amuritacy")
            w("─" * 72)
            return filepath

        # Overall score
        w(f"OVERALL COMPLIANCE SCORE: {assessment.overall_score:.1f}%")
        w(f"Critical gaps: {len(assessment.critical_gaps)}")
        w(f"High priority gaps: {len(assessment.high_gaps)}")
        w()

        # Article summary
        w("ARTICLE SUMMARY")
        w("-" * 72)
        w(f"{'Article':<45} {'Score':>7} {'Gaps':>6}")
        w("-" * 72)
        for art, result in assessment.article_results.items():
            short = art[:43]
            w(f"  {short:<43} {result.avg_score:>6.1f}% {len(result.gaps):>6}")
        w()

        # Detailed findings
        for art, art_result in assessment.article_results.items():
            w()
            w("─" * 72)
            w(f"  {art}")
            if art_result.description:
                w(f"  {art_result.description}")
            w("─" * 72)
            for ctrl in art_result.controls:
                icons = {0: "✗", 1: "▲", 2: "◑", 3: "✓"}
                icon = icons.get(ctrl.status, "?")
                w(f"  {icon} [{ctrl.status_label}] {ctrl.requirement}")
                if ctrl.evidence:
                    w(f"      Evidence: {ctrl.evidence}")
                if ctrl.gap:
                    w(f"      Gap:      {ctrl.gap}")
            w()

        # Critical gaps
        if assessment.critical_gaps:
            w()
            w("=" * 72)
            w("  CRITICAL GAPS — IMMEDIATE ACTION REQUIRED")
            w("=" * 72)
            for i, ctrl in enumerate(assessment.critical_gaps, 1):
                w(f"  {i:>2}. {ctrl.requirement}")
                w(f"      Article: {ctrl.article}")
                if ctrl.gap:
                    w(f"      Action:  {ctrl.gap}")
                w()

        # Timeline
        w("=" * 72)
        w("  EU AI ACT APPLICATION TIMELINE")
        w("=" * 72)
        for dt, desc in AI_ACT_TIMELINE.items():
            marker = "◄ NOW" if "2026" in dt else ""
            w(f"  {dt}   {desc}  {marker}")
        w()

        w("─" * 72)
        w("EU AI Act Compliance Checker | github.com/Amuritacy")
        w("─" * 72)

    return filepath


def generate_csv(assessment: AssessmentResult, output_dir: str = "outputs") -> str:
    os.makedirs(output_dir, exist_ok=True)
    safe_name = assessment.system.name.replace(" ", "_").lower()
    filepath = os.path.join(output_dir, f"ai_act_{safe_name}_{date.today()}.csv")

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=[
            "System", "Risk Tier", "Article", "Requirement",
            "Status (0-3)", "Status Label", "Score (%)",
            "Priority", "Evidence", "Gap",
        ])
        writer.writeheader()
        for art, art_result in assessment.article_results.items():
            for ctrl in art_result.controls:
                writer.writerow({
                    "System":        assessment.system.name,
                    "Risk Tier":     assessment.system.risk_tier,
                    "Article":       art,
                    "Requirement":   ctrl.requirement,
                    "Status (0-3)":  ctrl.status,
                    "Status Label":  ctrl.status_label,
                    "Score (%)":     ctrl.score_pct,
                    "Priority":      ctrl.priority,
                    "Evidence":      ctrl.evidence,
                    "Gap":           ctrl.gap,
                })
    return filepath


def print_summary(assessment: AssessmentResult) -> None:
    sys = assessment.system
    print("\n" + "=" * 60)
    print(f"  EU AI ACT — {sys.name.upper()}")
    print("=" * 60)
    print(f"  Risk tier:       {sys.risk_tier}")
    print(f"  Overall score:   {assessment.overall_score:.1f}%")
    print(f"  Critical gaps:   {len(assessment.critical_gaps)}")
    print(f"  High gaps:       {len(assessment.high_gaps)}")
    if assessment.article_results:
        print()
        print("  Article Scores:")
        for art, result in assessment.article_results.items():
            short = art.split("—")[0].strip()
            bar = "█" * int(result.avg_score / 5) + "░" * (20 - int(result.avg_score / 5))
            print(f"    {short[:30]:<30} {bar} {result.avg_score:.1f}%")
    print("=" * 60 + "\n")
