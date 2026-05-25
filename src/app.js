const state = {
  payload: null,
  activeView: "brief",
  lane: "All",
};

const views = [
  ["brief", "Executive brief"],
  ["voc", "VOC and market"],
  ["competitive", "Competitive strategy"],
  ["launch", "Launch plan"],
];

const number = new Intl.NumberFormat("en-US", { maximumFractionDigits: 1 });
const currency = new Intl.NumberFormat("en-US", {
  style: "currency",
  currency: "USD",
  maximumFractionDigits: 0,
});

function el(tag, className, text) {
  const node = document.createElement(tag);
  if (className) node.className = className;
  if (text !== undefined) node.textContent = text;
  return node;
}

function clear(node) {
  node.replaceChildren();
}

function score(value) {
  return number.format(Number(value));
}

function money(value) {
  return currency.format(Number(value));
}

function slug(value) {
  return value.toLowerCase().replaceAll(" ", "-");
}

function tone(value) {
  if (Number(value) >= 78) return "strong";
  if (Number(value) >= 68) return "watch";
  return "hold";
}

function metric(label, value, note, color) {
  const card = el("article", `metric-card ${color}`);
  card.append(el("span", "label", label), el("strong", "", value), el("small", "", note));
  return card;
}

function badge(text) {
  return el("span", `badge ${slug(text)}`, text);
}

function bar(label, value, color = "green") {
  const wrap = el("div", "bar");
  const top = el("div", "bar-top");
  top.append(el("span", "", label), el("b", "", score(value)));
  const track = el("div", `bar-track ${color}`);
  const fill = el("i");
  fill.style.width = `${Math.max(3, Math.min(100, Number(value)))}%`;
  track.append(fill);
  wrap.append(top, track);
  return wrap;
}

function renderHeader() {
  const { summary } = state.payload;
  document.querySelector("#summaryText").textContent =
    `${summary.opportunity_count} product opportunities, ${summary.voc_signal_count} VOC signals, ${summary.buyer_segment_count} buyer segments, and ${summary.campaign_count} campaign actions modeled for a specialty vehicle commercialization review.`;

  const metrics = document.querySelector("#metrics");
  clear(metrics);
  metrics.append(
    metric("Top opportunity", summary.top_opportunity, `${score(summary.top_score)} opportunity score`, "green"),
    metric("Ready now", summary.commercialize_now, "commercialization candidates", "blue"),
    metric("Pilot queue", summary.pilot_count, "design partner opportunities", "gold"),
    metric("Avg readiness", score(summary.average_launch_readiness), "launch readiness", "coral"),
  );
}

function renderTabs() {
  const tabs = document.querySelector("#tabs");
  clear(tabs);
  views.forEach(([key, label]) => {
    const button = el("button", key === state.activeView ? "tab active" : "tab", label);
    button.type = "button";
    button.addEventListener("click", () => {
      state.activeView = key;
      renderTabs();
      renderMain();
    });
    tabs.append(button);
  });
}

function renderBrief() {
  const section = el("section", "surface");
  const grid = el("div", "brief-grid");

  const queue = el("div", "decision-stack");
  queue.append(el("p", "eyebrow", "Leadership queue"));
  queue.append(el("h2", "", "Commercialization opportunities"));
  state.payload.opportunities.slice(0, 4).forEach((item, index) => {
    const card = el("article", `decision-card ${tone(item.opportunity_score)}`);
    const top = el("div", "card-top");
    top.append(el("span", "rank", String(index + 1).padStart(2, "0")), badge(item.decision_lane));
    card.append(top);
    card.append(el("h3", "", item.product_concept));
    card.append(el("p", "", `${item.vehicle_domain} | ${item.primary_buyer} | ${item.lifecycle_stage}`));
    card.append(
      bar("Opportunity", item.opportunity_score, "green"),
      bar("VOC urgency", item.voc_urgency, "coral"),
      bar("Launch readiness", item.launch_readiness, "blue"),
    );
    card.append(el("small", "", item.recommended_capstone_action));
    queue.append(card);
  });

  const recommendations = el("aside", "recommendation-panel");
  recommendations.append(el("p", "eyebrow", "Capstone answer"));
  recommendations.append(el("h2", "", "What leadership should decide"));
  state.payload.recommendations.forEach((item, index) => {
    const card = el("article", "recommendation");
    card.append(el("span", "", `0${index + 1}`), el("h3", "", item.title), el("p", "", item.body));
    recommendations.append(card);
  });

  grid.append(queue, recommendations);
  section.append(grid);

  const method = el("div", "method-grid");
  Object.entries(state.payload.methodology).forEach(([key, value]) => {
    const card = el("article", "method-card");
    card.append(el("span", "", key.replaceAll("_", " ")), el("p", "", value));
    method.append(card);
  });
  section.append(method);
  return section;
}

function renderVoc() {
  const section = el("section", "surface split-surface");

  const signals = el("div", "market-column");
  signals.append(el("p", "eyebrow", "Voice of customer"));
  signals.append(el("h2", "", "Customer questions that shape launch scope"));
  state.payload.vocSignals.slice(0, 8).forEach((item) => {
    const card = el("article", "voc-card");
    const top = el("div", "card-top");
    top.append(el("span", "", item.voc_id), el("b", "", `${score(item.voc_priority_score)} VOC`));
    card.append(top);
    card.append(el("h3", "", item.customer_question));
    card.append(el("p", "", `${item.buyer_segment} | ${item.product_concept}`));
    card.append(el("small", "", item.follow_up_question));
    signals.append(card);
  });

  const buyers = el("div", "market-column");
  buyers.append(el("p", "eyebrow", "Buyer assessment"));
  buyers.append(el("h2", "", "Segments and proof requirements"));
  state.payload.buyerSegments.forEach((item) => {
    const card = el("article", "segment-card");
    const top = el("div", "card-top");
    top.append(el("span", "", item.segment_id), el("b", "", `${score(item.product_market_fit_score)} PMF`));
    card.append(top);
    card.append(el("h3", "", item.buyer_segment));
    card.append(el("p", "", item.core_need));
    card.append(bar("Proof of value", item.proof_of_value_score, "blue"));
    card.append(el("small", "", `Best entry: ${item.best_entry_product}. VOC event: ${item.recommended_voc_event}.`));
    buyers.append(card);
  });

  section.append(signals, buyers);
  return section;
}

function renderCompetitive() {
  const section = el("section", "surface");
  const head = el("div", "section-head");
  head.append(el("p", "eyebrow", "Competitive analysis"), el("h2", "", "Pricing, features, and positioning response"));
  section.append(head);

  const table = el("table", "data-table");
  const thead = document.createElement("thead");
  const headRow = document.createElement("tr");
  ["Archetype", "Pricing model", "Observed range", "Coverage", "Response"].forEach((label) => headRow.append(el("th", "", label)));
  thead.append(headRow);
  table.append(thead);
  const tbody = document.createElement("tbody");
  state.payload.competitors.forEach((item) => {
    const row = document.createElement("tr");
    [
      `${item.competitor_archetype} (${item.category})`,
      item.pricing_model,
      `${money(item.observed_low_price)} to ${money(item.observed_high_price)}`,
      score(item.feature_coverage_score),
      item.recommended_response,
    ].forEach((value) => row.append(el("td", "", value)));
    tbody.append(row);
  });
  table.append(tbody);
  section.append(table);

  const grid = el("div", "opportunity-grid");
  state.payload.opportunities.slice(0, 6).forEach((item) => {
    const card = el("article", "opportunity-card");
    card.append(el("span", "", item.opportunity_id), el("h3", "", item.product_concept));
    card.append(el("p", "", `${item.technology_or_market_trend} | ${money(item.unit_price_low)} to ${money(item.unit_price_high)} modeled unit value`));
    card.append(bar("Competitive gap", item.competitive_gap, "gold"), bar("Engineering fit", item.engineering_fit, "green"));
    grid.append(card);
  });
  section.append(grid);
  return section;
}

function renderLaunchControls(container) {
  const lanes = ["All", ...new Set(state.payload.launchGates.map((item) => item.gate))];
  const controls = el("div", "controls");
  const label = el("label", "", "Lifecycle gate");
  const select = el("select", "");
  lanes.forEach((lane) => {
    const option = document.createElement("option");
    option.value = lane;
    option.textContent = lane;
    select.append(option);
  });
  select.value = state.lane;
  select.addEventListener("change", (event) => {
    state.lane = event.target.value;
    renderMain();
  });
  label.append(select);
  controls.append(label);
  container.append(controls);
}

function renderLaunch() {
  const section = el("section", "surface");
  const head = el("div", "section-head");
  head.append(el("p", "eyebrow", "Lifecycle and campaign planning"), el("h2", "", "Launch gates and go-to-market actions"));
  section.append(head);
  renderLaunchControls(section);

  const gates = state.payload.launchGates.filter((item) => state.lane === "All" || item.gate === state.lane);
  const board = el("div", "launch-board");
  gates.forEach((item) => {
    const card = el("article", `launch-card ${slug(item.gate)}`);
    const top = el("div", "card-top");
    top.append(el("span", "", item.gate_id), badge(item.gate));
    card.append(top);
    card.append(el("h3", "", item.product_concept));
    card.append(bar("Gate score", item.gate_score, item.gate === "Launch" ? "green" : "blue"));
    card.append(el("p", "", `Risk to resolve: ${item.risk_to_resolve}.`));
    card.append(el("small", "", item.owner_action));
    board.append(card);
  });
  section.append(board);

  const campaignHead = el("div", "section-head compact");
  campaignHead.append(el("p", "eyebrow", "Campaign planner"), el("h2", "", "Digital, trade show, and communications actions"));
  section.append(campaignHead);

  const campaigns = el("div", "campaign-grid");
  state.payload.campaignPlans.slice(0, 9).forEach((item) => {
    const card = el("article", "campaign-card");
    card.append(el("span", "", item.channel), el("h3", "", item.product_concept));
    card.append(el("p", "", `${item.target_segment} | ${item.message_angle}`));
    card.append(el("small", "", `Metric: ${item.primary_metric}. Fit: ${score(item.campaign_fit_score)}.`));
    campaigns.append(card);
  });
  section.append(campaigns);
  return section;
}

function renderMain() {
  const main = document.querySelector("#main");
  clear(main);
  const renderers = {
    brief: renderBrief,
    voc: renderVoc,
    competitive: renderCompetitive,
    launch: renderLaunch,
  };
  main.append(renderers[state.activeView]());
}

async function init() {
  const response = await fetch("analysis/outputs/app_payload.json");
  if (!response.ok) throw new Error(`Could not load app payload: ${response.status}`);
  state.payload = await response.json();
  renderHeader();
  renderTabs();
  renderMain();
}

init().catch((error) => {
  document.body.innerHTML = `<main class="shell error"><h1>Artifact failed to load</h1><p>${error.message}</p></main>`;
});
