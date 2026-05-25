-- 1. Highest priority product opportunities.
select opportunity_id, product_concept, decision_lane, opportunity_score
from product_opportunities
order by opportunity_score desc;

-- 2. VOC questions that need leadership follow-up.
select voc_id, product_concept, buyer_segment, customer_question, voc_priority_score
from voc_signals
order by voc_priority_score desc;

-- 3. Launch gates with unresolved risk.
select gate_id, product_concept, gate, gate_score, risk_to_resolve, owner_action
from launch_gates
where gate in ('Pilot', 'Discovery')
order by gate_score desc;

-- 4. Campaign channels with the strongest fit.
select campaign_id, product_concept, target_segment, channel, primary_metric, campaign_fit_score
from campaign_plan
order by campaign_fit_score desc;
