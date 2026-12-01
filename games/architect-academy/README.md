# Riftwalkers — Architect Academy

A third-person 3D educational adventure using the same four character meshes and media from the previous Riftwalkers build. Open `Play.html` in Chrome or Edge (offline). No API key, installation or network access is required. If your browser restricts local files, run `python -m http.server 8000` here and visit http://localhost:8000/Play.html.

## Learning campaign
- Distributed Systems Citadel: requirements/capacity, load balancing/caching, data modeling/indexes, partitioning/replication, Kafka/idempotency, resilience/observability.
- LLM & RAG Sanctuary: LLM serving/prompts, embeddings/chunking, hybrid RAG/reranking, evaluation/security, performance/economics, AI platform design.
- Agentic AI Command: loops/tools, LangGraph state/checkpointing, supervisor/subgraphs, evaluator/optimizer/HITL, MCP/memory/security, production architecture.

Every module contains a scenario, conceptual explanation, architecture path, trade-off and three scored questions with explanatory feedback. All three must be correct in one attempt for mastery. First-attempt accuracy is recorded independently of retries. Build a six-component architecture at each realm's boss challenge. Complete six modules and the build to unlock the next realm. For the full 3D campaign, retrieve each knowledge shard and activate the portal; all three shards are required for the final portal. Mission Control also provides direct travel to unlocked realms. Combat is optional and does not earn learning XP.

The what-if lab includes a cache/queue capacity model, illustrative RAG token economics, and bounded-agent execution model. Assumptions are shown. Interview readiness provides an open-ended mock question, self-assessment rubric and exportable JSON report. It does not grade a written answer or predict interview success. The educational material is static and curated; no LLM calls, native LangGraph execution or external service simulations occur. This game is one study aid rather than a substitute for actual architecture practice and coding.

## Controls
WASD/arrows move, Shift sprint, Space jump, E interact with terminal or guide/shard/portal, M Mission Control, 1–4 switch hero, C close-up, Q/R rotate, F attack, X special ability, Esc closes academy or opens game menu. Mouse/touch controls are also available. Local progress is saved when browser storage allows it. Reset training clears progress after confirmation.

## Source
`curriculum.js` contains original course content. `game.js` contains gameplay, rendering, lesson UI, scoring, labs and persistence. `index.html` contains UI. `assets/` preserves the previous game’s reference artwork and face textures. `build.py` embeds JavaScript and media into `Play.html` using Python standard library. Run `python build.py` after edits.

## Visual fidelity and assets
The same articulated procedural meshes and curved photographic face projections from the previous game are reused. Faces blink and have procedural mouth/attack expressions; the human bodies and environments are not photorealistic anatomical reconstructions. Sonic is a procedural stylized model. The WebGL2 renderer and polygon CPU fallback are retained. The original Drive reference filenames are keanucrystal3.jpg, tomcruisev3.jpg and dwaynegodofwar.jpeg. These are user-supplied artwork; identity and licenses have not been independently verified. Obtain appropriate rights before public/commercial distribution.
