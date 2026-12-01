# RIFTWALKERS: REPO QUEST

A standalone offline 3D learning game based on the suhasagg AI portfolio. Reuses the earlier Riftwalkers character geometry and portrait artwork for Keanu, Tom, Dwayne and Sonic. This is a private educational prototype; character likenesses are stylized articulated meshes and portrait textures, not photorealistic scanned/rigged human models. Obtain applicable rights before public/commercial distribution.

## Launch

Open `Play.html` in Chrome or Edge. All game code and portrait assets are embedded. No API key, install, network access or account is required. Alternatively serve the unbundled project from a local server: `python -m http.server 8000` then open `http://localhost:8000/index.html`. If browser security settings block localStorage, progress works for the session but may not persist. Repository links require internet access.

## Controls

WASD / arrows move; Shift sprint; Space jump; Q/R camera; C close-up; 1–4 character switch; F attack; X special ability; E interact; M mission control; Esc menu. Mobile touch controls cover basic movement and actions. Combat is optional for educational progression.

## Learning path

Each of six distinct procedural worlds has six missions. Read scenario, principle, architecture flow, trade-off and related repositories; answer three questions correctly to earn mastery. Then assemble an ordered architecture boss path. Unlock the next world, recover the knowledge shard and proceed through the portal. Mission Control also allows unlocked-world travel. 36 missions, 108 scenario questions, six architecture builds, 5,100 maximum XP, four simulations. Progress is stored under a new local save key, independent of Architect Academy.

| World | Content |
|---|---|
| Orbital Nexus | LangGraph, reducers, Send, evaluator/optimizer, interrupt/resume, multi-domain graphs, planning |
| Frozen Archive | embeddings, hybrid RAG, provenance, memory, research, evaluation |
| Abyssal Lab | tool discovery, MCP, A2A, computer use, connector approvals, enterprise agents |
| Skyport Armada | durable workflow replay, sagas, LLM gateways, admission control, SRE and coding agents |
| Iron Foundry | zero trust, EDR, injection/confused deputy, delegation, isolation, red teaming |
| Volcanic Vault | DeFAI, transaction intent, cross-chain reconciliation, commerce, creative agents, principal architecture |

## Source map and accuracy

`repo-coverage.json` records 87 unique related repository names, including public GitHub search results for AI, agent, RAG, MCP, CineVerse, LifeCanvas and VectorFi and the known Muse project. Twelve repositories had README and/or source files retrieved in this session. The codex marks these explicitly; other repo mappings indicate transferable engineering topics and are **not** claims that a particular feature is implemented in every mapped repository. This is broad portfolio coverage rather than an exhaustive audit of all repositories or every line of source. NovaCart state reducer and graph wiring plus Microsoft Tool Fabric lexical discovery are source-grounded examples. Code snippets are excerpts, not complete standalone implementations. Security and finance exercises are fictional simulations, not live operations or investment advice.

## Tests and limitations

- `node --check game.js` and `node --check curriculum.js` passed.
- `quick_test.py` exercised all 108 correct-answer routes, all 36 mastery gates, six ordered architecture builds, six world setup/travel routes, codex search and four graph lab decisions (RETRY, HUMAN_REVIEW, ALLOW, BLOCK), with no browser page errors. Uses Chromium via Playwright and disables continuous rendering in the harness. Does not verify physical exploration, every failure route, GPU rendering or local file navigation. The full interactive automated run timed out; normal navigation is blocked by the test environment.
- All labs run deterministic teaching logic, not native LangGraph, MCP calls, external APIs or blockchain transactions. The interview rubric is a self-assessment, not validated certification or an automated hiring predictor.

## Files

`Play.html` standalone distribution; `index.html` split source entry; `game.js` 3D renderer, gameplay and learning UI; `curriculum.js` course definitions; `assets/` reused source portraits; `repo-coverage.json` source mapping; `make_course.py` curriculum generator; `build.py` standalone packager; `quick_test.py` DOM-level integration test. `build.py` regenerates Play.html from the final source. The old migration script and failed full UI test are not needed to run the game.
