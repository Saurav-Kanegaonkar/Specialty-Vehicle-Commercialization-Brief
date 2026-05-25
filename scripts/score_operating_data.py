import csv
import json
import random
from pathlib import Path


RNG = random.Random(73)
ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
ANALYSIS = ROOT / "analysis"
OUTPUTS = ANALYSIS / "outputs"


OPPORTUNITIES = [
    (
        "CVP-001",
        "Dual-drive conversion launch package",
        "Steering conversions",
        "Municipal and curb-side fleets",
        "Pilot-ready",
        "Driver visibility and route safety",
        "Refuse, street sweeping, leaf collection, road striping",
        18500,
        42000,
    ),
    (
        "CVP-002",
        "Battery electric step-van integration bundle",
        "Clean fuels and eMobility",
        "National delivery fleets",
        "Concept validation",
        "Medium-duty electrification",
        "Parcel, linen, grocery, and route delivery",
        52000,
        135000,
    ),
    (
        "CVP-003",
        "Hybrid work-truck upfit readiness kit",
        "Clean fuels and eMobility",
        "Vocational fleet operators",
        "Discovery",
        "Range extension for duty-cycle uncertainty",
        "Utility service, mobile repair, construction support",
        34000,
        88000,
    ),
    (
        "CVP-004",
        "Ship-through fleet prep standard",
        "On-highway fleet services",
        "OEM program managers",
        "Commercial launch",
        "Faster order-to-delivery visibility",
        "Fleet graphics, inspections, in-cab electronics, documentation",
        4800,
        19000,
    ),
    (
        "CVP-005",
        "Work truck body install accelerator",
        "Work trucks",
        "Dealer and body-builder networks",
        "Pilot-ready",
        "Chassis availability and body lead-time pressure",
        "Rollback, flat bed, dump, service, hook lift",
        9500,
        46000,
    ),
    (
        "CVP-006",
        "Compliance documentation portal package",
        "Digital customer visibility",
        "Fleet operations leaders",
        "Commercial launch",
        "Digital proof of quality and compliance",
        "Photos, test videos, inspection paperwork, serial records",
        1200,
        7800,
    ),
    (
        "CVP-007",
        "Fuel-cell chassis integration discovery brief",
        "Clean fuels and eMobility",
        "Clean technology partners",
        "Concept validation",
        "Hydrogen pilots for heavier duty cycles",
        "Shuttle buses, regional delivery, specialty vocational trucks",
        76000,
        210000,
    ),
    (
        "CVP-008",
        "Idle-reduction electronics value package",
        "On-highway fleet services",
        "Owner-operator and small fleet buyers",
        "Discovery",
        "Fuel cost and driver comfort pressure",
        "APUs, inverters, solar support, battery systems",
        4200,
        18500,
    ),
    (
        "CVP-009",
        "Auto-hauler cab modification refresh",
        "Auto transport",
        "Vehicle-hauling fleets",
        "Pilot-ready",
        "Payload, clearance, and driver ergonomics",
        "Cab lowering, aerodynamic adjustments, controls packaging",
        22000,
        69000,
    ),
    (
        "CVP-010",
        "Dealer-facing spec guidance toolkit",
        "Sales enablement",
        "Dealer and body-builder networks",
        "Discovery",
        "Spec accuracy before trucks are built",
        "Application fit, chassis constraints, compliance checklists",
        900,
        5200,
    ),
    (
        "CVP-011",
        "Municipal seasonal fleet readiness offer",
        "Vocational fleets",
        "Municipal and curb-side fleets",
        "Commercial launch",
        "Seasonal readiness and peak maintenance windows",
        "Snow, sweepers, striping, pest control, debris removal",
        6800,
        31500,
    ),
    (
        "CVP-012",
        "Alternative fuel spec validation service",
        "Clean fuels and eMobility",
        "OEM program managers",
        "Pilot-ready",
        "Fuel optionality during infrastructure uncertainty",
        "CNG, LNG, LPG, biodiesel, hybrid, BEV",
        14500,
        72000,
    ),
]

BUYER_SEGMENTS = [
    ("SEG-01", "National fleet operators", "Reduce delivery uncertainty and standardize modified vehicles across regions.", 91, 76, 83, 88),
    ("SEG-02", "OEM program managers", "Protect ship-through speed while adding compliant, repeatable modification packages.", 84, 82, 79, 86),
    ("SEG-03", "Dealer and body-builder networks", "Spec the right chassis and modification package before build slots are locked.", 73, 78, 71, 69),
    ("SEG-04", "Municipal and vocational fleets", "Match specialty trucks to route safety, seasonal timing, and curb-side visibility needs.", 86, 67, 74, 81),
    ("SEG-05", "Clean technology partners", "Move electric, hybrid, and fuel-cell systems from prototype to repeatable production.", 78, 61, 70, 74),
]

COMPETITOR_ARCHETYPES = [
    ("Regional modification shops", "Local customization", "Quote per job", 5200, 42000, 54, "Speed and personal service, weaker national repeatability"),
    ("OEM factory options", "Factory-installed package", "Embedded in truck spec", 1800, 65000, 69, "Trusted source, fewer custom post-production options"),
    ("Body-builder networks", "Body and equipment install", "Body plus install", 12000, 98000, 72, "Strong application depth, less neutral across OEM platforms"),
    ("EV conversion integrators", "Clean powertrain retrofit", "System plus engineering", 62000, 225000, 64, "High technology depth, narrower compliance and ship-through story"),
    ("Telematics and fleet portals", "Digital visibility layer", "Subscription per vehicle", 18, 140, 58, "Strong status data, limited modification execution control"),
    ("Dealer-installed accessories", "Dealer option package", "Per option", 750, 17500, 48, "Close to buyer, inconsistent quality documentation"),
]

VOC_THEMES = [
    ("Where is my truck", "Visibility gap", "Status confidence"),
    ("Can the modified unit stay compliant", "Compliance proof", "Risk reduction"),
    ("Will this work across chassis platforms", "OEM fit", "Repeatability"),
    ("What happens if clean-fuel infrastructure changes", "Technology uncertainty", "Optionality"),
    ("Can I get a consistent package in multiple regions", "Network consistency", "Scalability"),
    ("How do I compare modified price to total value", "Pricing proof", "Commercial evidence"),
    ("What should sales promise before engineering signs off", "Spec accuracy", "Sales enablement"),
    ("Can we see quality evidence before release", "Documentation", "Customer confidence"),
]

CAMPAIGN_CHANNELS = [
    ("Trade show demo", "Show vehicle package, quality evidence, and lead qualification script."),
    ("Dealer email sequence", "Help dealers recognize application fit and route qualified opportunities."),
    ("LinkedIn technical explainer", "Explain the buyer pain, vehicle domain, and proof points."),
    ("Product sheet", "Summarize application, chassis fit, benefits, and qualification criteria."),
    ("Webinar with engineering", "Turn complex technology questions into a credible buyer education event."),
    ("Search landing page", "Capture high-intent buyers looking for specialty vehicle upfits."),
]


def bounded(value, low=0, high=100):
    return round(max(low, min(high, value)), 1)


def write_csv(path, rows, fieldnames):
    with path.open("w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def opportunity_rows():
    rows = []
    stage_boost = {
        "Commercial launch": 9,
        "Pilot-ready": 5,
        "Discovery": 0,
        "Concept validation": -4,
    }
    for index, item in enumerate(OPPORTUNITIES, start=1):
        (
            opportunity_id,
            concept,
            domain,
            buyer,
            stage,
            trend,
            applications,
            low_price,
            high_price,
        ) = item
        base = 54 + index * 1.3 + stage_boost[stage]
        voc = bounded(base + RNG.uniform(5, 27))
        market = bounded(base + RNG.uniform(0, 25))
        gap = bounded(base + RNG.uniform(-2, 22))
        engineering = bounded(base + RNG.uniform(4, 24))
        compliance = bounded(28 + RNG.uniform(10, 42) + (13 if "Clean" in domain else 0))
        sales_gap = bounded(RNG.uniform(38, 86))
        readiness = bounded(base + RNG.uniform(-8, 22) - compliance * 0.08)
        margin = bounded(48 + (high_price - low_price) / 3100 + RNG.uniform(-8, 13))
        risk = bounded(compliance * 0.45 + (100 - readiness) * 0.34 + sales_gap * 0.18 + RNG.uniform(-5, 7))
        score = bounded(
            voc * 0.2
            + market * 0.18
            + gap * 0.15
            + engineering * 0.16
            + readiness * 0.16
            + margin * 0.12
            - risk * 0.07
        )
        if score >= 78 and readiness >= 70:
            lane = "Commercialize now"
            next_step = "Build a launch one-pager, price fence, and sales qualification script."
        elif score >= 70:
            lane = "Design partner pilot"
            next_step = "Recruit two buyer archetypes, define success evidence, and run a narrow pilot."
        elif score >= 62:
            lane = "VOC sprint"
            next_step = "Run structured customer interviews and test the highest-risk assumptions."
        else:
            lane = "Hold"
            next_step = "Keep in market watch until evidence or engineering readiness improves."
        rows.append(
            {
                "opportunity_id": opportunity_id,
                "product_concept": concept,
                "vehicle_domain": domain,
                "primary_buyer": buyer,
                "lifecycle_stage": stage,
                "technology_or_market_trend": trend,
                "target_applications": applications,
                "unit_price_low": low_price,
                "unit_price_high": high_price,
                "voc_urgency": voc,
                "market_pull": market,
                "competitive_gap": gap,
                "engineering_fit": engineering,
                "compliance_complexity": compliance,
                "sales_enablement_gap": sales_gap,
                "launch_readiness": readiness,
                "margin_potential": margin,
                "commercialization_risk": risk,
                "opportunity_score": score,
                "decision_lane": lane,
                "recommended_capstone_action": next_step,
            }
        )
    return sorted(rows, key=lambda row: row["opportunity_score"], reverse=True)


def buyer_rows(opportunities):
    rows = []
    for segment_id, name, need, urgency, access, willingness, proof in BUYER_SEGMENTS:
        best = max(
            opportunities,
            key=lambda row: row["opportunity_score"]
            + (9 if row["primary_buyer"] == name else 0)
            + RNG.uniform(-4, 4),
        )
        fit = bounded(urgency * 0.32 + access * 0.2 + willingness * 0.24 + proof * 0.24)
        rows.append(
            {
                "segment_id": segment_id,
                "buyer_segment": name,
                "core_need": need,
                "urgency_score": urgency,
                "sales_access_score": access,
                "willingness_to_pay_score": willingness,
                "proof_of_value_score": proof,
                "product_market_fit_score": fit,
                "best_entry_product": best["product_concept"],
                "recommended_voc_event": RNG.choice(["Fleet interview panel", "Dealer roundtable", "Trade-show booth intercept", "Engineering demo review"]),
            }
        )
    return sorted(rows, key=lambda row: row["product_market_fit_score"], reverse=True)


def voc_rows(opportunities, buyers):
    rows = []
    count = 1
    event_types = ["Fleet interview", "Dealer call", "Trade-show note", "Sales request", "Engineering review", "Digital inquiry"]
    for opportunity in opportunities:
        for theme, pain_area, desired_outcome in RNG.sample(VOC_THEMES, 4):
            buyer = RNG.choice(buyers)
            frequency = bounded(RNG.uniform(38, 96))
            severity = bounded(RNG.uniform(42, 98))
            confidence = bounded((opportunity["engineering_fit"] + buyer["proof_of_value_score"]) / 2 + RNG.uniform(-8, 8))
            urgency = bounded(frequency * 0.35 + severity * 0.38 + confidence * 0.27)
            rows.append(
                {
                    "voc_id": f"VOC-{count:03d}",
                    "opportunity_id": opportunity["opportunity_id"],
                    "product_concept": opportunity["product_concept"],
                    "event_type": RNG.choice(event_types),
                    "buyer_segment": buyer["buyer_segment"],
                    "customer_question": theme,
                    "pain_area": pain_area,
                    "desired_outcome": desired_outcome,
                    "frequency_score": frequency,
                    "severity_score": severity,
                    "evidence_confidence": confidence,
                    "voc_priority_score": urgency,
                    "follow_up_question": f"What proof would make {desired_outcome.lower()} credible enough for a purchase decision?",
                }
            )
            count += 1
    return sorted(rows, key=lambda row: row["voc_priority_score"], reverse=True)


def competitor_rows(opportunities):
    rows = []
    for index, item in enumerate(COMPETITOR_ARCHETYPES, start=1):
        archetype, category, pricing_model, low, high, coverage, gap = item
        response = RNG.choice(opportunities[:6])
        rows.append(
            {
                "competitor_id": f"CMP-{index:02d}",
                "competitor_archetype": archetype,
                "category": category,
                "pricing_model": pricing_model,
                "observed_low_price": low,
                "observed_high_price": high,
                "feature_coverage_score": coverage,
                "positioning_gap": gap,
                "recommended_response": f"Lead with {response['product_concept'].lower()} and make proof of quality part of the offer.",
            }
        )
    return rows


def launch_gate_rows(opportunities):
    rows = []
    for opportunity in opportunities:
        gate_score = bounded(
            opportunity["launch_readiness"] * 0.3
            + opportunity["engineering_fit"] * 0.25
            + opportunity["voc_urgency"] * 0.18
            + opportunity["competitive_gap"] * 0.12
            + (100 - opportunity["commercialization_risk"]) * 0.15
        )
        if gate_score >= 78:
            gate = "Launch"
            owner_action = "Finalize campaign assets, price guardrails, and channel enablement."
        elif gate_score >= 68:
            gate = "Pilot"
            owner_action = "Define design partner scope, acceptance criteria, and weekly evidence review."
        else:
            gate = "Discovery"
            owner_action = "Run VOC sprint and document compliance, chassis, and value assumptions."
        rows.append(
            {
                "gate_id": f"GATE-{opportunity['opportunity_id'][-3:]}",
                "opportunity_id": opportunity["opportunity_id"],
                "product_concept": opportunity["product_concept"],
                "gate": gate,
                "gate_score": gate_score,
                "engineering_evidence": opportunity["engineering_fit"],
                "customer_evidence": opportunity["voc_urgency"],
                "commercial_evidence": opportunity["market_pull"],
                "risk_to_resolve": RNG.choice(["Compliance documentation", "Price proof", "Dealer enablement", "Chassis fit", "Production repeatability"]),
                "owner_action": owner_action,
            }
        )
    return sorted(rows, key=lambda row: row["gate_score"], reverse=True)


def campaign_rows(opportunities, buyers):
    rows = []
    count = 1
    for opportunity in opportunities[:8]:
        for channel, channel_goal in RNG.sample(CAMPAIGN_CHANNELS, 3):
            buyer = max(
                buyers,
                key=lambda row: row["product_market_fit_score"]
                + (10 if row["buyer_segment"] == opportunity["primary_buyer"] else 0)
                + RNG.uniform(-5, 5),
            )
            fit = bounded(
                opportunity["market_pull"] * 0.28
                + opportunity["voc_urgency"] * 0.24
                + buyer["product_market_fit_score"] * 0.22
                + (100 - opportunity["sales_enablement_gap"]) * 0.12
                + RNG.uniform(8, 18)
            )
            rows.append(
                {
                    "campaign_id": f"CAM-{count:03d}",
                    "opportunity_id": opportunity["opportunity_id"],
                    "product_concept": opportunity["product_concept"],
                    "target_segment": buyer["buyer_segment"],
                    "channel": channel,
                    "channel_goal": channel_goal,
                    "message_angle": RNG.choice(
                        [
                            "Reduce uncertainty before modified vehicles release.",
                            "Package compliant, repeatable specialty vehicle outcomes.",
                            "Translate engineering capability into buyer-ready proof.",
                            "Show total value beyond the unit modification price.",
                        ]
                    ),
                    "primary_metric": RNG.choice(["Qualified leads", "Pilot meetings", "Spec requests", "Dealer referrals", "Demo attendance"]),
                    "campaign_fit_score": fit,
                }
            )
            count += 1
    return sorted(rows, key=lambda row: row["campaign_fit_score"], reverse=True)


def build_payload(opportunities, buyers, voc, competitors, gates, campaigns):
    top = opportunities[0]
    selected_voc = []
    seen_questions = set()
    for row in voc:
        if row["customer_question"] in seen_questions:
            continue
        selected_voc.append(row)
        seen_questions.add(row["customer_question"])
    selected_voc.extend(row for row in voc if row["customer_question"] not in seen_questions)
    summary = {
        "opportunity_count": len(opportunities),
        "top_opportunity": top["product_concept"],
        "top_score": top["opportunity_score"],
        "commercialize_now": sum(1 for row in opportunities if row["decision_lane"] == "Commercialize now"),
        "pilot_count": sum(1 for row in opportunities if row["decision_lane"] == "Design partner pilot"),
        "voc_signal_count": len(voc),
        "buyer_segment_count": len(buyers),
        "campaign_count": len(campaigns),
        "average_launch_readiness": round(sum(row["launch_readiness"] for row in opportunities) / len(opportunities), 1),
    }
    recommendations = [
        {
            "title": "Lead with the strongest commercial wedge",
            "body": f"Start with {top['product_concept']} because it combines customer urgency, engineering fit, market pull, and a practical launch path.",
        },
        {
            "title": "Use VOC to control scope",
            "body": "Treat each customer question as a gate. If the buyer cannot name the proof needed, the offer is not ready for broad launch.",
        },
        {
            "title": "Make documentation a product feature",
            "body": "Quality photos, inspection evidence, serial records, and release paperwork should be part of the value story, not only back-office artifacts.",
        },
    ]
    methodology = {
        "opportunity_score": "Blends VOC urgency, market pull, competitive gap, engineering fit, launch readiness, and margin potential. Commercialization risk reduces the score.",
        "voc_priority_score": "Weights frequency, severity, and evidence confidence so customer questions become a ranked research queue.",
        "product_market_fit_score": "Combines buyer urgency, sales access, willingness to pay, and proof of value.",
        "gate_score": "Combines launch readiness, engineering evidence, customer evidence, commercial evidence, and unresolved risk.",
        "campaign_fit_score": "Combines market pull, VOC urgency, segment fit, sales enablement gaps, and channel suitability.",
    }
    return {
        "summary": summary,
        "opportunities": opportunities,
        "buyerSegments": buyers,
        "vocSignals": selected_voc[:24],
        "competitors": competitors,
        "launchGates": gates,
        "campaignPlans": campaigns,
        "recommendations": recommendations,
        "methodology": methodology,
    }


def write_docs(payload):
    DATA.joinpath("README.md").write_text(
        "\n".join(
            [
                "# Data",
                "",
                "This folder contains deterministic synthetic data for a specialty vehicle commercialization and product marketing artifact.",
                "",
                "The data is modeled on public commercial vehicle modification structures: Class 4-8 vehicle categories, ship-through fleet preparation, steering conversions, clean fuel and eMobility integration, work truck body installations, compliance documentation, dealer enablement, fleet VOC, trade-show follow-up, and product launch gates.",
                "",
                "Generated datasets:",
                "",
                "- `product_opportunities.csv`: Product concepts with buyer, lifecycle, market, engineering, risk, and opportunity scoring fields.",
                "- `buyer_segments.csv`: Buyer archetypes, core needs, product-market-fit scores, and recommended VOC events.",
                "- `voc_signals.csv`: Synthetic VOC events, customer questions, pain areas, evidence confidence, and follow-up questions.",
                "- `competitor_benchmarks.csv`: Competitor archetypes, pricing models, price ranges, feature coverage, and positioning responses.",
                "- `launch_gates.csv`: Product lifecycle gates, evidence scores, unresolved risks, and owner actions.",
                "- `campaign_plan.csv`: Campaign channels, audience, message angles, metrics, and campaign fit scores.",
                "",
                "Synthetic data is used because real fleet VOC, product-roadmap, quote, pricing, dealer, engineering, and launch-planning records are private. Scores are bounded from 0 to 100 with deterministic random seeding. Opportunity scoring rewards customer urgency, market pull, competitive gap, engineering fit, launch readiness, and margin potential. Commercialization risk reduces priority.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    ANALYSIS.joinpath("analysis_plan.md").write_text(
        "\n".join(
            [
                "# Analysis Plan",
                "",
                "Question: Which specialty vehicle product opportunities should move from research into pilot or commercialization, and what evidence should a product management and marketing intern prepare for leadership?",
                "",
                "1. Score each product opportunity across VOC urgency, market pull, competitive gap, engineering fit, launch readiness, margin potential, sales enablement gaps, compliance complexity, and commercialization risk.",
                "2. Rank buyer segments by urgency, sales access, willingness to pay, and proof of value.",
                "3. Convert VOC events into customer questions, pain areas, desired outcomes, and follow-up research prompts.",
                "4. Benchmark competitor archetypes by pricing model, feature coverage, and positioning gap.",
                "5. Assign each opportunity to a product lifecycle gate and translate the top launches into campaign, event, and digital marketing actions.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    top = payload["opportunities"][0]
    best_segment = payload["buyerSegments"][0]
    ANALYSIS.joinpath("executive_findings.md").write_text(
        "\n".join(
            [
                "# Executive Findings",
                "",
                f"1. The top commercialization opportunity is {top['product_concept']} with an opportunity score of {top['opportunity_score']}. The score is strongest where customer urgency, engineering fit, and launch readiness overlap.",
                f"2. The strongest modeled buyer segment is {best_segment['buyer_segment']} with a product-market-fit score of {best_segment['product_market_fit_score']}.",
                "3. VOC should be run as a decision system, not a note-taking exercise. Each customer question should map to proof, owner, next action, and launch gate.",
                "4. Competitive positioning should emphasize repeatable modification quality, compliance documentation, and buyer visibility rather than price alone.",
                "5. The best capstone presentation should recommend a focused pilot, a launch readiness gate, and a campaign plan that sales and leadership can actually use.",
                "",
                "Recommendation: move the top opportunity into a design partner or commercialization package, then use the VOC queue to resolve the riskiest claims before expanding campaign spend.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    ANALYSIS.joinpath("methodology.md").write_text(
        "\n".join(
            [
                "# Methodology",
                "",
                payload["methodology"]["opportunity_score"],
                "",
                payload["methodology"]["voc_priority_score"],
                "",
                payload["methodology"]["product_market_fit_score"],
                "",
                payload["methodology"]["gate_score"],
                "",
                payload["methodology"]["campaign_fit_score"],
                "",
                "The model is intentionally explainable. It is designed to support an interview-ready leadership discussion about product research, VOC, competitive analysis, commercialization planning, campaign development, and event follow-up. It is not a production forecasting model and does not claim to estimate real business performance.",
                "",
            ]
        ),
        encoding="utf-8",
    )

    ANALYSIS.joinpath("sql_checks.sql").write_text(
        "\n".join(
            [
                "-- 1. Highest priority product opportunities.",
                "select opportunity_id, product_concept, decision_lane, opportunity_score",
                "from product_opportunities",
                "order by opportunity_score desc;",
                "",
                "-- 2. VOC questions that need leadership follow-up.",
                "select voc_id, product_concept, buyer_segment, customer_question, voc_priority_score",
                "from voc_signals",
                "order by voc_priority_score desc;",
                "",
                "-- 3. Launch gates with unresolved risk.",
                "select gate_id, product_concept, gate, gate_score, risk_to_resolve, owner_action",
                "from launch_gates",
                "where gate in ('Pilot', 'Discovery')",
                "order by gate_score desc;",
                "",
                "-- 4. Campaign channels with the strongest fit.",
                "select campaign_id, product_concept, target_segment, channel, primary_metric, campaign_fit_score",
                "from campaign_plan",
                "order by campaign_fit_score desc;",
                "",
            ]
        ),
        encoding="utf-8",
    )


def write_dictionary():
    ROOT.joinpath("data_dictionary.md").write_text(
        "\n".join(
            [
                "# Data Dictionary",
                "",
                "- `product_opportunities.csv`: Product opportunity scoring table. Key fields include `product_concept`, `vehicle_domain`, `primary_buyer`, `lifecycle_stage`, `opportunity_score`, `decision_lane`, and `recommended_capstone_action`.",
                "- `buyer_segments.csv`: Buyer segment scoring table. Key fields include `buyer_segment`, `core_need`, `product_market_fit_score`, `best_entry_product`, and `recommended_voc_event`.",
                "- `voc_signals.csv`: Voice-of-customer research table. Key fields include `event_type`, `customer_question`, `pain_area`, `desired_outcome`, `voc_priority_score`, and `follow_up_question`.",
                "- `competitor_benchmarks.csv`: Competitor and pricing benchmark table. Key fields include `competitor_archetype`, `pricing_model`, `observed_low_price`, `observed_high_price`, `feature_coverage_score`, and `recommended_response`.",
                "- `launch_gates.csv`: Product lifecycle and launch readiness table. Key fields include `gate`, `gate_score`, `risk_to_resolve`, and `owner_action`.",
                "- `campaign_plan.csv`: Marketing and event action table. Key fields include `channel`, `message_angle`, `primary_metric`, and `campaign_fit_score`.",
                "",
            ]
        ),
        encoding="utf-8",
    )


def main():
    DATA.mkdir(exist_ok=True)
    ANALYSIS.mkdir(exist_ok=True)
    OUTPUTS.mkdir(parents=True, exist_ok=True)

    opportunities = opportunity_rows()
    buyers = buyer_rows(opportunities)
    voc = voc_rows(opportunities, buyers)
    competitors = competitor_rows(opportunities)
    gates = launch_gate_rows(opportunities)
    campaigns = campaign_rows(opportunities, buyers)
    payload = build_payload(opportunities, buyers, voc, competitors, gates, campaigns)

    write_csv(DATA / "product_opportunities.csv", opportunities, list(opportunities[0].keys()))
    write_csv(DATA / "buyer_segments.csv", buyers, list(buyers[0].keys()))
    write_csv(DATA / "voc_signals.csv", voc, list(voc[0].keys()))
    write_csv(DATA / "competitor_benchmarks.csv", competitors, list(competitors[0].keys()))
    write_csv(DATA / "launch_gates.csv", gates, list(gates[0].keys()))
    write_csv(DATA / "campaign_plan.csv", campaigns, list(campaigns[0].keys()))

    write_csv(OUTPUTS / "commercialization_queue.csv", opportunities, list(opportunities[0].keys()))
    write_csv(OUTPUTS / "voc_priority_queue.csv", voc, list(voc[0].keys()))
    write_csv(OUTPUTS / "launch_readiness.csv", gates, list(gates[0].keys()))
    write_csv(OUTPUTS / "campaign_actions.csv", campaigns, list(campaigns[0].keys()))
    (OUTPUTS / "app_payload.json").write_text(json.dumps(payload, indent=2), encoding="utf-8")
    (OUTPUTS / "summary.json").write_text(json.dumps(payload["summary"], indent=2), encoding="utf-8")

    write_docs(payload)
    write_dictionary()

    print(f"Generated {len(opportunities)} opportunities, {len(voc)} VOC signals, and {len(campaigns)} campaign actions.")
    print(f"Top opportunity: {payload['summary']['top_opportunity']} ({payload['summary']['top_score']})")


if __name__ == "__main__":
    main()
