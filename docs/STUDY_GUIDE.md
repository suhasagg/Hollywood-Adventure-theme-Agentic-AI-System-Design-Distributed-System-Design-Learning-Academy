# Practice roadmap

The goal is to be able to explain, design, implement and critique an AI system without relying on memorized quiz answers.

| Stage | Campaign | Deliverable outside the game |
|---|---|---|
| 1 | Architect Academy / Citadel | Capacity estimate, API/data model and fault-tolerance diagram for flash sales |
| 2 | Architect Academy / Sanctuary | RAG design with offline retrieval and groundedness evaluation set |
| 3 | Architect Academy / Command | Typed agent graph with tool schemas and bounded evaluator retry |
| 4 | Repo Quest / Orchestration & Knowledge | Implement a source-keyed reducer, parallel fan-out and provenance-aware retrieval |
| 5 | Repo Quest / Tools & Reliability | Draw MCP gateway, approval boundary, idempotent workflow and retry budgets |
| 6 | Repo Quest / Security & Applied AI | Threat model and negative tests for an autonomous action proposal |
| 7 | Chronicle | Re-answer all six groups without notes, explain wrong options, collect relics and solve architecture bosses |

## Principal-level practice rubric (self-assessment)

For every open-ended design, score each area 0–2: requirements and measurable SLOs; capacity/cost; API/state/data model; concurrency and failure handling; security and approval; evaluation and observability; deployment and trade-offs. A score of 2 requires a specific rationale and evidence or a test. The rubric is for self-study, not an externally calibrated interview score.

## Apply the concepts

- Draw the critical path and identify which operations can run concurrently.
- State the invariant that must hold during retries and partial failure.
- Separate model judgment from deterministic authorization and execution.
- Test incorrect or adversarial inputs, not just the happy path.
- Compare at least two architecture alternatives and quantify the key trade-off.
- Read the original repo source from the in-game codex; implement a small equivalent component, then explain it aloud.
