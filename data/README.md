# Data

This folder contains deterministic synthetic data for a specialty vehicle commercialization and product marketing artifact.

The data is modeled on public commercial vehicle modification structures: Class 4-8 vehicle categories, ship-through fleet preparation, steering conversions, clean fuel and eMobility integration, work truck body installations, compliance documentation, dealer enablement, fleet VOC, trade-show follow-up, and product launch gates.

Generated datasets:

- `product_opportunities.csv`: Product concepts with buyer, lifecycle, market, engineering, risk, and opportunity scoring fields.
- `buyer_segments.csv`: Buyer archetypes, core needs, product-market-fit scores, and recommended VOC events.
- `voc_signals.csv`: Synthetic VOC events, customer questions, pain areas, evidence confidence, and follow-up questions.
- `competitor_benchmarks.csv`: Competitor archetypes, pricing models, price ranges, feature coverage, and positioning responses.
- `launch_gates.csv`: Product lifecycle gates, evidence scores, unresolved risks, and owner actions.
- `campaign_plan.csv`: Campaign channels, audience, message angles, metrics, and campaign fit scores.

Synthetic data is used because real fleet VOC, product-roadmap, quote, pricing, dealer, engineering, and launch-planning records are private. Scores are bounded from 0 to 100 with deterministic random seeding. Opportunity scoring rewards customer urgency, market pull, competitive gap, engineering fit, launch readiness, and margin potential. Commercialization risk reduces priority.
