# Specialty Vehicle Commercialization Brief

I built this because specialty vehicle product commercialization, VOC research, and launch planning needs more than a dashboard: it needs a decision artifact that connects source data, analysis, and next actions.

![Specialty Vehicle Commercialization Brief](docs/images/dashboard.png)

## What this project is

This project is a brief for specialty vehicle product commercialization, VOC research, and launch planning. It uses synthetic but workflow-shaped data to rank product opportunity-level risks and convert the output into stakeholder-ready recommendations.

## Data sources

- `entities.csv` - 36 product opportunity records
- `daily_metrics.csv` - 5,040 daily operating rows
- `source_events.csv` - 760 event, exception, QA, and stakeholder-request records
- `recommended_actions.csv` - 220 action candidates

## Analysis outputs

- `analysis/executive_findings.md`
- `analysis/analysis_plan.md`
- `analysis/sql_checks.sql`
- `analysis/outputs/priority_queue.csv`

## Recommendation

Use the priority queue to focus stakeholder attention on the product opportunity segments where performance upside, measurement risk, and operational readiness overlap.

## Run locally

```bash
python3 -m http.server 4173
```
